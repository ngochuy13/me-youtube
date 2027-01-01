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
  sprint <bài> <bài> … | off   làm liên tục, không nghỉ, tới khi các bài này hẹn giờ xong
  make-off <YYYY-MM-DD> | off  ngưng làm bài mới tới ngày đó (tự bật lại), dồn sức sửa mở đầu; bài đã hẹn giờ vẫn lên
  enqueue <loại> [ghi chú]     lịch ngoài thả sự kiện (1 lần/ngày/loại), vd. enqueue daily_run
  say "<lời nhắn>"             anh giao việc bất kỳ lúc nào → agent làm ở lần tick tới (≤ 15 phút)
  answer <id> "<trả lời>"      anh trả lời câu agent hỏi (ask)
  timer add <khi> <loại> [ghi chú]   agent tự hẹn: <khi> = 2h | 30m | 1d | 2026-12-11T09:00
  send "<tin>"                 agent báo anh (tối đa 3 tin/ngày, không gửi 23:00–07:00 trừ khi khẩn)
  ask "<câu hỏi>"              agent xin duyệt/hỏi; câu trả lời quay về thành sự kiện mới
  note "<tiến độ>"             agent ghi 1 bước vừa xong vào memory/progress.md (tắt máy vẫn còn)
  status                       xem hộp thư, hẹn giờ, tiến độ, lần chạy gần nhất
  run-now                      chạy worker ngay (bỏ qua thời gian chờ gom)
  plan-reset [ISO | off]       anh vừa đặt lại hạn mức gói giữa tuần → đếm tiền tuần lại từ lúc đó (trống = bây giờ)
  web [cổng]                   trang theo dõi trên máy: http://127.0.0.1:8765 (từng vòng, từng việc, kết quả)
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
CUT_USD_MIN = 0.08                # phiên bị cắt vì hết giờ không trả về chi phí → ước theo phút để mức tuần không đếm thiếu
MAX_MSG_PER_DAY = 3
AUTH_NAG_H = 3                    # token hỏng → nhắc anh lại sau bấy nhiêu giờ
QUIET = (23, 7)                   # giờ im lặng
NOWIN = getattr(subprocess, "CREATE_NO_WINDOW", 0)   # chạy ngầm, không bật cửa sổ đen
MODEL = os.environ.get("AGENT_MODEL", "sonnet")
# 21/12/2026 (anh duyệt): việc nhẹ — script đã gom sẵn, Claude chỉ đọc + viết ngắn — chạy Haiku cho rẻ.
# Lần đầu mới dùng Haiku; Haiku hỏng thì lần thử lại tự về MODEL (Sonnet). Dựng/tối ưu bài luôn MODEL.
LIGHT_MODEL = os.environ.get("AGENT_LIGHT_MODEL", "haiku")
LIGHT_KINDS = {"mkt_comments", "mkt_report"}

# Sự kiện nào đợi gom bao lâu trước khi đánh thức Claude (phút).
BATCH_DELAY = {"user": 0, "answer": 0}

# VÒNG CHẠY MÃI — agent là PM quản 2 team (anh giao 09/12/2026):
#   team Marketing (.claude/agents/marketing.md): xu hướng, số liệu, bình luận → bản tin memory/brief.md
#   team Content   (.claude/agents/content.md):   làm video theo bản tin, tối ưu bài liên quan
# Mỗi lần chạy PM giao ĐÚNG 1 việc; 5 việc chạy LIỀN nhau trong 1 lượt tick (anh: "nguyên một vòng cách nhau 1h"),
# xong việc 5 thì nghỉ CYCLE_GAP phút rồi mới bắt đầu vòng mới.
CYCLE_GAP = int(os.environ.get("AGENT_GAP_MIN", "60"))
CYCLE = [
    ("mkt_trend", "Giao team MARKETING — việc 1 (Xu hướng): EM TỰ TÌM VÀ TỰ CHỌN bằng WebSearch (anh chốt 01/01/2027: tìm xu "
                  "hướng là việc của Claude, không giao model trên máy). Đọc docs/scout/trend.md (script chỉ gom tiêu đề 7 ngày, chưa ai "
                  "chọn) để biết đang có gì, rồi WebSearch 3–5 lượt: tính năng AI mới ra, mẹo AI đang được xem nhiều, câu hỏi đời thật "
                  "người Việt đang tìm dịp này. Ý nào định chọn phải kiểm ở nguồn chính thức/uy tín: còn đúng, MIỄN PHÍ, dùng được ở VN, trên "
                  "web máy tính, thử được bằng 1 câu lệnh. Chrome mở YouTube Studio › Số liệu phân tích › tab Nghiên cứu 1 lần "
                  "(get_page_text max_chars 4000, đóng tab). BẮT BUỘC có kết quả trong content/calendar.md: thêm 3–4 dòng 'ý tưởng' "
                  "(ghi chú 'TREND dd/mm: <tên>' + link nguồn) vào khung trống GẦN HÔM NAY NHẤT: ngày 02/01–09/01/2027 dùng khung tạm 16:00 (mỗi ngày 1 bài), từ 10/01 mới dùng 07:00/12:00/19:00/21:30, KHÔNG nhảy cóc sang 10/01 khi 16:00 còn trống; mở đầu "
                  "theo kiểu bài 53 (câu hỏi đời thật → con số/điều cụ thể kiểm được). Ý nhạt thì thà thêm ít hơn và ghi lý do vào brief. "
                  "Ghi gọn docs/research.md mục Trend (ngày + nguồn), cập nhật 'Xu hướng đáng làm' trong memory/brief.md. Xong chạy "
                  "`tools/scout.py trend-done`."),
    ("mkt_report", "Giao team MARKETING — việc 2 (Số liệu): số liệu YouTube script đã gom sẵn ở docs/scout/report.md + mục 'Số liệu' "
                   "của brief (0 token) — KHÔNG chạy lại upload.py stats. CHẤM BÀI THEO LIKE + BÌNH LUẬN của người xem, KHÔNG theo view "
                   "(script đã xếp loại sẵn). Facebook/Instagram/TikTok xem 1 lần mỗi nơi, cũng ghi like + bình luận. XẾP LOẠI BÀI theo mục 'Xếp loại bài' trong .claude/agents/marketing.md (view cao mà không ai "
                   "like/bình luận KHÔNG phải bài thắng) → ghi vào phần 'Bài thắng' của brief, kèm tỉ lệ phản ứng theo nhóm đề tài. "
                   "THẮNG mà chưa có loạt tiếp theo trong content/calendar.md thì thêm 3–4 ý cùng khuôn (số mới, mỗi ngày tối đa "
                   "1 bài cùng khuôn), ghi 'thắng: bài X' ở cột ghi chú, rồi chạy `tools/scout.py checked <số bài>`. Nguồn view: lấy đúng cột Shorts%/Tìm% của upload.py stats, không đoán."),
    ("mkt_comments", "Giao team MARKETING — việc 3 (Bình luận): trả lời mọi bình luận chưa trả lời (YouTube; Facebook, "
                     "Instagram, TikTok nếu được); gom câu hỏi khán giả; chốt 'Đề xuất cho Content' trong memory/brief.md "
                     "(đọc mục 'Số liệu' + 'Xu hướng' script đã cập nhật trong brief, không gom lại)."),
    ("content_make", "Giao team CONTENT — việc 4 (Sản xuất): theo memory/brief.md, chỉnh ý tưởng sắp tới trong lịch và SOẠN KỊCH "
                     "BẢN (`style: anim`, mở đầu kiểu bài 53: câu hỏi đời thật → con số/điều cụ thể) cho 1–2 bài chưa hẹn giờ có giờ đăng gần "
                     "nhất PHÍA TRƯỚC, ưu tiên dòng ghi chú `TREND` (ý tưởng quá giờ chỉ để lấp khung trống), "
                     "rồi `tools/pipeline.py add <kịch bản>` cho từng bài và KẾT THÚC. Dây chuyền tự thử câu lệnh, dựng, kiểm tra, "
                     "nghiệm thu, hẹn giờ YouTube rồi tự báo; KHÔNG chờ, KHÔNG tự dựng/đăng. Bài `pipeline.py status` báo KẸT thì bỏ qua, làm bài khác."),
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
    CREATE TABLE IF NOT EXISTS rounds(id INTEGER PRIMARY KEY, started TEXT, ended TEXT);
    CREATE TABLE IF NOT EXISTS runs(id INTEGER PRIMARY KEY, round INTEGER, session TEXT, kinds TEXT, started TEXT,
        ended TEXT, ok INTEGER, summary TEXT, cost REAL, turns INTEGER, commits TEXT, files TEXT);
    CREATE TABLE IF NOT EXISTS notes(id INTEGER PRIMARY KEY, ts TEXT, session TEXT, text TEXT);
    """)
    return c


def schedule_stage(c, typ, minutes, body=None):
    body = body or dict(CYCLE)[typ]
    due = NOW() + dt.timedelta(minutes=minutes)
    c.execute("INSERT INTO timers(name,kind,due,every,type,body) VALUES(?,?,?,?,?,?)",
              (typ, "cycle", due.isoformat(), None, typ, body))
    c.commit()
    return due


def ensure_cycle(c):
    """Vòng phải luôn có đúng 1 bước đang chờ (hẹn giờ hoặc sự kiện). Mất (DB mới, lỗi) → bắt đầu lại từ bước 1."""
    if not cycle_alive(c):
        schedule_stage(c, CYCLE_TYPES[0], 0)
        log("vòng: bắt đầu từ bước 1")


def cycle_alive(c):
    """Vòng còn bước đang chờ (hẹn giờ hoặc sự kiện chưa xong)?"""
    marks = ",".join("?" * len(CYCLE_TYPES))
    return c.execute(f"SELECT 1 FROM timers WHERE status='active' AND kind='cycle' AND type IN ({marks})", CYCLE_TYPES).fetchone() \
        or c.execute(f"SELECT 1 FROM events WHERE status IN ('pending','running') AND type IN ({marks})",
                     CYCLE_TYPES).fetchone()


def new_round(c, ts):
    """Mở vòng mới; vòng cũ nào còn để ngỏ (tiến trình chết, mã cũ) thì đóng theo bước cuối của nó."""
    c.execute("UPDATE rounds SET ended=COALESCE((SELECT MAX(ended) FROM runs WHERE round=rounds.id), ?) "
              "WHERE ended IS NULL", (ts,))
    return c.execute("INSERT INTO rounds(started) VALUES(?)", (ts,)).lastrowid


def advance_cycle(c, evs, worked=True):
    """Gọi sau 1 lần chạy: bước nào xong hẳn (done/failed) → hẹn bước kế tiếp sau CYCLE_GAP phút."""
    for e in evs:
        if e["type"] not in CYCLE_TYPES:
            continue
        st = c.execute("SELECT status FROM events WHERE id=?", (e["id"],)).fetchone()["status"]
        if st in ("done", "failed"):
            if cycle_alive(c):      # 13/12/2026: sự kiện trùng không được đẻ thêm bước — vòng chỉ có 1 bước chờ
                continue
            if sprint_next(c, worked):
                continue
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
        c.execute("DELETE FROM kv WHERE k='auth_bad'")      # token tốt lại → tắt băng đỏ trên trang theo dõi
        c.commit()
    except SystemExit as e:   # upload.die(): token hỏng → báo anh, không tự đăng nhập; bài vẫn đăng qua Chrome
        add_event(c, "auth_problem", f"upload.py báo DỪNG ({e}). Anh cần chạy `upload.py login`. "
                  "Bài tới giờ thì đăng YouTube qua Chrome (playbooks/dang-youtube-chrome.md).",
                  src=f"auth:{NOW():%Y-%m-%d}", delay=0)
        c.execute("INSERT OR IGNORE INTO kv VALUES('auth_bad',?)", (NOW().isoformat(),))
        c.commit()
        # 18/12/2026: anh không thấy tin báo 1 lần/ngày → nhắc lại mỗi AUTH_NAG_H giờ (trừ giờ im lặng) tới khi login.
        body = ("Token YouTube hỏng/hết hạn — anh chạy `.venv\\Scripts\\python tools\\upload.py login` giúp em. "
                "Trong lúc chờ, em đăng YouTube qua Chrome.")
        last = c.execute("SELECT MAX(created) FROM outbox WHERE kind='alert' AND body=?", (body,)).fetchone()[0]
        if not last or NOW() - dt.datetime.fromisoformat(last) >= dt.timedelta(hours=AUTH_NAG_H):
            queue_msg(c, "alert", body, urgent=1)
    except Exception as e:  # mạng chập chờn: bỏ qua lần này
        log(f"poll lỗi: {e!r}"[:300])


def git(*args):
    try:
        return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, encoding="utf-8",
                              creationflags=NOWIN, timeout=30).stdout.strip()
    except Exception:
        return ""


def sync_progress(c):
    """Đồng bộ memory/progress.md + state/runs.log vào bảng rounds/runs/notes (chạy lại bao nhiêu lần cũng được).
    Bù cho lần chạy bằng mã cũ hoặc tiến trình chết giữa chừng — những gì không kịp ghi vào DB."""
    year = NOW().year
    pat = re.compile(r"^- (\d\d/\d\d \d\d:\d\d)(?: \[(\w{8})\])? (.*)$")
    rows = []
    for ln in (PROGRESS.read_text(encoding="utf-8").splitlines() if PROGRESS.exists() else []):
        m = pat.match(ln)
        if m:
            ts = dt.datetime.strptime(f"{year}/{m.group(1)}", "%Y/%d/%m %H:%M").isoformat()
            rows.append((ts, m.group(2) or "", m.group(3)))
    oks = []
    for ln in (RUN_LOG.read_text(encoding="utf-8").splitlines() if RUN_LOG.exists() else []):
        if ln[17:20] in ("OK ", "LỖI"):
            oks.append((ln[:16].replace(" ", "T") + ":00", ln[17:].split(" ", 1)[1] if " " in ln[17:] else ""))
    for ts, sid, text in rows:
        if not c.execute("SELECT 1 FROM notes WHERE session=? AND text=? AND substr(ts,1,16)=substr(?,1,16)",
                         (sid, text, ts)).fetchone():
            c.execute("INSERT INTO notes(ts,session,text) VALUES(?,?,?)", (ts, sid, text))
        if not sid:
            continue
        if text.startswith("▶ Bắt đầu") and not c.execute("SELECT 1 FROM runs WHERE session=?", (sid,)).fetchone():
            kinds = text[text.find("(") + 1:text.find(")")]
            rnd = None
            if any(k in CYCLE_TYPES for k in kinds.split(", ")):
                if CYCLE_TYPES[0] in kinds or not c.execute("SELECT 1 FROM rounds").fetchone():
                    rnd = new_round(c, ts)
                else:
                    rnd = c.execute("SELECT MAX(id) FROM rounds").fetchone()[0]
            c.execute("INSERT INTO runs(round,session,kinds,started) VALUES(?,?,?,?)", (rnd, sid, kinds, ts))
        elif text[:1] in ("■", "✖", "⚠"):
            r = c.execute("SELECT id,kinds,round FROM runs WHERE session=? AND ended IS NULL", (sid,)).fetchone()
            if not r:
                continue
            if text[0] == "⚠":     # recover(): tiến trình chết → agent tự nối lại ở phiên sau
                c.execute("UPDATE runs SET ended=?, ok=-1, summary=? WHERE id=?",
                          (ts, "Bị ngắt (tắt máy/treo). Agent tự nối lại ở lần chạy sau.", r["id"]))
                continue
            full = next((m for t, m in oks if t >= ts[:16]), text[7:])
            c.execute("UPDATE runs SET ended=?, ok=?, summary=COALESCE(summary,?) WHERE id=?",
                      (ts, int(text[0] == "■"), full, r["id"]))
            if text[0] == "■" and CYCLE_TYPES[-1] in (r["kinds"] or ""):
                c.execute("UPDATE rounds SET ended=? WHERE id=?", (ts, r["round"]))
    c.commit()


# ---------- 3. worker ----------
RESUME_NOTE = """
!! LẦN CHẠY TRƯỚC BỊ NGẮT GIỮA CHỪNG (tắt máy/treo). Đây là phiên nối lại. Làm TIẾP từ bước cuối trong sổ tiến độ, kiểm tra
kết quả thật (tệp trong output/, video trên kênh) trước khi làm lại bất cứ bước nào. Tệp đang dựng dở thì dựng lại từ đầu.
"""

PROMPT = """Em là PM — agent LUÔN BẬT quản team Marketing + team Content của kênh YouTube "Dev · AI Dùng Ngay" + trang Facebook "Dev . AI Dùng Ngay" + Instagram @ngochuy13 + TikTok @dev.aidungngay.
Lần chạy này do bộ hẹn giờ/sự kiện đánh thức (anh KHÔNG ngồi xem). Thư mục: {root}.

Bộ nhớ — đọc trước, theo thứ tự: CLAUDE.md (lời dặn của anh, luật an toàn), memory/README.md (chỉ mục),
memory/sent.md (tin đã báo anh — đừng lặp lại), memory/board.md (bảng việc PM). Chỉ mở tệp khác khi việc cần tới.

SỔ TIẾN ĐỘ — 15 dòng cuối của memory/progress.md:
{progress}
{resume}{pause}
SỰ KIỆN CẦN XỬ LÝ (gom thành 1 lần chạy):
{events}

Cách xử lý từng loại:
- mkt_* / content_*: 1 việc của vòng. Em là PM, KHÔNG tự làm việc của team. Cách làm:
  1. Đọc memory/board.md (bảng việc của em) + memory/brief.md (bản tin Marketing).
  2. Quyết định: giao nguyên việc, chỉnh trọng tâm (vd. bài 07 kém → bảo Marketing tìm lý do), hoặc BỎ QUA nếu vô ích
     (vd. Content chưa có bản tin mới, lịch đã đủ bài) — ghi lý do vào board.
  3. Giao bằng công cụ Agent: subagent_type "marketing" hoặc "content"; prompt = việc cụ thể + bối cảnh cần thiết từ board/brief.
     LUÔN CHỜ team làm xong trong lượt này: KHÔNG dùng run_in_background, KHÔNG kết thúc lượt khi team còn chạy —
     phiên em tắt là team bị giết giữa chừng (13/12: Content chết lúc đang hẹn Reel FB bài 35, tab treo).
  4. Kiểm kết quả thật (bản tin đã cập nhật, tệp/ID video, bình luận đã trả lời). Thiếu/sai → giao lại 1 lần, vẫn hỏng → ghi board.
  5. Cập nhật memory/board.md (≤ 30 dòng, ghi đè): vòng hiện tại, team nào vừa làm gì, việc dở, quyết định cho việc kế.
- check_stats: giao team marketing. Follow-up đăng bài/Reel (vd. publish_due): giao team content.
- LÀM VIDEO MỚI: chỉ soạn kịch bản rồi `{py} tools\\pipeline.py add <kịch bản>`, xong là hết việc. Dây chuyền (code) tự thử câu lệnh →
  dựng → kiểm tra → nghiệm thu → hẹn giờ YouTube, hỏng hay xong đều tự gửi sự kiện. KHÔNG chờ, KHÔNG chạy try_prompt/render/qa/upload tay.
  `add` trả mã 3 = in ra chỗ phải sửa: sửa rồi add lại.
- pipe_fix: dây chuyền trả bài về. Tự sửa đúng chỗ được nêu (không cần giao team, không viết lại cả bài) rồi `pipeline.py add` lại.
- pipe_posted: bài đã lên YouTube. Giao team content làm ĐÚNG phần còn lại ghi trong sự kiện (Reel FB, TikTok); không mở lại video.
- Dựng tay (chỉ khi sửa bộ dựng hoặc dây chuyền hỏng): chỉ dùng `{py} tools\\render.py start <kịch bản>` rồi `render.py wait <kịch bản>` (gọi lại tới khi XONG). KHÔNG chạy
  make_video.py trực tiếp hay chạy nền: phiên tắt là bản dựng chết (bài 32 mất 3 lần). `start` trả mã 3 + danh sách lỗi = phiên
  soát kịch bản (Haiku, chỉ báo) thấy lỗi: sửa kịch bản theo lỗi đúng, bỏ qua lỗi sai, rồi start lại (lần 2 không chặn nữa). Nghi treo → xem `render.py status`;
  KHÔNG kill tiến trình node/claude nào khác (node của gitnexus, ollama-local là công cụ máy anh, không phải bản dựng).
- user: anh nhắn — làm theo (trong giới hạn CLAUDE.md). answer: anh trả lời câu em hỏi trước đó — làm tiếp.
- auth_problem: KHÔNG đăng nhập, KHÔNG bấm cấp quyền OAuth. Việc đăng bài vẫn làm tiếp: Content đăng YouTube qua Studio trên Chrome
  của anh (đã đăng nhập sẵn) theo playbooks/dang-youtube-chrome.md. Không có gì khác để làm thì chỉ ghi nhật ký.

Công cụ của agent (chạy bằng {py} tools\\agent.py ...):
- `timer add <2h|1d|ISO> <loại> "<ghi chú>"` — tự hẹn việc sau (vd. sau khi đăng bài NN: `timer add 2d check_stats "Đọc Analytics bài NN"`).
- `send "<tin>"` — chỉ báo anh khi đáng biết (bài đã lên, lỗi cần anh, số liệu bất thường). Mặc định IM LẶNG. ≤ 1 tin/lần chạy, ≤ 3 dòng.
- `ask "<câu hỏi>"` — khi cần anh duyệt (việc ngoài quyền, đăng nhập, tiền, xoá). Hỏi xong thì DỪNG việc đó, làm việc khác.

GHI TIẾN ĐỘ (bắt buộc — anh có thể tắt máy bất cứ lúc nào):
- Ghi chú viết **tiếng Việt CÓ DẤU** (anh đọc trên trang theo dõi http://127.0.0.1:8765), 1 dòng, nêu kết quả cụ thể (tệp, link, số).
- Xong MỖI bước có kết quả (viết kịch bản, thử câu lệnh, dựng video, đăng YouTube kèm id, đăng Facebook/Instagram, đăng TikTok, trả lời bình luận…)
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
    try:   # bản đầy đủ cho trang web (sổ .md chỉ giữ 80 dòng)
        with sqlite3.connect(DB) as k:
            k.execute("INSERT INTO notes(ts,session,text) VALUES(?,?,?)", (NOW().isoformat(), sid[:8], text))
    except sqlite3.Error:
        pass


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


# Phiên claude -p gọn: chỉ nạp các tool agent dùng (bớt ~half ngữ cảnh nền mỗi lượt), không skill, không MCP khác.
LEAN = ["--strict-mcp-config", "--disable-slash-commands", "--tools",
        "Bash,PowerShell,Read,Edit,Write,Glob,Grep,Agent,WebSearch,WebFetch,ToolSearch"]
# Bước của vòng cách lần chạy THẬT trước ít nhất bấy nhiêu giờ mới đáng mở phiên Claude (0 = chỉ theo điều kiện riêng).
STAGE_MIN_H = {"mkt_trend": 168, "mkt_report": 168, "mkt_comments": 72, "content_make": 0, "content_optimize": 20}
TREND_LOW_H = 24         # lịch < IDEAS_MIN ý tưởng → tìm xu hướng sớm hơn, nhưng cách lần trước ít nhất bấy nhiêu giờ
# 01/01/2027 (anh: "tìm xu hướng nên tìm bằng Claude"): mkt_trend luôn do Claude tìm + chọn, scout.py chỉ gom tiêu đề.
# 21/12/2026 (anh: "tiết kiệm token nhất có thể, để dành dựng video"): việc Marketing gom bằng tools/scout.py trước
# (API YouTube + Google News; Qwen trên máy chỉ xếp nhóm đề tài, 0 token Claude); Claude chỉ mở khi script báo cần quyết định
# (ứng viên thắng, bình luận cần trả lời) hoặc theo nhịp ở trên (Studio Research/FB/IG/TikTok không có API).


def scout(kind):
    """Chạy tools/scout.py → (cần Claude?, lý do). Script lỗi → để Claude làm như cũ."""
    try:
        r = subprocess.run([str(PY), "-X", "utf8", "tools/scout.py", kind], cwd=ROOT, capture_output=True, text=True,
                           encoding="utf-8", timeout=600, creationflags=NOWIN)
        last = (r.stdout.strip().splitlines() or [""])[-1]
        if r.returncode == 0 and last.startswith(("OK:", "CLAUDE:")):
            return last.startswith("CLAUDE:"), last.split(":", 1)[1].strip()
        log(f"scout {kind}: rc={r.returncode} {(r.stderr or last)[-300:]}")
    except Exception as e:
        log(f"scout {kind}: {e}")
    return True, "script gom lỗi"


def hours_since_ok(c, typ):
    r = c.execute("SELECT MAX(ended) FROM runs WHERE ok=1 AND (',' || REPLACE(kinds,' ','') || ',') LIKE ?",
                  (f"%,{typ},%",)).fetchone()[0]
    return (NOW() - dt.datetime.fromisoformat(r)).total_seconds() / 3600 if r else 1e9


def calendar_ahead():
    """(giờ đăng của bài sớm nhất chưa hẹn giờ, trạng thái của nó, số dòng "ý tưởng" còn lại) — đọc content/calendar.md.
    Dòng "ý tưởng" đã quá giờ không tính: không thì vài ý cũ bị kẹt làm vòng nào cũng mở Claude."""
    first, ideas = None, 0
    for ln in (ROOT / "content/calendar.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"\|\s*\d+\s*\|\s*(\d\d/\d\d/\d{4} \d\d:\d\d)[^|]*\|[^|]*\|[^|]*\|\s*([^|]+?)\s*\|", ln)
        if not m or m[2] in ("đã hẹn giờ", "đã đăng"):
            continue
        when = dt.datetime.strptime(m[1], "%d/%m/%Y %H:%M")
        if m[2] == "ý tưởng":
            if when < NOW():
                continue
            ideas += 1
        if first is None or when < first[0]:
            first = (when, m[2])
    return (first or (None, None)) + (ideas,)


IDEAS_MIN = 12          # 4 bài/ngày → luôn giữ ≥ 3 ngày ý tưởng phía trước
MAKE_AHEAD_H = 36       # bài chưa hẹn giờ sớm nhất còn xa hơn bấy nhiêu giờ (và đã có kịch bản) → chưa cần làm


# LÀM LIÊN TỤC (anh, 20/12/2026: "làm suốt cho tới khi xong hết, không được dừng nghỉ"): `agent.py sprint 45 32 …` →
# chỉ chạy content_make nối nhau, không nghỉ giữa vòng, bỏ mức ngày + mức 5 giờ (vẫn giữ mức TUẦN), tới khi mọi bài trong
# danh sách "đã hẹn giờ"/"đã đăng". SPRINT_STUCK phiên liền không xong thêm bài nào → tự tắt và báo anh (khỏi đốt token vô ích).
SPRINT_STUCK = 5


def sprint_get(c):
    r = c.execute("SELECT v FROM kv WHERE k='sprint'").fetchone()
    return json.loads(r[0]) if r else None


def sprint_set(c, sp):
    if sp:
        c.execute("INSERT OR REPLACE INTO kv VALUES('sprint',?)", (json.dumps(sp),))
    else:
        c.execute("DELETE FROM kv WHERE k='sprint'")
    c.commit()


def sprint_left(ids):
    """Các bài trong danh sách chưa hẹn giờ/chưa đăng, giữ thứ tự ưu tiên."""
    st = {}
    for ln in (ROOT / "content/calendar.md").read_text(encoding="utf-8").splitlines():
        cells = [x.strip() for x in ln.split("|")]
        if len(cells) > 6 and cells[1].isdigit():
            st[int(cells[1])] = cells[5]
    return [i for i in ids if not st.get(i, "ý tưởng").startswith(("đã hẹn giờ", "đã đăng"))]


# NGƯNG LÀM BÀI MỚI (anh duyệt 27/12/2026: "ngừng luôn đi để làm sửa lại chất lượng"): `agent.py make-off 2027-01-09`.
# Hết hạn tự bật lại. Vẫn chạy: hẹn FB/TikTok bài đã xong (pipe_posted), sửa bài dây chuyền trả về (pipe_fix), bình luận, số liệu.
HOOK_BODY = (
    "ĐANG NGƯNG LÀM BÀI MỚI — giao team CONTENT việc SỬA CHẤT LƯỢNG MỞ ĐẦU (thay cho việc 5 thường lệ, mỗi ngày 1 phiên). "
    "Lần đầu: từ docs/scout/report.md so 2 giây đầu của bài 53, 16, 41 với các bài còn lại (đọc cảnh `## hook` trong content/scripts), "
    "ghi 3–4 kiểu mở đầu khác hẳn nhau kèm mẫu vào docs/research.md mục 'Kiểu mở đầu để thử' (mẫu còn nhỏ: ghi là giả thuyết, không "
    "phải kết luận). Kiểu số 1 là kiểu bài 53: câu hỏi đời thật người xem đang có → đáp án là con số/điều cụ thể kiểm được. "
    "Các lần sau (mục đó đã có): viết sẵn 2 kịch bản cho các khung từ 10/01/2027, mỗi bài 1 kiểu mở đầu, ghi `kieu_mo_dau: <tên>` ở "
    "đầu kịch bản và cột ghi chú lịch để so được. Có sẵn 8 kịch bản thì chuyển sang soát lại chúng, không viết thêm. "
    "KHÔNG chạy pipeline.py add, KHÔNG dựng, KHÔNG gỡ hay thay bài đã hẹn giờ. "
    "Được sửa tiêu đề ≤ 2 video/ngày bằng upload.py meta nếu tiêu đề mới đúng với nội dung video.")


def make_off(c):
    """Ngày hết ngưng làm bài mới (date), None = đang làm bình thường. `sprint` do anh bật thì được ưu tiên hơn."""
    r = c.execute("SELECT v FROM kv WHERE k='make_off'").fetchone()
    until = dt.date.fromisoformat(r[0]) if r else None
    return until if until and NOW().date() < until and not sprint_get(c) else None


def sprint_body(left):
    return ("CHẾ ĐỘ LÀM LIÊN TỤC (anh giao 20/12/2026: làm suốt tới khi xong hết). Giao team CONTENT làm TRỌN các bài còn lại, đúng thứ "
            f"tự ưu tiên này: {', '.join(map(str, left))}. Mỗi phiên soạn 2–4 kịch bản, xong bài nào `tools/pipeline.py add` bài đó rồi "
            "soạn bài kế; dây chuyền tự thử, dựng, nghiệm thu, hẹn giờ YouTube. Bài đang trong dây chuyền (`pipeline.py status`) thì bỏ qua, "
            "hết bài để soạn thì kết thúc phiên, không ngồi đợi. Giờ đăng đã qua → "
            "khung trống gần nhất phía trước, không đăng dồn. Bài 45, 46: theo docs/affiliate-shopee.md.")


def sprint_next(c, worked):
    """Sau 1 phiên content_make: còn bài → hẹn phiên kế ngay (True); xong/kẹt → tắt chế độ (False)."""
    sp = sprint_get(c)
    if not sp:
        return False
    left = sprint_left(sp["ids"])
    if not left:
        sprint_set(c, None)
        note("🏁 Làm liên tục: xong hết các bài " + ", ".join(map(str, sp["ids"])))
        queue_msg(c, "msg", "Agent làm liên tục xong: các bài " + ", ".join(map(str, sp["ids"])) + " đã hẹn giờ/đăng hết.")
        return False
    if worked:
        import pipeline                # bài đã vào dây chuyền (vd. chờ lượt tải YouTube) = có tiến triển, không tính kẹt
        busy = {int(k.split("-", 1)[0]) for k in pipeline.busy()}
        todo = [i for i in left if i not in busy]
        sp["stuck"] = sp.get("stuck", 0) + 1 if todo and todo == sp.get("todo") else 0
        sp["todo"] = todo
    sp["left"] = left
    if sp.get("stuck", 0) >= SPRINT_STUCK:
        sprint_set(c, None)
        note(f"⚠ Làm liên tục: {SPRINT_STUCK} phiên liền không xong thêm bài nào, tự tắt. Còn: {left}")
        queue_msg(c, "alert", f"Agent kẹt: {SPRINT_STUCK} phiên liền không xong thêm bài nào, đã tắt chế độ làm liên tục. "
                  f"Còn bài {', '.join(map(str, left))}. Xem state/runs.log.", urgent=1)
        return False
    sprint_set(c, sp)
    schedule_stage(c, "content_make", 0 if worked else 60, sprint_body(left))
    note(f"⏭ Làm liên tục: còn bài {', '.join(map(str, left))}" + ("" if worked else " (thử lại sau 60 phút)"))
    return True


# Ngân sách token (anh, 10/12/2026): hạn mức TUẦN của gói đặt lại 04:00 thứ Năm (giờ VN); hạn mức PHIÊN tính theo
# khung 5 giờ, dùng chung với anh. Đo bằng cost ước tính của các phiên agent (đô API, chỉ để so tương đối).
# 13/12/2026 anh: tuần này agent được dùng phần còn lại của gói tới thứ Ba (anh đi du lịch tới thứ Sáu) → 105.
# 26/12/2026 anh duyệt nâng: 8 → 20 mỗi 5 giờ, 105 → 200 mỗi tuần (gói mới dùng 17% tuần mà agent phải đứng chờ).
WEEK_USD = float(os.environ.get("AGENT_WEEK_USD", "105"))      # phần của agent trong 1 tuần hạn mức
WINDOW_USD = float(os.environ.get("AGENT_5H_USD", "8"))       # tối đa trong 5 giờ gần nhất, chừa khung cho anh
RESET_WD, RESET_H = 3, 4                                       # thứ Năm 04:00


PLAN_RESET = ROOT / "state/plan_reset"                         # lúc anh bấm "Đặt lại miễn phí" (agent.py plan-reset)


def plan_week():
    """Mốc 04:00 thứ Năm gần nhất: tuần hạn mức theo lịch của gói."""
    n = NOW()
    d = n.replace(hour=RESET_H, minute=0, second=0, microsecond=0) - dt.timedelta(days=(n.weekday() - RESET_WD) % 7)
    return d if d <= n else d - dt.timedelta(days=7)


def week_start():
    """Tính tiền tuần từ lúc nào: đầu tuần, hoặc lúc anh đặt lại hạn mức nếu bấm trong tuần này."""
    d = plan_week()
    try:
        r = dt.datetime.fromisoformat(PLAN_RESET.read_text(encoding="utf-8").strip())
    except (OSError, ValueError):
        return d
    return r if d < r <= NOW() else d


def spent(c, since):
    return c.execute("SELECT COALESCE(SUM(cost),0) FROM runs WHERE started>=?", (since.isoformat(),)).fetchone()[0]


def budget_gate(c, typ):
    """Hết ngân sách → lý do bỏ qua. Mức ngày = phần tuần còn lại chia đều số ngày còn lại; làm bài (content_make)
    được ưu tiên, chỉ dừng khi vượt gấp đôi mức ngày."""
    ws, n = week_start(), NOW()
    today0 = max(ws, n.replace(hour=0, minute=0, second=0, microsecond=0))
    week, today, win = spent(c, ws), spent(c, today0), spent(c, n - dt.timedelta(hours=5))
    end = plan_week() + dt.timedelta(days=7)       # đặt lại giữa tuần không dời ngày hết tuần
    days_left = max(1.0, (end - today0).total_seconds() / 86400)
    day = max(0.0, WEEK_USD - (week - today)) / days_left
    why = None
    if week >= WEEK_USD:
        why = f"hết ngân sách tuần (${week:.0f}/${WEEK_USD:.0f}, đặt lại {end:%d/%m %H:%M})"
    elif typ == "content_make" and sprint_get(c):
        return None                    # làm liên tục: chỉ còn mức tuần chặn
    elif win >= WINDOW_USD:
        why = f"5 giờ qua đã tiêu ${win:.1f} (mức ${WINDOW_USD:.0f}), chừa khung giờ cho anh"
    elif typ != "content_make" and today >= day:
        why = f"hôm nay đã tiêu ${today:.1f} (mức ngày ${day:.0f}), để dành cho làm bài"
    elif typ == "content_make" and today >= 2 * day:
        why = f"hôm nay đã tiêu ${today:.1f}, gấp đôi mức ngày — làm tiếp ngày mai"
    if why and week >= WEEK_USD:      # mức ngày/5 giờ chỉ ghi sổ: 20/12 tin này chiếm hết 3 suất/ngày, tin lỗi không tới được anh
        queue_msg(c, "msg", "Agent đang tiết kiệm token: " + why.split(" (")[0] + ". Việc ít quan trọng tạm dừng; "
                  "bài đã hẹn giờ vẫn lên bình thường.", src_day=True)
    return why


def gate(c, typ):
    """Kiểm bằng Python (0 token) xem bước vòng có việc thật không. Trả lý do bỏ qua, hoặc None = chạy Claude."""
    h = hours_since_ok(c, typ)
    try:
        if typ == "content_make" and (until := make_off(c)):
            return f"ngưng làm bài mới tới {until:%d/%m/%Y} (anh duyệt 27/12), dồn sức sửa mở đầu"
        if typ in ("mkt_trend", "mkt_report", "mkt_comments"):
            need, why = scout({"mkt_trend": "trend", "mkt_report": "report", "mkt_comments": "comments"}[typ])
            min_h = STAGE_MIN_H[typ]
            if typ == "mkt_trend":      # tin mới gần như lúc nào cũng có → đi theo nhịp giờ, không theo cờ CLAUDE của script
                need = False
                if calendar_ahead()[2] < IDEAS_MIN and not make_off(c):
                    min_h = TREND_LOW_H
            if not (need or h >= min_h):
                return f"{why} (Claude làm lại sau {max(min_h - h, 0):.0f} giờ)"
        if (b := budget_gate(c, typ)):
            return b
        if typ == "content_make":
            import pipeline
            run, sp = [int(k.split("-", 1)[0]) for k in pipeline.busy()], sprint_get(c)
            if run and (not sp or set(sprint_left(sp["ids"])) <= set(run)):
                return "dây chuyền đang làm bài " + ", ".join(map(str, run))
            when, st, _ = calendar_ahead()
            if when and st != "ý tưởng" and when > NOW() + dt.timedelta(hours=MAKE_AHEAD_H):
                if sprint_get(c):
                    return None
                return f"đã hẹn giờ đủ tới {when:%d/%m %H:%M}, bài kế đã có kịch bản"
            return None
        if typ.startswith("mkt_"):
            return None   # scout ở trên đã quyết là cần Claude
        if h < STAGE_MIN_H.get(typ, 0):
            return f"vừa chạy {h:.0f} giờ trước (chạy lại sau {STAGE_MIN_H[typ]} giờ)"
    except Exception as e:  # kiểm lỗi → cứ để Claude làm
        log(f"gate {typ}: {e}")
    return None


def take_lock():
    """Giành khoá NGUYÊN TỬ (13/12/2026: Task Scheduler + dashboard tick cùng giây từng chạy 2 phiên song song)."""
    try:
        fd = os.open(LOCK, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        return False
    os.write(fd, json.dumps({"pid": os.getpid(), "started": NOW().isoformat()}).encode())
    os.close(fd)
    return True


def release_lock():
    """Chỉ xoá khoá của chính tiến trình này, không xoá khoá của tiến trình khác."""
    try:
        if json.loads(LOCK.read_text()).get("pid") == os.getpid():
            LOCK.unlink(missing_ok=True)
    except (OSError, ValueError, AttributeError):
        pass


def worker(c, force=False):
    if recover(c) or not take_lock():
        return "đang có worker chạy"
    try:
        return _work(c, force)
    finally:
        release_lock()


def limit_reset(text):
    """Claude báo hết lượt của gói ("hit your session limit · resets 7:50pm") → giờ chạy lại được; không phải thì None."""
    if not re.search(r"hit your .{0,30}limit|usage limit reached", text or "", re.I):
        return None
    n = NOW()
    m = re.search(r"resets\s+(?:([A-Z][a-z]{2})[a-z]*\s+(\d{1,2}),?\s+(?:at\s+)?)?(\d{1,2})(?::(\d\d))?\s*([ap])m", text, re.I)
    if not m:
        return n + dt.timedelta(hours=1)
    mon, day, h, mi, ap = m.groups()
    t = n.replace(hour=int(h) % 12 + (12 if ap.lower() == "p" else 0), minute=int(mi or 0), second=0, microsecond=0)
    if mon:
        months = "jan feb mar apr may jun jul aug sep oct nov dec".split()
        if mon.lower() not in months:
            return n + dt.timedelta(hours=1)
        t = t.replace(month=months.index(mon.lower()) + 1, day=int(day))
        if t < n - dt.timedelta(days=1):
            t = t.replace(year=t.year + 1)
    elif t <= n:
        t += dt.timedelta(days=1)
    return max(t, n) + dt.timedelta(minutes=2)


def _work(c, force=False):
    q = "SELECT * FROM events WHERE status='pending'" + ("" if force else " AND ready<=?")
    evs = c.execute(q + " ORDER BY id", () if force else (NOW().isoformat(),)).fetchall()
    if not evs:
        return "không có việc"
    forced = c.execute("DELETE FROM kv WHERE k='user_force' RETURNING v").fetchone()  # anh bấm nút → không chặn
    c.commit()
    if not forced and all(e["type"] in CYCLE_TYPES for e in evs):
        why = {e["type"]: gate(c, e["type"]) for e in evs}
        if all(why.values()):
            ids = [e["id"] for e in evs]
            c.execute(f"UPDATE events SET status='done', done=? WHERE id IN ({','.join('?' * len(ids))})",
                      [NOW().isoformat()] + ids)
            c.commit()
            for t, w in why.items():
                note(f"⏭ Bỏ qua {STAGE_LABEL.get(t, (t, t))[1]} — {w} (không mở Claude, 0 token)")
            # Bước bị bỏ qua vẫn mở/đóng vòng — không thì vòng cũ "chạy mãi" khi bước 1 hoặc 5 không có việc.
            if any(e["type"] == CYCLE_TYPES[-1] for e in evs):
                c.execute("UPDATE rounds SET ended=? WHERE id=(SELECT MAX(id) FROM rounds)", (NOW().isoformat(),))
            if any(e["type"] == CYCLE_TYPES[0] for e in evs):
                new_round(c, NOW().isoformat())
            advance_cycle(c, evs, worked=False)
            c.commit()
            return "bỏ qua: " + "; ".join(why.values())
    resume = (c.execute("SELECT v FROM kv WHERE k='resume_session'").fetchone() or [None])[0]
    sid = str(uuid.uuid4())
    LOCK.write_text(json.dumps({"pid": os.getpid(), "session": sid, "started": NOW().isoformat()}))
    ids = [e["id"] for e in evs]
    c.execute(f"UPDATE events SET status='running', tries=tries+1 WHERE id IN ({','.join('?' * len(ids))})", ids)
    c.execute("DELETE FROM kv WHERE k='resume_session'")
    c.commit()
    until = make_off(c)
    lines = "\n".join(f"- [{e['type']}] {HOOK_BODY if until and e['type'] == 'content_optimize' else e['body']}" for e in evs)
    pause = (f"\nĐANG NGƯNG LÀM BÀI MỚI tới {until:%d/%m/%Y} (anh duyệt 27/12/2026): không đưa kịch bản mới vào pipeline.py, kể cả khi lịch "
             "trống; bài dây chuyền trả về (pipe_fix) và việc FB/TikTok của bài đã xong (pipe_posted) vẫn làm. "
             "Anh nhắn thẳng bảo làm bài nào thì `pipeline.py add <kịch bản> --anh-giao`.\n" if until else "")
    prompt = PROMPT.format(root=ROOT, events=lines, py=PY.relative_to(ROOT), progress=progress_tail(),
                           resume=RESUME_NOTE if resume else "", pause=pause)
    exe = shutil.which("claude") or str(Path.home() / ".local/bin/claude.exe")
    # Lời nhắc đi qua stdin (không qua dòng lệnh) để khỏi vỡ dấu ngoặc/xuống dòng trên Windows.
    # Nối lại phiên bị ngắt (giữ nguyên ngữ cảnh) nếu có; phiên mới luôn có id riêng để lần sau nối được.
    light = all(e["type"] in LIGHT_KINDS and not e["tries"] for e in evs) and LIGHT_MODEL
    model = LIGHT_MODEL if light else MODEL
    cmd = [exe, "-p", "--permission-mode", "auto", "--model", model, "--chrome", "--output-format", "json"] + LEAN
    cmd += ["--resume", resume, "--fork-session", "--session-id", sid] if resume else ["--session-id", sid]
    os.environ["AGENT_SESSION"] = sid
    kinds = ", ".join(sorted({e["type"] for e in evs}))
    rnd = None
    if any(e["type"] in CYCLE_TYPES for e in evs):
        if any(e["type"] == CYCLE_TYPES[0] for e in evs) or not c.execute("SELECT 1 FROM rounds").fetchone():
            rnd = new_round(c, NOW().isoformat())
        else:
            rnd = c.execute("SELECT MAX(id) FROM rounds").fetchone()[0]
    head0 = git("rev-parse", "HEAD")
    run_id = c.execute("INSERT INTO runs(round,session,kinds,started) VALUES(?,?,?,?)",
                       (rnd, sid[:8], kinds, NOW().isoformat())).lastrowid
    c.commit()
    # ghi sổ SAU khi có dòng runs, không thì trang web đồng bộ chen vào tạo dòng chạy trùng
    note(f"▶ Bắt đầu ({kinds}, {model}){' — nối lại phiên ' + resume[:8] if resume else ''}", sid)
    meta = {}
    log(f"RUN {len(evs)} sự kiện: {kinds}")
    try:
        r = subprocess.run(cmd, cwd=ROOT, input=prompt, capture_output=True, text=True, encoding="utf-8",
                           timeout=WORKER_TIMEOUT, creationflags=NOWIN)
        ok = r.returncode == 0
        try:
            out = json.loads(r.stdout or "{}")
            meta = out
            summary = (out.get("result") or "")[-400:]
            if out.get("is_error"):
                ok = False
        except json.JSONDecodeError:
            summary = (r.stdout or r.stderr)[-400:]
    except subprocess.TimeoutExpired:
        ok, summary = False, "quá 60 phút"
        meta = {"total_cost_usd": round(WORKER_TIMEOUT / 60 * CUT_USD_MIN, 2)}
        sp = sprint_get(c)
        if sp and "content_make" in kinds:      # làm liên tục: hết giờ nhưng có xong bài → không phải lỗi, phiên kế làm tiếp ngay
            left = sprint_left(sp["ids"])
            won = [i for i in sp.get("left", sp["ids"]) if i not in left]
            if won:
                ok, summary = True, f"Hết 60 phút, đã xong bài {', '.join(map(str, won))}. Phiên kế làm tiếp ngay."
    if resume and not ok and "No conversation found" in summary:   # phiên cũ mất → lần sau chạy phiên mới
        log("phiên cũ không còn, lần sau chạy mới")
    wait = None if ok else limit_reset(summary)      # hết lượt của gói: không phải lỗi, chờ đúng giờ mở lại
    if wait:
        summary = f"Gói Claude hết lượt, {wait:%H:%M %d/%m} tự làm tiếp."
        queue_msg(c, "alert", summary + " Bài đã hẹn giờ vẫn lên bình thường.")
    auth = not ok and not wait and bool(AUTH_ERR.search(summary))   # Claude hết phiên đăng nhập → chờ anh, không tính là 1 lần thử
    if ok:
        c.execute("DELETE FROM kv WHERE k='claude_bad'")
    elif auth and c.execute("INSERT OR IGNORE INTO kv VALUES('claude_bad',?)", (NOW().isoformat(),)).rowcount:
        queue_msg(c, "alert", "Claude hết phiên đăng nhập, agent không làm việc được. Mở trang theo dõi, bấm \"Đăng nhập lại Claude\".",
                  urgent=1)
    note(("■ Xong: " if ok else "⏸ " if wait else "✖ Lỗi: ") + summary.replace("\n", " ")[:200], sid)
    log(("OK " if ok else "LỖI ") + summary.replace("\n", " ")[:400])
    if ok:
        c.execute(f"UPDATE events SET status='done', done=? WHERE id IN ({','.join('?' * len(ids))})",
                  [NOW().isoformat()] + ids)
    elif wait:
        c.execute(f"UPDATE events SET status='pending', tries=tries-1, ready=? WHERE id IN ({','.join('?' * len(ids))})",
                  [wait.isoformat()] + ids)
    elif auth:
        c.execute(f"UPDATE events SET status='pending', tries=tries-1, ready=? WHERE id IN ({','.join('?' * len(ids))})",
                  [(NOW() + dt.timedelta(minutes=30)).isoformat()] + ids)
    else:  # thử lại lần sau; hỏng 3 lần → bỏ và báo anh
        c.execute(f"UPDATE events SET status=CASE WHEN tries>=3 THEN 'failed' ELSE 'pending' END, "
                  f"ready=? WHERE id IN ({','.join('?' * len(ids))})",
                  [(NOW() + dt.timedelta(minutes=0 if sprint_get(c) and summary == "quá 60 phút" else 30)).isoformat()] + ids)
        if any(e["tries"] + 1 >= 3 for e in evs):
            queue_msg(c, "alert", f"Agent chạy lỗi 3 lần ({summary[:120]}). Xem state/runs.log.", urgent=1)
    commits = git("log", "--format=%h %s", f"{head0}..HEAD") if head0 else ""
    files = git("diff", "--name-only", head0, "HEAD") if head0 else ""
    c.execute("UPDATE runs SET ended=?, ok=?, summary=?, cost=?, turns=?, commits=?, files=? WHERE id=?",
              (NOW().isoformat(), -1 if wait else int(ok), (summary if wait else meta.get("result") or summary)[:8000], meta.get("total_cost_usd"),
               meta.get("num_turns"), commits, files, run_id))
    if ok and rnd and any(e["type"] == CYCLE_TYPES[-1] for e in evs):
        c.execute("UPDATE rounds SET ended=? WHERE id=?", (NOW().isoformat(), rnd))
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


def toast(title, text, sticky=False):
    """sticky: thông báo nằm trên màn hình tới khi anh bấm tắt (dùng cho alert/ask — 18/12 anh lỡ tin token hỏng)."""
    from xml.sax.saxutils import escape
    scen = ' scenario="reminder"' if sticky else ""
    xml = (f'<toast{scen}><visual><binding template="ToastGeneric">'
           f'<text>{escape(title)}</text><text>{escape(text)}</text></binding></visual>'
           + ('<actions><action activationType="system" arguments="dismiss" content=""/></actions>' if sticky else "")
           + "</toast>")
    ps_xml = xml.replace("'", "''")          # chuỗi nháy đơn PowerShell: chỉ cần nhân đôi dấu '
    ps = ("[Windows.UI.Notifications.ToastNotificationManager,Windows.UI.Notifications,ContentType=WindowsRuntime]>$null;"
          "[Windows.Data.Xml.Dom.XmlDocument,Windows.Data.Xml.Dom.XmlDocument,ContentType=WindowsRuntime]>$null;"
          "$x=New-Object Windows.Data.Xml.Dom.XmlDocument;"
          f"$x.LoadXml('{ps_xml}');"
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
    c.execute("UPDATE outbox SET status='expired' WHERE status='pending' AND kind='msg' AND created<?",
              ((NOW() - dt.timedelta(hours=24)).isoformat(),))     # tin thường quá 1 ngày: hết ý nghĩa, đừng chiếm suất
    for m in c.execute("SELECT * FROM outbox WHERE status='pending' ORDER BY urgent DESC, id").fetchall():
        if quiet and not m["urgent"]:
            break
        if m["kind"] == "msg" and sent_today >= MAX_MSG_PER_DAY:
            continue                      # để mai gửi
        title = {"ask": f"Agent hỏi anh (#{m['id']})", "alert": "Agent cần anh"}.get(m["kind"], "AI Dùng Ngay")
        toast(title, m["body"], sticky=m["kind"] in ("alert", "ask"))
        OUTBOX_MD.parent.mkdir(exist_ok=True)
        with OUTBOX_MD.open("a", encoding="utf-8") as f:
            extra = f"  → trả lời: `python tools\\agent.py answer {m['id']} \"...\"`" if m["kind"] == "ask" else ""
            f.write(f"- {NOW():%d/%m %H:%M} [{m['kind']}] {m['body']}{extra}\n")
        c.execute("UPDATE outbox SET status='sent', sent=? WHERE id=?", (NOW().isoformat(), m["id"]))
        sent_today += m["kind"] == "msg"
    c.commit()


# ---------- lệnh ----------
# ---------- 5. trang theo dõi trên máy ----------
STAGE_LABEL = {
    "mkt_trend": ("Marketing", "Xu hướng"), "mkt_report": ("Marketing", "Số liệu"),
    "mkt_comments": ("Marketing", "Bình luận"), "content_make": ("Content", "Sản xuất"),
    "content_optimize": ("Content", "Tối ưu"),
}
WEB_FILES = {"brief": "memory/brief.md", "board": "memory/board.md", "tasks": "memory/tasks.md",
             "calendar": "content/calendar.md", "research": "docs/research.md"}


def run_actions(c, d, latest, lock):
    """Trả (lời giải thích, [nút]) cho 1 lần chạy lỗi/bị ngắt."""
    if d["running"] or d["ok"] == 1:
        return "", []
    kinds = [k for k in (d["kinds"] or "").split(", ") if k]
    if not kinds or any(latest.get(k) != d["id"] for k in kinds):
        return "Đã có lần chạy sau thay thế.", []
    marks = ",".join("?" * len(kinds))
    ev = c.execute(f"SELECT * FROM events WHERE type IN ({marks}) AND status IN ('pending','running') "
                   "ORDER BY id DESC", kinds).fetchone()
    busy = bool(lock)
    if ev and ev["status"] == "pending":
        hint = f"Agent sẽ tự chạy lại lúc {ev['ready'][11:16]} (đã thử {ev['tries']}/3)."
        return hint, ["retry", "skip"] if any(k in CYCLE_TYPES for k in kinds) else ["retry"]
    if ev:   # 'running' mà không có worker → tick sau recover() sẽ nối lại
        return "Agent sẽ tự nối lại ở lần tick tới (≤ 15 phút).", [] if busy else ["retry"]
    nxt = c.execute("SELECT 1 FROM runs WHERE id>? AND round IS ? ", (d["id"], d["round"])).fetchone()
    if nxt or (d["ok"] == 0 and any(k in CYCLE_TYPES for k in kinds)):
        return "Đã bỏ qua sau 3 lần lỗi, vòng đi tiếp. Có thể chạy lại việc này.", ["retry"]
    return "Không còn trong hàng đợi.", ["retry"]


def kick_tick():
    """Chạy 1 tick ngay (ngầm) thay vì chờ Task Scheduler ≤ 15 phút."""
    pyw = PY.with_name("pythonw.exe")
    subprocess.Popen([str(pyw if pyw.exists() else PY), "-X", "utf8", str(ROOT / "tools/agent.py"), "tick"],
                     cwd=ROOT, creationflags=NOWIN | getattr(subprocess, "DETACHED_PROCESS", 0),
                     stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def paused(c):
    """Thời điểm anh bấm "Dừng agent" (None = đang bật)."""
    return (c.execute("SELECT v FROM kv WHERE k='paused'").fetchone() or [None])[0]


# ---------- đăng nhập lại Claude từ trang theo dõi (anh giao 31/12/2026) ----------
# Chỉ chạy khi ANH bấm nút: `claude auth login` mở trang đăng nhập, anh tự đăng nhập. Agent không bao giờ gọi các hàm này.
AUTH_ERR = re.compile(r"failed to authenticate|oauth (session|token)[^.]{0,30}expired|not logged in|please run /login", re.I)
LOGIN = {"proc": None, "url": None, "msg": ""}


def claude_exe():
    return shutil.which("claude") or str(Path.home() / ".local/bin/claude.exe")


def claude_logged_in():
    try:
        r = subprocess.run([claude_exe(), "auth", "status"], capture_output=True, text=True, encoding="utf-8",
                           timeout=30, creationflags=NOWIN, stdin=subprocess.DEVNULL)
        return bool(json.loads(r.stdout or "{}").get("loggedIn"))
    except Exception:  # noqa: BLE001
        return False


def _login_watch(p, ready):
    """Đọc link từ lệnh đăng nhập, chờ nó xong rồi kiểm lại trạng thái thật."""
    import threading
    killer = threading.Timer(600, p.kill)      # 10 phút không đăng nhập xong → huỷ
    killer.start()
    for line in p.stdout:
        m = re.search(r"https://\S+", line)
        if m and not LOGIN["url"] and LOGIN["proc"] is p:
            LOGIN["url"] = m.group(0)
            ready.set()
    p.wait()
    killer.cancel()
    ready.set()
    if LOGIN["proc"] is not p:                 # đã bấm lại, lượt này bỏ
        return
    ok = p.returncode == 0 and claude_logged_in()
    LOGIN.update(proc=None, url=None,
                 msg="Đăng nhập Claude xong. Bấm \"Chạy lại\" ở việc bị lỗi." if ok
                 else "Chưa đăng nhập được, bấm nút làm lại.")
    if ok:
        c = db()
        c.execute("DELETE FROM kv WHERE k='claude_bad'")
        c.commit()
    note("👆 Anh đăng nhập lại Claude: " + ("xong" if ok else "chưa được"))


def claude_login():
    import threading
    old = LOGIN["proc"]
    LOGIN.update(proc=None, url=None, msg="")
    if old and old.poll() is None:
        old.kill()
    p = subprocess.Popen([claude_exe(), "auth", "login"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                         stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace", creationflags=NOWIN)
    LOGIN["proc"] = p
    ready = threading.Event()
    threading.Thread(target=_login_watch, args=(p, ready), daemon=True).start()
    ready.wait(15)
    return "Đã mở trang đăng nhập Claude." if LOGIN["url"] else "Chưa lấy được link đăng nhập, bấm lại lần nữa."


def claude_code(code):
    """Mã anh dán từ trang đăng nhập (khi đăng nhập bằng điện thoại). Không ghi mã vào đâu cả."""
    p, code = LOGIN["proc"], code.strip()
    if not p or p.poll() is not None:
        return "Lượt đăng nhập này đã hết, bấm nút làm lại."
    if not re.fullmatch(r"[\w#.~-]{10,1000}", code):
        return "Mã không đúng dạng, chép lại nguyên mã."
    p.stdin.write(code + "\n")
    p.stdin.flush()
    return "Đã gửi mã, chờ vài giây."


def do_action(act, run_id=None, code=""):
    """Nút trên trang theo dõi. Chỉ đụng tới hàng đợi của agent, không làm gì ngoài máy (trừ nút đăng nhập lại Claude)."""
    if act == "claude_login":
        return claude_login()
    if act == "claude_code":
        return claude_code(code)
    c = db()
    lock = LOCK.exists() and pid_alive((json.loads(LOCK.read_text() or "{}") or {}).get("pid", 0))
    if act == "pause":
        c.execute("INSERT OR REPLACE INTO kv VALUES('paused',?)", (NOW().isoformat(),))
        c.commit()
        note("👆 Anh bấm DỪNG agent — không tự chạy việc mới cho tới khi bật lại")
        return ("Đã dừng. Việc đang chạy dở sẽ làm cho xong, sau đó agent đứng yên."
                if lock else "Đã dừng. Agent sẽ không tự chạy việc nào nữa.")
    if act == "resume":
        c.execute("DELETE FROM kv WHERE k='paused'")
        c.commit()
        note("👆 Anh bấm BẬT LẠI agent")
        if not lock:
            kick_tick()
        return "Đã bật lại — agent chạy tiếp ngay."
    if paused(c):
        return "Agent đang dừng — bấm \"Bật lại agent\" trước."
    if act == "next":                 # đang nghỉ giữa vòng → chạy việc kế tiếp ngay
        marks = ",".join("?" * len(CYCLE_TYPES))
        t = c.execute(f"SELECT id,type FROM timers WHERE status='active' AND type IN ({marks}) ORDER BY due",
                      CYCLE_TYPES).fetchone()
        if not t:
            return "Không có việc nào đang chờ."
        c.execute("UPDATE timers SET due=? WHERE id=?", (NOW().isoformat(), t["id"]))
        c.commit()
        c.execute("INSERT OR REPLACE INTO kv VALUES('user_force','1')")
        note(f"👆 Anh bấm chạy ngay: {t['type']}")
        msg = f"Đã đưa {STAGE_LABEL.get(t['type'], ('', t['type']))[1]} lên chạy ngay."
    else:
        r = c.execute("SELECT * FROM runs WHERE id=?", (run_id,)).fetchone()
        if not r:
            return "Không thấy lần chạy này."
        kinds = [k for k in (r["kinds"] or "").split(", ") if k]
        marks = ",".join("?" * len(kinds))
        evs = c.execute(f"SELECT * FROM events WHERE type IN ({marks}) AND status IN ('pending','running')",
                        kinds).fetchall()
        if act == "retry":
            if lock:
                return "Agent đang chạy việc khác — chờ xong rồi bấm lại."
            c.execute("INSERT OR REPLACE INTO kv VALUES('user_force','1')")
            if evs:
                c.execute(f"UPDATE events SET status='pending', ready=? WHERE id IN ({','.join('?' * len(evs))})",
                          [NOW().isoformat()] + [e["id"] for e in evs])
            else:
                for k in kinds:
                    body = dict(CYCLE).get(k) or (c.execute("SELECT body FROM events WHERE type=? ORDER BY id DESC",
                                                            (k,)).fetchone() or [k])[0]
                    add_event(c, k, body, delay=0)
            c.commit()
            note(f"👆 Anh bấm chạy lại: {', '.join(kinds)}")
            msg = "Đã xếp chạy lại ngay."
        elif act == "skip":
            if not evs:
                return "Việc này không còn trong hàng đợi."
            c.execute(f"UPDATE events SET status='failed', done=? WHERE id IN ({','.join('?' * len(evs))})",
                      [NOW().isoformat()] + [e["id"] for e in evs])
            c.commit()
            note(f"👆 Anh bấm bỏ qua: {', '.join(kinds)} — vòng đi tiếp")
            advance_cycle(c, evs)
            msg = "Đã bỏ qua, vòng đi tiếp sang việc kế."
        else:
            return "Nút không hợp lệ."
    if not lock:
        kick_tick()
    return msg


def web_state(nr=5, nl=10):
    """nr: số vòng gần nhất, nl: số lần chạy ngoài vòng gần nhất (trang bấm "Xem thêm" để tăng)."""
    c = db()
    lock = json.loads(LOCK.read_text()) if LOCK.exists() else None
    if lock and not pid_alive(lock.get("pid", 0)):
        lock = None
    sync_progress(c)
    latest = {}                       # lần chạy mới nhất của từng loại việc → chỉ lần đó mới có nút
    for r in c.execute("SELECT id,kinds FROM runs ORDER BY id"):
        for k in (r["kinds"] or "").split(", "):
            latest[k] = r["id"]
    rounds = [dict(r) for r in c.execute("SELECT * FROM rounds ORDER BY id DESC LIMIT ?", (nr,))][::-1]
    rids = [r["id"] for r in rounds] or [0]
    runs = [dict(r) for r in c.execute(f"SELECT * FROM runs WHERE round IN ({','.join('?' * len(rids))}) "
                                       "ORDER BY id", rids)]
    runs += [dict(r) for r in c.execute("SELECT * FROM runs WHERE round IS NULL ORDER BY id DESC LIMIT ?",
                                        (nl,))][::-1]
    # Vòng nghỉ = vòng đã xong mà không mở Claude lần nào (mọi bước bị bỏ qua vì chưa có việc) → không đánh số.
    # Số vòng chỉ đếm vòng có làm việc thật. Bước bị bỏ qua lấy từ ghi chú "⏭ Bỏ qua <tên> — <lý do>".
    by_name = {v[1]: k for k, v in STAGE_LABEL.items()}
    for rd in rounds:
        rd["n"] = c.execute("SELECT COUNT(*) FROM rounds r WHERE r.id<=? AND EXISTS "
                            "(SELECT 1 FROM runs WHERE round=r.id)", (rd["id"],)).fetchone()[0]
        rd["rest"] = bool(rd["ended"]) and not any(d["round"] == rd["id"] for d in runs)
        rd["skips"] = {}
        for n in c.execute("SELECT text FROM notes WHERE session='' AND text LIKE '⏭ Bỏ qua %' AND ts>=? AND ts<=?",
                           (rd["started"][:16], (rd["ended"] or NOW().isoformat())[:16] + ":59")):
            name, _, why = n["text"][len("⏭ Bỏ qua "):].partition(" — ")
            if name in by_name:
                rd["skips"][by_name[name]] = why.replace(" (không mở Claude, 0 token)", "")
    sids = [d["session"] for d in runs] or [""]
    notes = [dict(r) for r in c.execute(f"SELECT ts,session,text FROM notes WHERE session IN "
                                        f"({','.join('?' * len(sids))}) ORDER BY ts,id", sids)]
    for d in runs:
        d["running"] = bool(lock and lock.get("session", "")[:8] == d["session"] and d["ended"] is None)
        if d["ended"] is None and not d["running"]:
            d["ok"] = -1              # không còn chạy mà không có kết quả → bị ngắt
        d["notes"] = [n for n in notes if n["session"] == d["session"]
                      and not n["text"].startswith(("▶ Bắt đầu", "■ Xong", "✖ Lỗi", "⚠ Lần chạy"))]
        d["hint"], d["actions"] = run_actions(c, d, latest, lock)
    return {
        "now": NOW().isoformat(), "gap": CYCLE_GAP, "paused": paused(c),
        "auth_bad": (c.execute("SELECT v FROM kv WHERE k='auth_bad'").fetchone() or [None])[0],
        "claude_bad": (c.execute("SELECT v FROM kv WHERE k='claude_bad'").fetchone() or [None])[0],
        "login": {"on": LOGIN["proc"] is not None, "url": LOGIN["url"], "msg": LOGIN["msg"]},
        "stages": [{"type": t, "team": STAGE_LABEL[t][0], "name": STAGE_LABEL[t][1]} for t in CYCLE_TYPES],
        "rounds": rounds, "runs": runs, "running": lock,
        "total_rounds": c.execute("SELECT COUNT(*) FROM rounds").fetchone()[0],
        "work_rounds": c.execute("SELECT COUNT(*) FROM rounds r WHERE EXISTS (SELECT 1 FROM runs WHERE round=r.id)"
                                 ).fetchone()[0],
        "total_loose": c.execute("SELECT COUNT(*) FROM runs WHERE round IS NULL").fetchone()[0],
        "timers": [dict(r) for r in c.execute("SELECT type,kind,due,body FROM timers WHERE status='active' ORDER BY due")],
        "events": [dict(r) for r in c.execute("SELECT id,type,status,ready,tries FROM events "
                                              "WHERE status IN ('pending','running','failed') ORDER BY id")],
        "last_tick": (c.execute("SELECT v FROM kv WHERE k='last_tick'").fetchone() or [""])[0],
        "files": list(WEB_FILES),
    }


def serve(port):
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
    from urllib.parse import parse_qs, urlparse
    import hmac
    import secrets
    import socket
    page = ROOT / "tools/dashboard.html"
    # Xem từ điện thoại trong mạng nhà (anh duyệt 10/12/2026): máy khác phải có mã bí mật
    # (mở 1 lần http://<IP>:<cổng>/?k=<mã> → lưu cookie). Mã nằm ở state/web_key (không commit).
    kf = STATE / "web_key"
    if not kf.exists():
        kf.write_text(secrets.token_urlsafe(16), encoding="utf-8")
    secret = kf.read_text(encoding="utf-8").strip()
    try:
        ips = {i[4][0] for i in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET)}
    except OSError:
        ips = set()
    hosts = {f"{h}:{port}" for h in ips | {"127.0.0.1", "localhost"}}

    class H(BaseHTTPRequestHandler):
        def allowed(self):
            """Máy này: luôn được. Máy khác: phải có cookie mã bí mật."""
            if self.client_address[0] == "127.0.0.1":
                return True
            for part in (self.headers.get("Cookie") or "").split(";"):
                k, _, v = part.strip().partition("=")
                if k == "ak" and hmac.compare_digest(v, secret):
                    return True
            return False

        def send(self, body, ctype):
            b = body.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", ctype + "; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(b)))
            self.end_headers()
            self.wfile.write(b)

        def do_GET(self):
            u = urlparse(self.path)
            k = parse_qs(u.query).get("k", [""])[0]
            if u.path == "/" and k and hmac.compare_digest(k, secret):   # mở link có mã → lưu cookie 1 năm
                self.send_response(303)
                self.send_header("Set-Cookie", f"ak={secret}; Path=/; Max-Age=31536000; HttpOnly; SameSite=Strict")
                self.send_header("Location", "/")
                self.end_headers()
                return
            if not self.allowed():
                return self.send_error(403, "Can ma: mo link co ?k=... (xem state/web_key)")
            try:
                if u.path == "/":
                    self.send(page.read_text(encoding="utf-8"), "text/html")
                elif u.path == "/api/state":
                    q = parse_qs(u.query)
                    num = lambda k, d: max(1, min(int(v) if (v := (q.get(k) or [""])[0]).isdigit() else d, 500))  # noqa: E731
                    self.send(json.dumps(web_state(num("r", 5), num("l", 10)), ensure_ascii=False),
                              "application/json")
                elif u.path == "/api/file":
                    key = parse_qs(u.query).get("f", [""])[0]
                    if key not in WEB_FILES:   # chỉ cho xem đúng các tệp trong danh sách
                        return self.send_error(404)
                    f = ROOT / WEB_FILES[key]
                    self.send(f.read_text(encoding="utf-8") if f.exists() else "(chưa có)", "text/plain")
                else:
                    self.send_error(404)
            except Exception as e:  # noqa: BLE001
                self.send_error(500, repr(e)[:200])

        def do_POST(self):
            u = urlparse(self.path)
            host = self.headers.get("Host", "")
            origin = self.headers.get("Origin")
            if (u.path != "/api/action" or self.headers.get("X-Agent") != "1" or host not in hosts
                    or origin not in (None, f"http://{host}") or not self.allowed()):
                return self.send_error(403)
            try:
                n = min(int(self.headers.get("Content-Length") or 0), 4096)
                body = json.loads(self.rfile.read(n) or "{}")
                msg = do_action(str(body.get("act", "")), int(body["run"]) if body.get("run") else None,
                                str(body.get("code") or ""))
                self.send(json.dumps({"msg": msg}, ensure_ascii=False), "application/json")
            except Exception as e:  # noqa: BLE001
                self.send(json.dumps({"msg": f"Lỗi: {e}"}, ensure_ascii=False), "application/json")

        def log_message(self, *a):
            pass

    srv = ThreadingHTTPServer(("0.0.0.0", port), H)   # mạng nhà; tường lửa chỉ mở cho mạng nội bộ
    print(f"Trang theo dõi: http://127.0.0.1:{port}")
    for ip in sorted(ips):
        print(f"Điện thoại (cùng Wi-Fi): http://{ip}:{port}/?k={secret}")
    srv.serve_forever()


def main():
    if sys.stdout:  # pythonw (Task Scheduler) không có stdout
        sys.stdout.reconfigure(encoding="utf-8")
    cmd, *a = sys.argv[1:] or ["-h"]
    c = db()
    if cmd == "tick":
        if paused(c):                  # anh bấm "Dừng agent" trên trang theo dõi → không làm gì cho tới khi bật lại
            c.execute("INSERT OR REPLACE INTO kv VALUES('last_tick',?)", (f"{NOW()} · đang dừng (anh bấm)",))
            c.commit()
            return
        ensure_cycle(c)
        poll_sources(c)
        start = NOW()
        for _ in range(60 if sprint_get(c) else len(CYCLE) + 3):   # chạy liền các việc đã chín (cả vòng), tối đa 5 tiếng
            fire_timers(c)
            try:                           # dây chuyền dựng video: nối lại bài dở (tắt máy, tới giờ thử lại)
                import pipeline
                pipeline.tick()
            except Exception as e:  # noqa: BLE001
                log(f"pipeline tick: {e}")
            res = worker(c)
            dispatch(c)
            if (res in ("không có việc", "đang có worker chạy") or NOW() - start > dt.timedelta(hours=5)
                    or paused(c)):         # anh bấm dừng giữa vòng → xong việc này thì thôi
                break
        c.execute("INSERT OR REPLACE INTO kv VALUES('last_tick',?)", (f"{NOW()} · {res[:200]}",))
        c.commit()
    elif cmd == "run-now":
        fire_timers(c)
        print(worker(c, force=True))
        dispatch(c)
    elif cmd == "plan-reset":
        if a and a[0] == "off":
            PLAN_RESET.unlink(missing_ok=True)
        else:
            when = dt.datetime.fromisoformat(a[0]) if a else NOW()
            if when > NOW():
                sys.exit("Giờ đặt lại không được ở tương lai.")
            PLAN_RESET.write_text(when.isoformat(), encoding="utf-8")
        print(f"Đếm tiền tuần từ {week_start():%d/%m %H:%M}: ${spent(c, week_start()):.1f}/${WEEK_USD:.0f}")
    elif cmd == "note":
        note(" ".join(a), os.environ.get("AGENT_SESSION", ""))
        print("Đã ghi tiến độ.")
    elif cmd == "sprint":            # làm liên tục tới khi xong các bài này; `sprint off` = tắt, `sprint` = xem
        if a[:1] == ["off"]:
            sprint_set(c, None)
            print("Đã tắt chế độ làm liên tục.")
        elif a:
            ids = [int(x) for x in a]
            left = sprint_left(ids)
            if not left:
                sys.exit("Các bài này đã hẹn giờ/đăng hết.")
            sprint_set(c, {"ids": ids, "left": left, "stuck": 0, "started": NOW().isoformat()})
            c.execute("UPDATE timers SET status='done' WHERE status='active' AND kind='cycle'")
            c.commit()
            if not cycle_alive(c):   # đang có phiên chạy → nó xong sẽ tự nối
                schedule_stage(c, "content_make", 0, sprint_body(left))
            note("▶ Bật làm liên tục: bài " + ", ".join(map(str, left)))
            print("Bật làm liên tục, còn:", left)
        else:
            print(sprint_get(c) or "đang tắt")
    elif cmd == "make-off":          # ngưng làm bài mới tới ngày này; `make-off off` = làm lại ngay, trống = xem
        if a[:1] == ["off"]:
            c.execute("DELETE FROM kv WHERE k='make_off'")
            c.commit()
            note("▶ Làm bài mới trở lại")
        elif a:
            until = dt.date.fromisoformat(a[0])
            if until <= NOW().date():
                sys.exit("Ngày làm lại phải ở tương lai.")
            c.execute("INSERT OR REPLACE INTO kv VALUES('make_off',?)", (until.isoformat(),))
            c.commit()
            note(f"⏸ Ngưng làm bài mới tới {until:%d/%m/%Y}, dồn sức sửa mở đầu; bài đã hẹn giờ vẫn lên")
        until = make_off(c)
        print(f"Ngưng làm bài mới tới {until:%d/%m/%Y}" if until else "Đang làm bài mới bình thường")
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
        if (until := make_off(c)):
            print(f"Ngưng làm bài mới tới {until:%d/%m/%Y} (sửa mở đầu)")
        print("\nHộp thư đến (chưa xong):")
        for e in c.execute("SELECT id,type,status,ready,substr(body,1,90) b FROM events "
                           "WHERE status IN ('pending','running','failed') ORDER BY id"):
            print(f"  #{e['id']} {e['type']} {e['status']} (chín lúc {e['ready'][5:16]}) {e['b']}")
        print("\nHẹn giờ:")
        for t in c.execute("SELECT * FROM timers WHERE status='active' ORDER BY due"):
            print(f"  {t['due'][5:16]} {t['kind']:8} {t['type']} {t['body'] or ''}"[:120])
        print("\nTiến độ gần nhất:\n" + progress_tail(8))
        print("\nTin chưa gửi:", c.execute("SELECT COUNT(*) FROM outbox WHERE status='pending'").fetchone()[0])
    elif cmd == "web":
        serve(int(a[0]) if a else 8765)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
