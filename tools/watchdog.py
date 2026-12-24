"""Canh mọi agent trên máy (anh giao 20/12/2026): thấy lỗi → tự sửa cái sửa được → báo anh. Lúc êm: 0 token.

  watchdog.py check          1 lượt kiểm (Task Scheduler `AI-Dung-Ngay-Canh` gọi mỗi 5 phút)
  watchdog.py wait [giờ=12]  đứng chờ tới khi có tin mới rồi in ra và thoát (phiên Claude của anh chạy nền lệnh này)
  watchdog.py status         lỗi đang mở + 10 tin gần nhất
  watchdog.py test           tạo 1 lỗi giả để thử đường báo tin

Mỗi lỗi có mã. Mở lỗi → báo 1 lần; hết lỗi → báo 1 lần. Không báo lặp.
ai = auto (máy tự sửa) · claude (cần đọc mã) · anh (đăng nhập, tiền, quyết định) · agent (agent tự thử lại).
"""
import datetime as dt
import json
import os
import shutil
import sqlite3
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import agent  # noqa: E402
import pipeline  # noqa: E402
import render  # noqa: E402

BOX = ROOT / "state/watchdog.json"          # {"open": {mã: {...}}, "seen_run": id, "seen_out": id, "beat": giờ}
REPORT = ROOT / "state/watchdog.jsonl"      # mỗi dòng 1 tin báo
LISTEN = ROOT / "state/watchdog.listen"     # phiên Claude đang chờ tin (mtime mới = đang nghe)
CURSOR = ROOT / "state/watchdog.cursor"     # tin cuối phiên Claude đã nhận
TICK, WEB = "AI-Dung-Ngay-Agent", "AI-Dung-Ngay-Web"
MAX_FIX = 3                                 # tự sửa 1 lỗi quá số lần này mà vẫn còn → chuyển cho Claude
FIX_PER_DAY = 3                             # số phiên Claude tự sửa mã mỗi ngày (khi anh không mở phiên nào nghe)
NOW = agent.NOW


def load(p, default):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def save(p, obj):
    tmp = p.with_suffix(p.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, p)


def sh(*cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                          creationflags=agent.NOWIN, timeout=60)


def http_ok(url):
    for i in range(3):
        try:
            with urllib.request.urlopen(url, timeout=8) as r:
                return r.status == 200
        except OSError:
            time.sleep(2)
    return False


def task_state(name):
    """Ready / Running / Disabled / '' (mất tác vụ). Qua PowerShell để không phụ thuộc ngôn ngữ Windows."""
    return sh("powershell", "-NoProfile", "-Command",
              f"(Get-ScheduledTask -TaskName '{name}' -ErrorAction SilentlyContinue).State").stdout.strip()


def task_run(name, restart=False):
    if restart:
        sh("schtasks", "/end", "/tn", name)
        time.sleep(2)
    return sh("schtasks", "/run", "/tn", name).returncode == 0


def uptime_min():
    import ctypes
    f = ctypes.windll.kernel32.GetTickCount64
    f.restype = ctypes.c_ulonglong
    return f() / 60000


# ---------- các phép kiểm: yield (mã, lời báo, ai, hàm sửa hoặc None) ----------
def check_agent(c):
    st = task_state(TICK)
    if st in ("", "Disabled"):
        yield "agent-task", f"Tác vụ {TICK} {'đang bị tắt' if st else 'bị mất'}, agent sẽ không tự chạy.", "anh", None
        return
    if agent.paused(c):
        return                                             # anh bấm Dừng → không phải lỗi
    lock = load(agent.LOCK, {})
    alive = isinstance(lock, dict) and lock.get("pid") and agent.pid_alive(lock["pid"])
    if alive:
        mins = (NOW() - dt.datetime.fromisoformat(lock["started"])).total_seconds() / 60
        if mins > agent.WORKER_TIMEOUT / 60 + 10:
            yield "agent-treo", f"Phiên agent chạy {mins:.0f} phút chưa xong (trần 60 phút).", "claude", None
        return
    v = (c.execute("SELECT v FROM kv WHERE k='last_tick'").fetchone() or [""])[0][:19]
    age = (NOW() - dt.datetime.fromisoformat(v)).total_seconds() / 60 if v else 9999
    if age > 40 and uptime_min() > 20 and st != "Running":
        yield "agent-im", f"Agent im {age:.0f} phút (đáng lẽ 15 phút 1 lần).", "auto", lambda: task_run(TICK)


def check_web(_c):
    if not http_ok("http://127.0.0.1:8765/"):
        yield "web", "Trang theo dõi 127.0.0.1:8765 không mở được.", "auto", lambda: task_run(WEB, restart=True)


def check_render(_c):
    s = render.load()
    if not s.get("name") or render.running() or s.get("state") == "done":
        return
    if s["name"] in pipeline.busy():
        return                                             # dây chuyền tự dựng lại, tự đếm số lần
    files = list((ROOT / "content/scripts").glob(s["name"] + ".md"))
    if not files or render.finished(files[0], ROOT / "output" / f"{s['name']}.mp4"):
        return
    why = "dựng lỗi" if s["state"] == "failed" else "bị ngắt giữa chừng"
    yield f"render:{s['name']}", f"Video {s['name']} {why}.", "auto", lambda: render.start(str(files[0])) == 0


def check_pipeline(c):
    """Có bài tới lượt mà bộ chạy nền chết quá 40 phút (đáng lẽ tick 15 phút nối lại)."""
    k = None if agent.paused(c) or pipeline.alive() else pipeline.due()
    if not k:
        return
    j = pipeline.load()[k]
    late = (NOW() - dt.datetime.fromisoformat(j.get("next") or j["at"])).total_seconds() / 60
    if late > 40 and uptime_min() > 20:
        yield f"day-chuyen:{k}", f"Dây chuyền dựng bài {k} đứng im {late:.0f} phút.", "auto", lambda: pipeline.spawn() or True


def ollama_load_error(log=None, minutes=20):
    """Lần nạp model gần nhất trong `minutes` phút bị hỏng (20/12: CUDA không hợp driver) → lý do; nạp lại được rồi thì None."""
    log = log or Path(os.environ["LOCALAPPDATA"]) / "Ollama/server.log"
    try:
        with open(log, "rb") as f:
            f.seek(max(0, os.path.getsize(log) - 300_000))
            lines = f.read().decode("utf-8", "replace").splitlines()
    except OSError:
        return None
    for ln in reversed(lines):
        if '| 200 |' in ln and "POST" in ln:
            return None
        if 'msg="Load failed"' in ln:
            t = dt.datetime.fromisoformat(ln[5:24])
            return ln.split("error=", 1)[-1].strip('"')[:150] if NOW() - t < dt.timedelta(minutes=minutes) else None
    return None


def check_ollama(_c):
    lnk = Path(os.environ["APPDATA"]) / "Microsoft/Windows/Start Menu/Programs/Startup/Ollama.lnk"
    if lnk.exists() and uptime_min() > 10 and not http_ok("http://127.0.0.1:11434/api/version"):
        def fix():
            os.startfile(lnk)
            return True
        yield "ollama", "Ollama (Qwen trên máy) không trả lời.", "auto", fix
    bad = ollama_load_error()
    if bad:
        yield "ollama-model", f"Ollama trả lời nhưng nạp model bị sập: {bad}", "claude", None


def check_queue(c):
    if c.execute("SELECT 1 FROM kv WHERE k='auth_bad'").fetchone():
        yield "youtube-login", ("Token YouTube hỏng. Anh chạy: .venv\\Scripts\\python tools\\upload.py login. "
                                "Trong lúc chờ, agent đăng qua Chrome."), "anh", None
    last = c.execute("SELECT id,kinds,summary FROM runs WHERE ok=0 AND ended>? AND NOT EXISTS("
                     "SELECT 1 FROM runs r WHERE r.id>runs.id AND r.ok=1 AND r.kinds NOT IN ('self_fix','nghiem_thu')) ORDER BY id DESC LIMIT 1",
                     ((NOW() - dt.timedelta(days=1)).isoformat(),)).fetchone()
    if last:
        n = c.execute("SELECT COUNT(DISTINCT COALESCE(session,id)) FROM runs WHERE ok=0 AND id>COALESCE((SELECT MAX(id) FROM runs WHERE ok=1 AND kinds NOT IN ('self_fix','nghiem_thu')),0)"
                      ).fetchone()[0]
        what = " ".join((last["summary"] or "không rõ").split())[:200]
        yield ("agent-loi" if n < 3 else "agent-loi-3"), f"Agent lỗi {n} lần liền ({last['kinds']}): {what}", \
              ("agent" if n < 3 else "claude"), None


CHECKS = [check_agent, check_web, check_render, check_pipeline, check_ollama, check_queue]


# ---------- báo tin ----------
def next_n():
    return max((r["n"] for r in rows()), default=0) + 1


def report(box, level, text, key=""):
    """level: fixed (đã tự sửa) · open (chưa sửa được) · ok (hết lỗi) · info"""
    with REPORT.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"n": next_n(), "ts": NOW().isoformat(), "level": level, "key": key, "text": text},
                           ensure_ascii=False) + "\n")
    quiet = NOW().hour >= agent.QUIET[0] or NOW().hour < agent.QUIET[1]
    if not quiet or level == "open":
        agent.toast({"fixed": "Agent lỗi, đã tự sửa", "open": "Agent đang lỗi", "ok": "Agent hết lỗi"}.get(level, "Canh agent"),
                    text, sticky=level == "open")


def listening():
    return LISTEN.exists() and time.time() - LISTEN.stat().st_mtime < 120


def check():
    c = agent.db()
    box = load(BOX, {"open": {}})
    box.setdefault("open", {})
    found, slow, glitch = {}, box.setdefault('slow', {}), False
    for fn in CHECKS:
        try:
            found.update({k: (t, who, fix) for k, t, who, fix in fn(c)})
            slow.pop(fn.__name__, None)
        except subprocess.TimeoutExpired as e:   # 24/12/2026: máy bận dựng video → lệnh hỏi chậm, không phải agent lỗi
            glitch = True
            slow[fn.__name__] = slow.get(fn.__name__, 0) + 1
            if slow[fn.__name__] >= 3:           # 3 lần liền mới đáng báo
                found[f"canh:{fn.__name__}"] = (f"Phép kiểm {fn.__name__} quá giờ 3 lần liền: {e!r}"[:300], "claude", None)
        except Exception as e:  # noqa: BLE001  1 phép kiểm hỏng không được làm chết cả phần canh
            found[f"canh:{fn.__name__}"] = (f"Phép kiểm {fn.__name__} hỏng: {e!r}"[:300], "claude", None)
    if (ROOT / "state/watchdog.fake").exists():
        found["thu"] = ("Lỗi giả để thử.", "auto", lambda: (ROOT / "state/watchdog.fake").unlink() is None)
    for k, (text, who, fix) in found.items():
        o = box["open"].setdefault(k, {"since": NOW().isoformat(), "tries": 0, "told": False})
        o.update(text=text, who=who)
        if who == "auto" and o["tries"] < MAX_FIX:
            o["tries"] += 1
            try:
                done = fix()
            except Exception as e:  # noqa: BLE001
                done = False
                o["err"] = repr(e)[:200]
            if o["tries"] == 1:
                report(box, "fixed" if done else "open",
                       text + (" Đã cho chạy lại." if done else " Chạy lại không được, sẽ thử tiếp."), k)
                o["told"] = True
        elif who == "auto":
            o["who"] = "claude"
            if not o.get("gaveup"):
                o["gaveup"] = True
                report(box, "open", f"{text} Đã chạy lại {MAX_FIX} lần vẫn hỏng, phải xem mã.", k)
        elif not o["told"]:
            o["told"] = True
            report(box, "open", text + {"agent": " Agent tự thử lại sau 30 phút."}.get(who, ""), k)
    # có phép kiểm chưa trả lời được → chưa biết lỗi cũ hết chưa, đừng báo "đã ổn"
    for k in [] if glitch else [k for k in box["open"] if k not in found]:
        o = box["open"].pop(k)
        if not (k == "agent-loi" and "agent-loi-3" in found):
            report(box, "ok", "Đã ổn lại: " + o.get("text", k), k)
    # tin khẩn agent tự gửi (hỏi anh, báo lỗi) → chuyển vào đây để phiên Claude của anh cũng thấy
    top = c.execute("SELECT COALESCE(MAX(id),0) FROM outbox").fetchone()[0]
    for m in c.execute("SELECT id,kind,body FROM outbox WHERE id>? AND kind IN ('alert','ask') ORDER BY id",
                       (box.get("seen_out", top),)).fetchall():
        with REPORT.open("a", encoding="utf-8") as f:      # agent đã tự bật thông báo rồi → chỉ ghi, không bật lần 2
            f.write(json.dumps({"n": next_n(), "ts": NOW().isoformat(), "level": "agent", "key": f"tin#{m['id']}",
                                "text": m["body"]}, ensure_ascii=False) + "\n")
    box["seen_out"] = top
    hard = [k for k, o in box["open"].items() if o.get("who") == "claude" and not o.get("fixing")]
    today = f"{NOW():%Y-%m-%d}"
    if box.get("fix_day") != today:
        box.update(fix_day=today, fixes=0)
    if hard and not listening() and box["fixes"] < FIX_PER_DAY and not agent.paused(c):
        box["fixes"] += 1
        for k in hard:
            box["open"][k]["fixing"] = True
        spawn("_fix", *hard)
    box["beat"] = NOW().isoformat()
    save(BOX, box)


def spawn(*a):
    cmd = [str(agent.PY.with_name("pythonw.exe")), "-X", "utf8", str(Path(__file__).resolve()), *a]
    subprocess.Popen(cmd, cwd=ROOT, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                     creationflags=render.DETACH, close_fds=True)


FIX_PROMPT = """Em là người canh agent của kênh (tools/watchdog.py). Anh giao: agent lỗi thì sửa liền, không đợi anh hỏi.
Lỗi đang mở:
{faults}

Đọc state/runs.log, memory/progress.md, output/*.render.log và mã liên quan trong tools/. Tìm đúng nguyên nhân, sửa nhỏ nhất đủ hết lỗi,
rồi chạy thử để chắc đã hết. Luật trong CLAUDE.md giữ nguyên. Ngoài ra KHÔNG: đăng nhập, nhập mật khẩu/mã, tiêu tiền, vượt CAPTCHA,
đăng/xoá/sửa bài trên kênh, đổi cài đặt bảo mật hay quyền, nâng mức ngân sách, tắt tiến trình không phải do agent mở
(gitnexus và ollama-local là máy chủ MCP của anh), commit, push. Cần mấy việc đó thì ghi rõ để anh làm.
Kết thúc bằng 1–3 câu: nguyên nhân, đã sửa gì, đã thử thế nào, còn gì cần anh."""


def fix(keys):
    """Mở 1 phiên Claude sửa mã. Tính vào ngân sách tuần của agent (bảng runs)."""
    c = agent.db()
    box = load(BOX, {"open": {}})
    faults = "\n".join(f"- [{k}] {box['open'].get(k, {}).get('text', '')}" for k in keys)
    if agent.spent(c, agent.week_start()) >= agent.WEEK_USD:
        return tell("open", "Có lỗi cần sửa mã nhưng agent hết ngân sách tuần:\n" + faults)
    exe = shutil.which("claude") or str(Path.home() / ".local/bin/claude.exe")
    rid = c.execute("INSERT INTO runs(session,kinds,started) VALUES('canh','self_fix',?)", (NOW().isoformat(),)).lastrowid
    c.commit()
    try:
        r = subprocess.run([exe, "-p", "--permission-mode", "auto", "--model", agent.MODEL, "--output-format", "json"]
                           + agent.LEAN, cwd=ROOT, input=FIX_PROMPT.format(faults=faults), capture_output=True, text=True,
                           encoding="utf-8", timeout=45 * 60, creationflags=agent.NOWIN)
        out = json.loads(r.stdout or "{}")
        ok, text = r.returncode == 0 and not out.get("is_error"), (out.get("result") or r.stderr or "")[-600:]
    except (subprocess.TimeoutExpired, ValueError) as e:
        ok, text, out = False, repr(e)[:200], {}
    # ok=-1: phiên sửa hỏng không được tính là "agent lỗi" (khỏi tự gọi mình thành vòng)
    c.execute("UPDATE runs SET ended=?, ok=?, summary=?, cost=? WHERE id=?",
              (NOW().isoformat(), 1 if ok else -1, text, out.get("total_cost_usd"), rid))
    c.commit()
    tell("info" if ok else "open", ("Claude đã xem lỗi: " if ok else "Claude sửa chưa được: ") + text)


def tell(level, text):
    box = load(BOX, {"open": {}})
    report(box, level, text, "self_fix")
    save(BOX, box)


def rows(after=0):
    out = []
    for ln in (REPORT.read_text(encoding="utf-8").splitlines() if REPORT.exists() else []):
        try:
            r = json.loads(ln)
        except ValueError:
            continue
        if r["n"] > after:
            out.append(r)
    return out


def wait(hours):
    end = time.time() + hours * 3600
    while time.time() < end:
        LISTEN.touch()
        new = rows(int(load(CURSOR, 0) or 0))
        if new:
            time.sleep(5)                                  # gom mấy tin ra cùng lúc
            new = rows(int(load(CURSOR, 0) or 0))
            for r in new:
                print(f"#{r['n']} {r['ts'][5:16]} [{r['level']}] {r['key']}: {r['text']}")
            CURSOR.write_text(str(new[-1]["n"]))
            break
        beat = load(BOX, {}).get("beat")
        if beat and NOW() - dt.datetime.fromisoformat(beat) > dt.timedelta(minutes=20) and uptime_min() > 25:
            print(f"PHẦN CANH CHẾT: lần kiểm cuối {beat}. Xem tác vụ AI-Dung-Ngay-Canh.")
            break
        time.sleep(10)
    else:
        print(f"Êm {hours} giờ, không có lỗi. Chạy lại lệnh wait để nghe tiếp.")
    LISTEN.unlink(missing_ok=True)


if __name__ == "__main__":
    if sys.stdout:
        sys.stdout.reconfigure(encoding="utf-8")
    a = sys.argv[1:] or ["-h"]
    if a[0] == "check":
        check()
    elif a[0] == "wait":
        wait(float(a[1]) if len(a) > 1 else 12)
    elif a[0] == "_fix":
        fix(a[1:])
    elif a[0] == "test":
        (ROOT / "state/watchdog.fake").touch()
        print("Đã tạo lỗi giả, lượt kiểm tới sẽ báo.")
    elif a[0] == "status":
        b = load(BOX, {})
        print("Kiểm lần cuối:", b.get("beat"), "· Claude đang nghe:", "có" if listening() else "không")
        print("Lỗi đang mở:", json.dumps(b.get("open", {}), ensure_ascii=False, indent=1))
        for r in rows()[-10:]:
            print(f"#{r['n']} {r['ts'][5:16]} [{r['level']}] {r['text'][:160]}")
    else:
        sys.exit(__doc__)
