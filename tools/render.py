"""Dựng video TÁCH khỏi phiên Claude: phiên tắt thì bản dựng vẫn chạy tiếp (19–20/12/2026 bài 32 chết 3 lần vì chạy nền trong phiên).

  render.py start <kịch bản> [--force]   bắt đầu dựng (chỉ 1 bản mỗi lúc); đã có mp4 mới hơn kịch bản → báo XONG luôn
                                         trước khi dựng: tools/review_script.py soát kịch bản; lần đầu có lỗi → mã 3, sửa rồi start lại
                                         kịch bản thiếu `style: anim` → từ chối (24/12/2026: mọi bài mới là kiểu hoạt hình; anh bảo làm kiểu cũ → `style: cu`)
  render.py wait  <kịch bản> [giây]      chờ tối đa N giây (mặc định 540): XONG (mã 0) · ĐANG DỰNG (mã 2) · LỖI (mã 1)
  render.py status                       bản nào đang dựng
"""
import datetime as dt
import json
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from agent import pid_alive  # noqa: E402

STATE = ROOT / "state/render.json"
PY = ROOT / ".venv/Scripts/python.exe"
MAX_H = 3                    # lâu hơn → coi là treo / pid cũ bị máy dùng lại
# tách hẳn: không cửa sổ, nhóm riêng, ra khỏi job của phiên Claude
DETACH = subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP | subprocess.CREATE_BREAKAWAY_FROM_JOB


def load():
    try:
        return json.loads(STATE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def running():
    """Bản đang dựng thật, hoặc {}."""
    s = load()
    if s.get("state") != "running":
        return {}
    age = dt.datetime.now() - dt.datetime.fromisoformat(s["started"])
    return s if age < dt.timedelta(hours=MAX_H) and pid_alive(s["pid"]) else {}


def paths(script):
    p = Path(script)
    p = (p if p.is_absolute() else ROOT / p).resolve()
    if not p.exists():
        sys.exit(f"LỖI: không có kịch bản {p}")
    return p, ROOT / "output" / f"{p.stem}.mp4", ROOT / "output" / f"{p.stem}.render.log"


OLD_STYLE = ("LỖI: kịch bản không phải kiểu hoạt hình. Thêm `style: anim` và viết theo mẫu content/scripts/52-*.md "
             "(HÌNH:/HỎI:/ĐÁP:, không CLIP). Chỉ dùng `style: cu` khi anh bảo làm kiểu cũ.")


def style_ok(script):
    from make_video import parse
    return parse(script.read_text(encoding="utf-8"))[0].get("style") in ("anim", "cu")


def finished(script, mp4):
    # .json được make_video ghi SAU CÙNG → có nó mới là dựng trọn
    info = mp4.with_suffix(".json")
    return mp4.exists() and info.exists() and min(mp4.stat().st_mtime, info.stat().st_mtime) > script.stat().st_mtime


def start(script, force=False):
    p, mp4, lg = paths(script)
    if (r := running()):
        print(f"ĐANG DỰNG {r['name']} từ {r['started'][11:16]} — mỗi lúc chỉ 1 bản." +
              ("" if r["name"] == p.stem else " Chờ xong rồi start lại."))
        return 2
    if finished(p, mp4) and not force:
        print(f"XONG sẵn: {mp4}")
        return 0
    if not style_ok(p):
        print(OLD_STYLE)
        return 1
    if not force:                         # 21/12/2026: phiên mới (Haiku) soát kịch bản trước khi tốn công dựng
        from review_script import gate
        if not gate(p):
            return 3
    mp4.parent.mkdir(exist_ok=True)
    cmd = [str(PY), "-X", "utf8", str(Path(__file__).resolve()), "_run", str(p)]
    with lg.open("w", encoding="utf-8") as f:
        pr = subprocess.Popen(cmd, cwd=ROOT, stdin=subprocess.DEVNULL, stdout=f, stderr=subprocess.STDOUT,
                              creationflags=DETACH, close_fds=True)
    for _ in range(20):                  # _run tự ghi pid thật của nó
        time.sleep(0.5)
        if load().get("name") == p.stem and running():
            print(f"ĐÃ BẮT ĐẦU dựng {p.stem}. Phiên tắt vẫn chạy. Kiểm: render.py wait {script}")
            return 0
        if pr.poll() is not None:
            break
    print("LỖI: không khởi động được, xem", lg)
    return 1


def run(script):
    import os
    p, _, _ = paths(script)
    s = {"name": p.stem, "pid": os.getpid(), "state": "running",
         "started": dt.datetime.now().replace(microsecond=0).isoformat()}
    STATE.parent.mkdir(exist_ok=True)
    STATE.write_text(json.dumps(s), encoding="utf-8")
    r = subprocess.run([str(PY), "-X", "utf8", str(ROOT / "tools/make_video.py"), str(p)], cwd=ROOT,
                       creationflags=subprocess.CREATE_NO_WINDOW)
    s.update(state="done" if r.returncode == 0 else "failed", rc=r.returncode,
             ended=dt.datetime.now().replace(microsecond=0).isoformat())
    STATE.write_text(json.dumps(s), encoding="utf-8")


def wait(script, secs=540):
    p, mp4, lg = paths(script)
    end = time.time() + secs
    while (r := running()) and r["name"] == p.stem and time.time() < end:
        time.sleep(3)
    if r and r["name"] == p.stem:
        print(f"ĐANG DỰNG {p.stem} từ {r['started'][11:16]}")
        return 2
    if finished(p, mp4):
        print(f"XONG: {mp4}")
        return 0
    tail = lg.read_text(encoding="utf-8", errors="replace")[-800:] if lg.exists() else "(chưa từng dựng)"
    print(f"LỖI/CHƯA CÓ {p.stem}:\n{tail}")
    return 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    a = sys.argv[1:]
    if a[:1] == ["start"] and len(a) > 1:
        sys.exit(start(a[1], "--force" in a))
    elif a[:1] == ["wait"] and len(a) > 1:
        sys.exit(wait(a[1], int(a[2]) if len(a) > 2 else 540))
    elif a[:1] == ["_run"]:
        run(a[1])
    elif a[:1] == ["status"]:
        print(json.dumps(running() or {"state": "không có bản nào đang dựng", "last": load()}, ensure_ascii=False))
    else:
        sys.exit(__doc__)
