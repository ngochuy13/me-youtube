"""Agent luôn bật cho kênh "Dev · AI Dùng Ngay" — theo bài "Building always-on agents" (Anthropic, 11/2026).

Agent không chạy liên tục: phần lớn thời gian NGỦ. Windows Task Scheduler gọi `tick` mỗi 15 phút (không tốn token).
`tick` làm 4 việc, chỉ đánh thức Claude khi có việc thật:
  1. Bộ hẹn giờ (timers): lịch định kỳ + hẹn tự đặt (follow-up) đến hạn → thêm sự kiện vào hộp thư đến.
  2. Nguồn sự kiện: bình luận YouTube mới, bài trong lịch sắp tới giờ đăng mà chưa xong.
  3. Worker: gom các sự kiện đã đủ chín → chạy MỘT phiên `claude -p` (chế độ auto) xử lý cả lô. Chỉ 1 worker một lúc.
  4. Dispatcher: gửi tin trong hộp thư đi cho anh (thông báo Windows + logs/outbox.md), có giới hạn để không ồn.

Bộ nhớ dài hạn (lưu trong repo, sống qua mọi lần chạy): CLAUDE.md (lời dặn của anh), memory/*.md (ghi chú,
tiến độ việc, tin đã gửi anh), content/calendar.md, logs/journal.md. Trạng thái chạy: state/agent.db (không commit).

Lệnh:
  tick                         (Task Scheduler gọi) hẹn giờ → nguồn → worker → gửi tin
  enqueue <loại> [ghi chú]     lịch ngoài thả sự kiện (1 lần/ngày/loại), vd. enqueue daily_run
  say "<lời nhắn>"             anh giao việc bất kỳ lúc nào → agent làm ở lần tick tới (≤ 15 phút)
  answer <id> "<trả lời>"      anh trả lời câu agent hỏi (ask)
  timer add <khi> <loại> [ghi chú]   agent tự hẹn: <khi> = 2h | 30m | 1d | 2026-12-11T09:00
  send "<tin>"                 agent báo anh (tối đa 3 tin/ngày, không gửi 23:00–07:00 trừ khi khẩn)
  ask "<câu hỏi>"              agent xin duyệt/hỏi; câu trả lời quay về thành sự kiện mới
  note "<tiến độ>"             agent ghi 1 bước vừa xong vào memory/progress.md (tắt máy vẫn còn)
  status                       xem hộp thư, hẹn giờ, tiến độ, lần chạy gần nhất
  run-now                      chạy worker ngay (bỏ qua thời gian chờ gom)
"""
import datetime as dt
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATE = ROOT / "state"
DB = STATE / "agent.db"
LOCK = STATE / "worker.lock"
OUTBOX_MD = ROOT / "logs/outbox.md"
PROGRESS = ROOT / "memory/progress.md"    # sổ tiến độ: tắt máy giữa chừng vẫn biết làm tới đâu
RUN_LOG = STATE / "runs.log"
PY = ROOT / ".venv/Scripts/python.exe"
WORKER_TIMEOUT = 60 * 60          # 1 phiên tối đa 60 phút
MAX_MSG_PER_DAY = 3
QUIET = (23, 7)                   # giờ im lặng
NOWIN = getattr(subprocess, "CREATE_NO_WINDOW", 0)   # chạy ngầm, không bật cửa sổ đen
MODEL = os.environ.get("AGENT_MODEL", "sonnet")

# Sự kiện nào đợi gom bao lâu trước khi đánh thức Claude (phút). Bình luận gom 2 tiếng/lần cho đỡ tốn.
BATCH_DELAY = {"comments": 120, "user": 0, "answer": 0}

# Lịch định kỳ mặc định (tạo khi DB mới). every = phút.
# daily_run 21:30 vẫn do lịch "youtube-ai-dung-ngay-hang-ngay" của app Claude chạy; muốn agent này làm thay thì tắt lịch đó
# rồi `timer add` một schedule daily_run. Không để cả hai cùng chạy.
DEFAULT_SCHEDULES = [
    ("trend_monday", "09:00", 7 * 24 * 60, "Thứ Hai: tra trend, chỉnh ≤ 2 bài ý tưởng tuần tới (bước 5b daily-run)"),
]

NOW = lambda: dt.datetime.now().replace(microsecond=0)  # noqa: E731


def db():
    STATE.mkdir(exist_ok=True)
    c = sqlite3.connect(DB)
    c.row_factory = sqlite3.Row
    c.executescript("""
    CREATE TABLE IF NOT EXISTS events(id INTEGER PRIMARY KEY, src TEXT UNIQUE, type TEXT, body TEXT,
        status TEXT DEFAULT 'pending', created TEXT, ready TEXT, tries INTEGER DEFAULT 0, done TEXT);
    CREATE TABLE IF NOT EXISTS timers(id INTEGER PRIMARY KEY, name TEXT, kind TEXT, due TEXT, every INTEGER,
        type TEXT, body TEXT, status TEXT DEFAULT 'active');
    CREATE TABLE IF NOT EXISTS outbox(id INTEGER PRIMARY KEY, kind TEXT, body TEXT, status TEXT DEFAULT 'pending',
        created TEXT, sent TEXT, urgent INTEGER DEFAULT 0);
    CREATE TABLE IF NOT EXISTS kv(k TEXT PRIMARY KEY, v TEXT);
    """)
    if not c.execute("SELECT 1 FROM timers WHERE kind='schedule'").fetchone():
        for name, hm, every, body in DEFAULT_SCHEDULES:
            h, m = map(int, hm.split(":"))
            due = NOW().replace(hour=h, minute=m, second=0)
            if name == "trend_monday":
                due += dt.timedelta(days=(7 - due.weekday()) % 7)
            if due <= NOW():
                due += dt.timedelta(minutes=every)
            c.execute("INSERT INTO timers(name,kind,due,every,type,body) VALUES(?,?,?,?,?,?)",
                      (name, "schedule", due.isoformat(), every, name, body))
        c.commit()
    return c


def add_event(c, typ, body, src=None, delay=None):
    """Hộp thư đến: chống trùng theo src (id từ nguồn)."""
    d = BATCH_DELAY.get(typ, 0) if delay is None else delay
    try:
        c.execute("INSERT INTO events(src,type,body,created,ready) VALUES(?,?,?,?,?)",
                  (src, typ, body, NOW().isoformat(), (NOW() + dt.timedelta(minutes=d)).isoformat()))
        c.commit()
        return True
    except sqlite3.IntegrityError:
        return False


def log(msg):
    STATE.mkdir(exist_ok=True)
    with RUN_LOG.open("a", encoding="utf-8") as f:
        f.write(f"{NOW():%Y-%m-%d %H:%M} {msg}\n")


# ---------- 1. hẹn giờ ----------
def fire_timers(c):
    for t in c.execute("SELECT * FROM timers WHERE status='active' AND due<=?", (NOW().isoformat(),)).fetchall():
        add_event(c, t["type"], t["body"] or "", src=f"timer:{t['id']}:{t['due']}")
        if t["kind"] == "schedule":
            due = dt.datetime.fromisoformat(t["due"])
            while due <= NOW():
                due += dt.timedelta(minutes=t["every"])
            c.execute("UPDATE timers SET due=? WHERE id=?", (due.isoformat(), t["id"]))
        else:
            c.execute("UPDATE timers SET status='done' WHERE id=?", (t["id"],))
    c.commit()


def parse_when(s):
    m = re.fullmatch(r"(\d+)([mhd])", s)
    if m:
        n, u = int(m.group(1)), m.group(2)
        unit = {"m": "minutes", "h": "hours", "d": "days"}[u]
        return NOW() + dt.timedelta(**{unit: n})
    return dt.datetime.fromisoformat(s)


# ---------- 2. nguồn sự kiện (không tốn token) ----------
def poll_sources(c):
    sys.path.insert(0, str(ROOT / "tools"))
    # Bình luận mới chưa trả lời
    try:
        import upload
        y = upload.yt()
        ch = y.channels().list(part="id", mine=True).execute()["items"][0]["id"]
        r = y.commentThreads().list(part="snippet", allThreadsRelatedToChannelId=ch, maxResults=20,
                                    order="time").execute()
        for t in r.get("items", []):
            if t["snippet"]["totalReplyCount"]:
                continue
            cm = t["snippet"]["topLevelComment"]
            s = cm["snippet"]
            if s.get("authorChannelId", {}).get("value") == ch:
                continue
            add_event(c, "comments", f"{cm['id']} | {s['videoId']} | {s['authorDisplayName']}: "
                                     f"{s['textOriginal'][:200]}", src=f"cmt:{cm['id']}")
    except SystemExit as e:   # upload.die(): token hỏng → báo anh 1 lần/ngày, không tự đăng nhập
        add_event(c, "auth_problem", f"upload.py báo DỪNG ({e}). Anh cần chạy `upload.py login`.",
                  src=f"auth:{NOW():%Y-%m-%d}", delay=0)
        queue_msg(c, "alert", "Token YouTube hỏng/hết hạn — anh chạy `.venv\\Scripts\\python tools\\upload.py login` giúp em.",
                  urgent=1, src_day=True)
    except Exception as e:  # mạng chập chờn: bỏ qua lần này
        log(f"poll lỗi: {e!r}"[:300])
    # Bài trong lịch tới giờ trong 26 tiếng tới mà chưa "đã hẹn giờ"/"đã đăng"
    row = re.compile(r"^\| (\d\d) \| (\d\d/\d\d/\d{4} \d\d:\d\d) \|(.*)\|([^|]*)\|([^|]*)\|$")
    for ln in (ROOT / "content/calendar.md").read_text(encoding="utf-8").splitlines():
        m = row.match(ln)
        if not m:
            continue
        when = dt.datetime.strptime(m.group(2), "%d/%m/%Y %H:%M")
        status = m.group(4).strip()
        if status not in ("đã hẹn giờ", "đã đăng") and NOW() <= when <= NOW() + dt.timedelta(hours=26):
            add_event(c, "publish_due", f"Bài {m.group(1)} ({m.group(2)}) đang '{status}' — chuẩn bị và đăng/hẹn giờ.",
                      src=f"due:{m.group(1)}:{m.group(2)}", delay=0)


# ---------- 3. worker ----------
RESUME_NOTE = """
!! LẦN CHẠY TRƯỚC BỊ NGẮT GIỮA CHỪNG (tắt máy/treo). Đây là phiên nối lại. Làm TIẾP từ bước cuối trong sổ tiến độ, kiểm tra
kết quả thật (tệp trong output/, video trên kênh) trước khi làm lại bất cứ bước nào. Tệp đang dựng dở thì dựng lại từ đầu.
"""

PROMPT = """Em là agent LUÔN BẬT của kênh YouTube "Dev · AI Dùng Ngay" + trang Facebook "Dev . AI Dùng Ngay".
Lần chạy này do bộ hẹn giờ/sự kiện đánh thức (anh KHÔNG ngồi xem). Thư mục: {root}.

Bộ nhớ — đọc trước, theo thứ tự: CLAUDE.md (lời dặn của anh, luật an toàn), memory/README.md (chỉ mục),
memory/sent.md (tin đã báo anh — đừng lặp lại). Chỉ mở tệp khác khi việc cần tới.

SỔ TIẾN ĐỘ — 15 dòng cuối của memory/progress.md:
{progress}
{resume}
SỰ KIỆN CẦN XỬ LÝ (gom thành 1 lần chạy):
{events}

Cách xử lý từng loại:
- daily_run: làm đúng các bước trong khối ```steps``` của playbooks/daily-run.md (bỏ bước 5b).
- trend_monday: bước 5b trong khối ```steps``` của playbooks/daily-run.md.
- publish_due: chuẩn bị bài đó theo bước 3 khối ```steps``` của playbooks/daily-run.md (thử mẹo → kịch bản → dựng → đăng YouTube),
  rồi đăng Reel Facebook theo playbooks/dang-facebook.md.
- comments: trả lời bằng `tools\\upload.py reply <id> <nội dung>` (lịch sự, đúng chủ đề, bỏ spam).
- check_stats / follow-up tự đặt: làm đúng ghi chú của hẹn giờ, rồi ghi bài học vào docs/research.md.
- user: anh nhắn — làm theo (trong giới hạn CLAUDE.md). answer: anh trả lời câu em hỏi trước đó — làm tiếp.
- auth_problem: KHÔNG đăng nhập; chỉ ghi nhật ký.

Công cụ của agent (chạy bằng {py} tools\\agent.py ...):
- `timer add <2h|1d|ISO> <loại> "<ghi chú>"` — tự hẹn việc sau (vd. sau khi đăng bài NN: `timer add 2d check_stats "Đọc Analytics bài NN"`).
- `send "<tin>"` — chỉ báo anh khi đáng biết (bài đã lên, lỗi cần anh, số liệu bất thường). Mặc định IM LẶNG. ≤ 1 tin/lần chạy, ≤ 3 dòng.
- `ask "<câu hỏi>"` — khi cần anh duyệt (việc ngoài quyền, đăng nhập, tiền, xoá). Hỏi xong thì DỪNG việc đó, làm việc khác.

GHI TIẾN ĐỘ (bắt buộc — anh có thể tắt máy bất cứ lúc nào):
- Xong MỖI bước có kết quả (thử mẹo, chụp cảnh, viết kịch bản, dựng video, đăng YouTube kèm id, đăng Facebook, trả lời bình luận…)
  → chạy ngay `{py} tools\\agent.py note "<bài NN: bước gì xong, tệp/ID ở đâu, bước tiếp>"`.
- Trước khi làm 1 bước, xem sổ tiến độ: bước đã ghi xong thì KHÔNG làm lại. Trước khi đăng: kiểm tra kênh/lịch xem bài đã lên chưa
  (`upload.py stats` hoặc cột ghi chú lịch) để không bao giờ đăng trùng.

Kết thúc mỗi lần chạy:
1. Cập nhật bộ nhớ: memory/tasks.md (việc dở + bước tiếp), logs/journal.md (≤ 8 dòng/ngày), memory/sent.md nếu đã send.
2. Commit + push (không commit output/, state/, token, client_secret).
3. In 1 dòng tóm tắt.
Luật tiết kiệm token trong CLAUDE.md vẫn áp dụng. Gặp captcha/khoá/đăng xuất/cảnh báo → dừng việc đó, `send` báo anh.
"""


def pid_alive(pid):
    """Windows: hỏi tiến trình còn sống không (KHÔNG dùng os.kill — trên Windows nó giết luôn)."""
    import ctypes
    k = ctypes.windll.kernel32
    h = k.OpenProcess(0x1000, False, int(pid))        # PROCESS_QUERY_LIMITED_INFORMATION
    if not h:
        return False
    code = ctypes.c_ulong()
    k.GetExitCodeProcess(h, ctypes.byref(code))
    k.CloseHandle(h)
    return code.value == 259                           # STILL_ACTIVE


def note(text, sid=""):
    """Ghi 1 dòng vào sổ tiến độ (giữ 80 dòng cuối)."""
    PROGRESS.parent.mkdir(exist_ok=True)
    head = "# Sổ tiến độ (agent ghi sau mỗi bước; mở máy lại thì đọc 15 dòng cuối để làm tiếp)\n\n"
    old = PROGRESS.read_text(encoding="utf-8").splitlines()[2:] if PROGRESS.exists() else []
    old.append(f"- {NOW():%d/%m %H:%M}{f' [{sid[:8]}]' if sid else ''} {text}")
    PROGRESS.write_text(head + "\n".join(old[-80:]) + "\n", encoding="utf-8")


def progress_tail(n=15):
    return "\n".join(PROGRESS.read_text(encoding="utf-8").splitlines()[2:][-n:]) if PROGRESS.exists() else "(trống)"


def recover(c):
    """Máy tắt / worker chết giữa chừng → trả sự kiện về hàng đợi, nhớ phiên cũ để nối lại."""
    if not LOCK.exists():
        stuck = c.execute("SELECT COUNT(*) FROM events WHERE status='running'").fetchone()[0]
        if not stuck:
            return False
        info = {}
    else:
        try:
            info = json.loads(LOCK.read_text())
        except (ValueError, OSError):
            info = {"pid": 0}
        if not isinstance(info, dict):                     # khoá kiểu cũ: chỉ có số pid
            info = {"pid": info}
        age = NOW().timestamp() - LOCK.stat().st_mtime
        if pid_alive(info.get("pid", 0)) and age < WORKER_TIMEOUT + 300:
            return True                                   # đang chạy thật
        LOCK.unlink(missing_ok=True)
    c.execute("UPDATE events SET status='pending', ready=? WHERE status='running'", (NOW().isoformat(),))
    if info.get("session"):
        c.execute("INSERT OR REPLACE INTO kv VALUES('resume_session',?)", (info["session"],))
    c.commit()
    note("⚠ Lần chạy trước bị ngắt (tắt máy/treo) — sẽ làm tiếp từ bước ghi cuối.", info.get("session", ""))
    log("RECOVER: lấy lại sự kiện đang dở")
    return False


def worker(c, force=False):
    if recover(c):
        return "đang có worker chạy"
    q = "SELECT * FROM events WHERE status='pending'" + ("" if force else " AND ready<=?")
    evs = c.execute(q + " ORDER BY id", () if force else (NOW().isoformat(),)).fetchall()
    if not evs:
        return "không có việc"
    resume = (c.execute("SELECT v FROM kv WHERE k='resume_session'").fetchone() or [None])[0]
    sid = str(uuid.uuid4())
    LOCK.write_text(json.dumps({"pid": os.getpid(), "session": sid, "started": NOW().isoformat()}))
    ids = [e["id"] for e in evs]
    c.execute(f"UPDATE events SET status='running', tries=tries+1 WHERE id IN ({','.join('?' * len(ids))})", ids)
    c.execute("DELETE FROM kv WHERE k='resume_session'")
    c.commit()
    lines = "\n".join(f"- [{e['type']}] {e['body']}" for e in evs)
    prompt = PROMPT.format(root=ROOT, events=lines, py=PY.relative_to(ROOT), progress=progress_tail(),
                           resume=RESUME_NOTE if resume else "")
    exe = shutil.which("claude") or str(Path.home() / ".local/bin/claude.exe")
    # Lời nhắc đi qua stdin (không qua dòng lệnh) để khỏi vỡ dấu ngoặc/xuống dòng trên Windows.
    # Nối lại phiên bị ngắt (giữ nguyên ngữ cảnh) nếu có; phiên mới luôn có id riêng để lần sau nối được.
    cmd = [exe, "-p", "--permission-mode", "auto", "--model", MODEL, "--chrome", "--output-format", "json"]
    cmd += ["--resume", resume, "--fork-session", "--session-id", sid] if resume else ["--session-id", sid]
    os.environ["AGENT_SESSION"] = sid
    kinds = ", ".join(sorted({e["type"] for e in evs}))
    note(f"▶ Bắt đầu ({kinds}){' — nối lại phiên ' + resume[:8] if resume else ''}", sid)
    log(f"RUN {len(evs)} sự kiện: {kinds}")
    try:
        r = subprocess.run(cmd, cwd=ROOT, input=prompt, capture_output=True, text=True, encoding="utf-8",
                           timeout=WORKER_TIMEOUT, creationflags=NOWIN)
        ok = r.returncode == 0
        try:
            out = json.loads(r.stdout or "{}")
            summary = (out.get("result") or "")[-400:]
            if out.get("is_error"):
                ok = False
        except json.JSONDecodeError:
            summary = (r.stdout or r.stderr)[-400:]
    except subprocess.TimeoutExpired:
        ok, summary = False, "quá 60 phút"
    finally:
        LOCK.unlink(missing_ok=True)
    if resume and not ok and "No conversation found" in summary:   # phiên cũ mất → lần sau chạy phiên mới
        log("phiên cũ không còn, lần sau chạy mới")
    note(("■ Xong: " if ok else "✖ Lỗi: ") + summary.replace("\n", " ")[:200], sid)
    log(("OK " if ok else "LỖI ") + summary.replace("\n", " ")[:400])
    if ok:
        c.execute(f"UPDATE events SET status='done', done=? WHERE id IN ({','.join('?' * len(ids))})",
                  [NOW().isoformat()] + ids)
    else:  # thử lại lần sau; hỏng 3 lần → bỏ và báo anh
        c.execute(f"UPDATE events SET status=CASE WHEN tries>=3 THEN 'failed' ELSE 'pending' END, "
                  f"ready=? WHERE id IN ({','.join('?' * len(ids))})",
                  [(NOW() + dt.timedelta(minutes=30)).isoformat()] + ids)
        if any(e["tries"] + 1 >= 3 for e in evs):
            queue_msg(c, "alert", f"Agent chạy lỗi 3 lần ({summary[:120]}). Xem state/runs.log.", urgent=1)
    c.commit()
    return summary


# ---------- 4. hộp thư đi ----------
def queue_msg(c, kind, body, urgent=0, src_day=False):
    if src_day and c.execute("SELECT 1 FROM outbox WHERE body=? AND created>=?",
                             (body, NOW().strftime("%Y-%m-%d"))).fetchone():
        return
    c.execute("INSERT INTO outbox(kind,body,created,urgent) VALUES(?,?,?,?)", (kind, body, NOW().isoformat(), urgent))
    c.commit()


def toast(title, text):
    ps = ("[Windows.UI.Notifications.ToastNotificationManager,Windows.UI.Notifications,ContentType=WindowsRuntime]>$null;"
          "$x=[Windows.UI.Notifications.ToastNotificationManager]::GetTemplateContent(2);"
          "$t=$x.GetElementsByTagName('text');"
          f"$t.Item(0).AppendChild($x.CreateTextNode({json.dumps(title)}))>$null;"
          f"$t.Item(1).AppendChild($x.CreateTextNode({json.dumps(text)}))>$null;"
          "[Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier("
          "'{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}\\WindowsPowerShell\\v1.0\\powershell.exe').Show("
          "[Windows.UI.Notifications.ToastNotification]::new($x))")
    subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True, creationflags=NOWIN)


def dispatch(c):
    h = NOW().hour
    quiet = h >= QUIET[0] or h < QUIET[1]
    today = NOW().strftime("%Y-%m-%d")
    sent_today = c.execute("SELECT COUNT(*) FROM outbox WHERE status='sent' AND kind='msg' AND sent>=?",
                           (today,)).fetchone()[0]
    for m in c.execute("SELECT * FROM outbox WHERE status='pending' ORDER BY urgent DESC, id").fetchall():
        if quiet and not m["urgent"]:
            break
        if m["kind"] == "msg" and sent_today >= MAX_MSG_PER_DAY:
            continue                      # để mai gửi
        title = {"ask": f"Agent hỏi anh (#{m['id']})", "alert": "Agent cần anh"}.get(m["kind"], "AI Dùng Ngay")
        toast(title, m["body"])
        OUTBOX_MD.parent.mkdir(exist_ok=True)
        with OUTBOX_MD.open("a", encoding="utf-8") as f:
            extra = f"  → trả lời: `python tools\\agent.py answer {m['id']} \"...\"`" if m["kind"] == "ask" else ""
            f.write(f"- {NOW():%d/%m %H:%M} [{m['kind']}] {m['body']}{extra}\n")
        c.execute("UPDATE outbox SET status='sent', sent=? WHERE id=?", (NOW().isoformat(), m["id"]))
        sent_today += m["kind"] == "msg"
    c.commit()


# ---------- lệnh ----------
def main():
    if sys.stdout:  # pythonw (Task Scheduler) không có stdout
        sys.stdout.reconfigure(encoding="utf-8")
    cmd, *a = sys.argv[1:] or ["-h"]
    c = db()
    if cmd == "tick":
        fire_timers(c)
        poll_sources(c)
        res = worker(c)
        dispatch(c)
        c.execute("INSERT OR REPLACE INTO kv VALUES('last_tick',?)", (f"{NOW()} · {res[:200]}",))
        c.commit()
    elif cmd == "run-now":
        fire_timers(c)
        print(worker(c, force=True))
        dispatch(c)
    elif cmd == "note":
        note(" ".join(a), os.environ.get("AGENT_SESSION", ""))
        print("Đã ghi tiến độ.")
    elif cmd == "enqueue":           # lịch ngoài (vd. lịch 21:30 của app Claude) chỉ thả sự kiện, agent tự làm
        new = add_event(c, a[0], " ".join(a[1:]) or a[0], src=f"{a[0]}:{NOW():%Y-%m-%d}", delay=0)
        print(f"Đã thả {a[0]} vào hộp sự kiện." if new else f"{a[0]} hôm nay đã có trong hộp — bỏ qua.")
    elif cmd == "say":
        add_event(c, "user", " ".join(a), src=f"user:{NOW().isoformat()}")
        print("Đã nhận — agent làm ở lần tick tới (≤ 15 phút).")
    elif cmd == "answer":
        q = c.execute("SELECT body FROM outbox WHERE id=?", (int(a[0]),)).fetchone()
        add_event(c, "answer", f"Em đã hỏi: \"{q['body'] if q else '?'}\" — anh trả lời: {' '.join(a[1:])}",
                  src=f"answer:{a[0]}:{NOW().isoformat()}")
        print("Đã nhận câu trả lời.")
    elif cmd == "timer" and a[:1] == ["add"]:
        due = parse_when(a[1])
        c.execute("INSERT INTO timers(name,kind,due,every,type,body) VALUES(?,?,?,?,?,?)",
                  (a[2], "followup", due.isoformat(), None, a[2], " ".join(a[3:])))
        c.commit()
        print(f"Hẹn {a[2]} lúc {due:%d/%m %H:%M}")
    elif cmd in ("send", "ask"):
        queue_msg(c, "msg" if cmd == "send" else "ask", " ".join(a), urgent=int(cmd == "ask"))
        print("Đã xếp vào hộp thư đi.")
    elif cmd == "status":
        print("Lần tick cuối:", (c.execute("SELECT v FROM kv WHERE k='last_tick'").fetchone() or ["chưa"])[0])
        print("\nHộp thư đến (chưa xong):")
        for e in c.execute("SELECT id,type,status,ready,substr(body,1,90) b FROM events "
                           "WHERE status IN ('pending','running','failed') ORDER BY id"):
            print(f"  #{e['id']} {e['type']} {e['status']} (chín lúc {e['ready'][5:16]}) {e['b']}")
        print("\nHẹn giờ:")
        for t in c.execute("SELECT * FROM timers WHERE status='active' ORDER BY due"):
            print(f"  {t['due'][5:16]} {t['kind']:8} {t['type']} {t['body'] or ''}"[:120])
        print("\nTiến độ gần nhất:\n" + progress_tail(8))
        print("\nTin chưa gửi:", c.execute("SELECT COUNT(*) FROM outbox WHERE status='pending'").fetchone()[0])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
