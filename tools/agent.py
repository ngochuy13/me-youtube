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

# Sự kiện nào đợi gom bao lâu trước khi đánh thức Claude (phút).
BATCH_DELAY = {"user": 0, "answer": 0}

# VÒNG CHẠY MÃI — agent là PM quản 2 team (anh giao 09/12/2026):
#   team Marketing (.claude/agents/marketing.md): xu hướng, số liệu, bình luận → bản tin memory/brief.md
#   team Content   (.claude/agents/content.md):   làm video theo bản tin, tối ưu bài liên quan
# Mỗi lần chạy PM giao ĐÚNG 1 việc; 5 việc chạy LIỀN nhau trong 1 lượt tick (anh: "nguyên một vòng cách nhau 1h"),
# xong việc 5 thì nghỉ CYCLE_GAP phút rồi mới bắt đầu vòng mới.
CYCLE_GAP = int(os.environ.get("AGENT_GAP_MIN", "60"))
CYCLE = [
    ("mkt_trend", "Giao team MARKETING — việc 1 (Xu hướng): tra xu hướng AI mới, ghi docs/research.md mục Trend, "
                  "cập nhật phần 'Xu hướng đáng làm' trong memory/brief.md."),
    ("mkt_report", "Giao team MARKETING — việc 2 (Số liệu): đọc số liệu các video đã đăng (YouTube + Facebook), so với lần "
                   "trước: bài nào tăng/giảm tương tác, vì sao; cập nhật phần 'Số liệu' trong memory/brief.md."),
    ("mkt_comments", "Giao team MARKETING — việc 3 (Bình luận): trả lời mọi bình luận chưa trả lời (YouTube, Facebook nếu "
                     "được); gom câu hỏi khán giả; chốt 'Đề xuất cho Content' trong memory/brief.md."),
    ("content_make", "Giao team CONTENT — việc 4 (Sản xuất): theo memory/brief.md, chỉnh ý tưởng sắp tới trong lịch và làm "
                     "+ đăng (YouTube + Facebook) bài sớm nhất chưa hẹn giờ."),
    ("content_optimize", "Giao team CONTENT — việc 5 (Tối ưu): theo 'Bài cũ nên tối ưu' trong memory/brief.md, sửa tiêu đề/mô "
                         "tả (≤ 2 video/ngày), nối link bài liên quan. Không có gì đáng sửa thì viết sẵn kịch bản bài kế."),
]
CYCLE_TYPES = [t for t, _ in CYCLE]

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
    return c


def schedule_stage(c, typ, minutes):
    body = dict(CYCLE)[typ]
    due = NOW() + dt.timedelta(minutes=minutes)
    c.execute("INSERT INTO timers(name,kind,due,every,type,body) VALUES(?,?,?,?,?,?)",
              (typ, "cycle", due.isoformat(), None, typ, body))
    c.commit()
    return due


def ensure_cycle(c):
    """Vòng phải luôn có đúng 1 bước đang chờ (hẹn giờ hoặc sự kiện). Mất (DB mới, lỗi) → bắt đầu lại từ bước 1."""
    marks = ",".join("?" * len(CYCLE_TYPES))
    alive = c.execute(f"SELECT 1 FROM timers WHERE status='active' AND type IN ({marks})", CYCLE_TYPES).fetchone() \
        or c.execute(f"SELECT 1 FROM events WHERE status IN ('pending','running') AND type IN ({marks})",
                     CYCLE_TYPES).fetchone()
    if not alive:
        schedule_stage(c, CYCLE_TYPES[0], 0)
        log("vòng: bắt đầu từ bước 1")


def advance_cycle(c, evs):
    """Gọi sau 1 lần chạy: bước nào xong hẳn (done/failed) → hẹn bước kế tiếp sau CYCLE_GAP phút."""
    for e in evs:
        if e["type"] not in CYCLE_TYPES:
            continue
        st = c.execute("SELECT status FROM events WHERE id=?", (e["id"],)).fetchone()["status"]
        if st in ("done", "failed"):
            nxt = CYCLE_TYPES[(CYCLE_TYPES.index(e["type"]) + 1) % len(CYCLE_TYPES)]
            due = schedule_stage(c, nxt, CYCLE_GAP if nxt == CYCLE_TYPES[0] else 0)
            note(f"⏭ Hẹn {nxt} lúc {due:%H:%M}")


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
    """Chỉ kiểm tra token YouTube (rẻ, không tốn token Claude). Bình luận/bài đăng do vòng 4 bước lo."""
    sys.path.insert(0, str(ROOT / "tools"))
    try:
        import upload
        upload.yt().channels().list(part="id", mine=True).execute()
    except SystemExit as e:   # upload.die(): token hỏng → báo anh 1 lần/ngày, không tự đăng nhập
        add_event(c, "auth_problem", f"upload.py báo DỪNG ({e}). Anh cần chạy `upload.py login`.",
                  src=f"auth:{NOW():%Y-%m-%d}", delay=0)
        queue_msg(c, "alert", "Token YouTube hỏng/hết hạn — anh chạy `.venv" + "\\" + "Scripts" + "\\" +
                  "python tools" + "\\" + "upload.py login` giúp em.", urgent=1, src_day=True)
    except Exception as e:  # mạng chập chờn: bỏ qua lần này
        log(f"poll lỗi: {e!r}"[:300])


# ---------- 3. worker ----------
RESUME_NOTE = """
!! LẦN CHẠY TRƯỚC BỊ NGẮT GIỮA CHỪNG (tắt máy/treo). Đây là phiên nối lại. Làm TIẾP từ bước cuối trong sổ tiến độ, kiểm tra
kết quả thật (tệp trong output/, video trên kênh) trước khi làm lại bất cứ bước nào. Tệp đang dựng dở thì dựng lại từ đầu.
"""

PROMPT = """Em là PM — agent LUÔN BẬT quản team Marketing + team Content của kênh YouTube "Dev · AI Dùng Ngay" + trang Facebook "Dev . AI Dùng Ngay".
Lần chạy này do bộ hẹn giờ/sự kiện đánh thức (anh KHÔNG ngồi xem). Thư mục: {root}.

Bộ nhớ — đọc trước, theo thứ tự: CLAUDE.md (lời dặn của anh, luật an toàn), memory/README.md (chỉ mục),
memory/sent.md (tin đã báo anh — đừng lặp lại), memory/board.md (bảng việc PM). Chỉ mở tệp khác khi việc cần tới.

SỔ TIẾN ĐỘ — 15 dòng cuối của memory/progress.md:
{progress}
{resume}
SỰ KIỆN CẦN XỬ LÝ (gom thành 1 lần chạy):
{events}

Cách xử lý từng loại:
- mkt_* / content_*: 1 việc của vòng. Em là PM, KHÔNG tự làm việc của team. Cách làm:
  1. Đọc memory/board.md (bảng việc của em) + memory/brief.md (bản tin Marketing).
  2. Quyết định: giao nguyên việc, chỉnh trọng tâm (vd. bài 07 kém → bảo Marketing tìm lý do), hoặc BỎ QUA nếu vô ích
     (vd. Content chưa có bản tin mới, lịch đã đủ bài) — ghi lý do vào board.
  3. Giao bằng công cụ Agent: subagent_type "marketing" hoặc "content"; prompt = việc cụ thể + bối cảnh cần thiết từ board/brief.
  4. Kiểm kết quả thật (bản tin đã cập nhật, tệp/ID video, bình luận đã trả lời). Thiếu/sai → giao lại 1 lần, vẫn hỏng → ghi board.
  5. Cập nhật memory/board.md (≤ 30 dòng, ghi đè): vòng hiện tại, team nào vừa làm gì, việc dở, quyết định cho việc kế.
- check_stats: giao team marketing. Follow-up đăng bài/Reel (vd. publish_due): giao team content.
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
    advance_cycle(c, evs)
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
        ensure_cycle(c)
        poll_sources(c)
        start = NOW()
        for _ in range(len(CYCLE) + 3):   # chạy liền các việc đã chín (cả vòng), tối đa 5 tiếng
            fire_timers(c)
            res = worker(c)
            dispatch(c)
            if res in ("không có việc", "đang có worker chạy") or NOW() - start > dt.timedelta(hours=5):
                break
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
