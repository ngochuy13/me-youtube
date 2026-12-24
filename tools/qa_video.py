"""Kiểm tra video trước khi đăng (học từ WeftCut: tự xem lại khung hình + bảng luật có đáp án rõ).

    python tools/qa_video.py content/scripts/NN-ten.md

Đọc output/NN-ten.mp4 (+ .json do make_video.py ghi), rồi:
  LỖI (không được đăng — upload.py từ chối):
    - sai khổ (1080×1920 / 1920×1080), không có tiếng, độ dài lệch bản dựng > 1,5 giây
    - có đoạn màn hình đen ≥ 0,5 giây
    - khung đầu trống (gần như một màu) → hook hỏng
    - giây đầu im lặng > 1 giây (lời đọc phải vào ngay)
    - cảnh hook mở bằng chữ nêu vấn đề / chào hỏi ("VẤN ĐỀ", "Xin chào", "Bạn có biết"…)
  CẢNH BÁO (sửa được thì sửa, không thì ghi lý do vào nhật ký):
    - hình đứng yên ≥ 4 giây, im lặng giữa bài ≥ 1,5 giây
    - chữ hook > 2 dòng hoặc > 8 chữ/dòng, câu đọc đầu > 12 chữ (~2 giây)
    - Shorts ngoài 25–90 giây
    - cảnh giữa bài chỉ có chữ (nên có CLIP riêng), hoặc dài > 10 giây mà không có PHÓNG
Ghi output/NN-ten-qa.png: tờ ghép ~12 khung hình (giây 0, giây 1, đầu + cuối mỗi cảnh) có kẻ
vùng an toàn đỏ (trên/dưới vạch là chỗ nút Like/chú thích của Shorts/Reels che) → agent PHẢI
mở ảnh này xem: chữ tràn/bị cắt, chữ nằm dưới vạch dưới, câu lệnh đọc không rõ → sửa rồi dựng lại.
Ghi output/NN-ten-qa.json: {status: "ok"|"loi", errors, warnings, sheet, video_mtime}.
Thoát mã 1 khi có LỖI.
"""
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

import imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont, ImageStat

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_video import borrow_clips, parse  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
SAFE_TOP, SAFE_BOTTOM = 260, 1450          # như make_video.py (khổ dọc)
BAD_HOOK = re.compile(r"^(vấn đề|xin chào|chào (các )?bạn|bạn có biết|hôm nay|mẹo \d+)", re.I)


def ff_err(*args):
    r = subprocess.run([FFMPEG, "-hide_banner", *map(str, args)], capture_output=True)
    return r.stderr.decode("utf-8", "replace")


def probe(video):
    err = ff_err("-i", video)
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", err)
    dur = int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3]) if m else 0.0
    v = re.search(r"Video: .*?, (\d{3,5})x(\d{3,5})", err)
    return dur, (int(v[1]), int(v[2])) if v else (0, 0), "Audio:" in err


def spans(err, kind):
    """[(start, end)] từ blackdetect / freezedetect / silencedetect."""
    if kind == "black":
        return [(float(a), float(b)) for a, b in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", err)]
    key = {"freeze": "freezedetect.freeze", "silence": "silence"}[kind]
    st = [float(x) for x in re.findall(key + r"_start: (-?[\d.]+)", err)]
    en = [float(x) for x in re.findall(key + r"_end: ([\d.]+)", err)]
    return list(zip(st, en + [None] * (len(st) - len(en))))


def frame(video, t, width):
    out = Path(video).with_name(f"_qa_frame_{os.getpid()}.png")   # mỗi tiến trình 1 tệp, chạy song song không đụng nhau
    subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", str(video),
                    "-frames:v", "1", "-vf", f"scale={width}:-2", str(out)], check=True)
    img = Image.open(out).convert("RGB")
    img.load()
    out.unlink()
    return img


def sample_times(dur, scenes_dur):
    ts = [0.05, 1.0]
    if scenes_dur:
        t = 0.0
        for d in scenes_dur:
            ts += [t + min(0.8, d / 3), t + d - 0.3]
            t += d
    else:
        ts += [dur * k / 10 for k in range(1, 10)]
    ts = sorted({round(min(max(x, 0.05), dur - 0.1), 2) for x in ts})
    keep = []
    for x in ts:
        if not keep or x - keep[-1] >= 0.4:
            keep.append(x)
    if len(keep) > 12:                      # giữ 2 khung đầu, rải đều phần còn lại
        rest = keep[2:]
        keep = keep[:2] + [rest[round(i * (len(rest) - 1) / 9)] for i in range(10)]
    return keep


def contact_sheet(video, times, size, out):
    vertical = size[1] > size[0]
    cw = 270 if vertical else 480
    ch = round(cw * size[1] / size[0])
    cols = 6 if vertical else 3
    rows = -(-len(times) // cols)
    sheet = Image.new("RGB", (cols * (cw + 10) + 10, rows * (ch + 40) + 10), "#111")
    d = ImageDraw.Draw(sheet)
    try:
        f = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 20)
    except OSError:
        f = ImageFont.load_default()
    first = None
    for i, t in enumerate(times):
        img = frame(video, t, cw)
        if first is None:
            first = img
        x, y = 10 + (i % cols) * (cw + 10), 10 + (i // cols) * (ch + 40)
        sheet.paste(img, (x, y + 30))
        d.text((x, y + 4), f"{t:.1f}s", font=f, fill="#FACC15")
        if vertical:
            k = cw / size[0]
            for yy in (SAFE_TOP * k, SAFE_BOTTOM * k):
                d.line([x, y + 30 + yy, x + cw, y + 30 + yy], fill="#EF4444", width=2)
    sheet.save(out)
    return first


def lint_script(meta, scenes, warn, err):
    if not scenes:
        return
    hook = scenes[0]
    lines = [ln.lstrip("!> ").strip() for ln in hook["text"]]
    if lines and BAD_HOOK.match(lines[0]):
        err.append(f"Hook mở bằng \"{lines[0]}\" — giây đầu phải là KẾT QUẢ, không nêu vấn đề/chào hỏi")
    if len(lines) > 2:
        warn.append(f"Chữ hook {len(lines)} dòng (nên ≤ 2)")
    for ln in lines:
        if len(ln.split()) > 8:
            warn.append(f"Dòng hook > 8 chữ: \"{ln}\"")
    if hook["voice"] and len(hook["voice"].split()) > 12:
        warn.append(f"Câu đọc đầu {len(hook['voice'].split())} chữ (nên ≤ 12, ~2 giây)")


def lint_anim(scenes, warn):
    """Kiểu hoạt hình (style: anim): hook ≤ 5 chữ, mỗi cảnh ≤ 2 dòng chữ, cảnh giữa có HÌNH/HỎI/ĐÁP (góp ý 22/12/2026)."""
    h = scenes[0]
    words = sum(len(ln.lstrip("!> ").split()) for ln in h["text"])
    if words > 5:
        warn.append(f"Hook kiểu hoạt hình {words} chữ (nên ≤ 5)")
    for sc in scenes:
        if len(sc["text"]) > 2:
            warn.append(f"Cảnh '{sc['name']}' {len(sc['text'])} dòng chữ (kiểu hoạt hình nên ≤ 2)")
    for sc in scenes:
        if len(sc["prompt"] or "") > 800:
            warn.append(f"Cảnh '{sc['name']}' câu lệnh {len(sc['prompt'])} ký tự (nên ≤ 800, dài hơn sẽ tràn khung)")
    for sc in scenes[1:-1]:
        if not (sc["prompt"] or sc["icons"] or sc["ask"] or sc["reply"]):
            warn.append(f"Cảnh '{sc['name']}' chỉ có chữ — thêm HÌNH:/HỎI:/ĐÁP:")


def lint_static(scenes, durs, warn):
    """Shorts: cảnh giữa bài phải có hình đổi theo lời, không chỉ chữ đứng im (học từ explainer-video)."""
    borrowed = borrow_clips(scenes)
    for i, sc in enumerate(scenes[1:-1], 1):
        if sc["prompt"]:
            continue
        if not sc["clip"]:
            tam = f"bộ dựng mượn tạm {borrowed[i]}" if i in borrowed else "cảnh TRỐNG HÌNH"
            warn.append(f"Cảnh '{sc['name']}' chỉ có chữ ({tam}) — nên thêm CLIP đúng ý cảnh")
        if i < len(durs) and durs[i] > 10 and not sc["focus"]:
            warn.append(f"Cảnh '{sc['name']}' dài {durs[i]:.1f}s — tách cảnh, hoặc thêm PHÓNG: trỏ chỗ đang nói")


def check(script):
    script = Path(script)
    meta, scenes = parse(script.read_text(encoding="utf-8"))
    video = ROOT / "output" / f"{script.stem}.mp4"
    report = ROOT / "output" / f"{script.stem}-qa.json"
    sheet = ROOT / "output" / f"{script.stem}-qa.png"
    err, warn = [], []
    if not video.exists():
        sys.exit(f"DỪNG: chưa có {video.name} — chạy make_video.py trước.")
    info_p = video.with_suffix(".json")
    info = json.loads(info_p.read_text(encoding="utf-8")) if info_p.exists() else {}
    long = meta.get("format") == "long"

    dur, size, has_audio = probe(video)
    want = (1920, 1080) if long else (1080, 1920)
    if size != want:
        err.append(f"Khổ {size[0]}×{size[1]}, cần {want[0]}×{want[1]}")
    if not has_audio:
        err.append("Video không có tiếng")
    if info.get("duration") and abs(info["duration"] - dur) > 1.5:
        err.append(f"Dài {dur:.1f}s nhưng bản dựng tính {info['duration']}s — dựng bị cụt/thừa")
    if not long and not 25 <= dur <= 90:
        warn.append(f"Shorts dài {dur:.1f}s (nên 25–90s)")

    e = ff_err("-i", video, "-vf", "blackdetect=d=0.5:pix_th=0.08:pic_th=0.98,freezedetect=n=0.001:d=4",
               "-af", "silencedetect=noise=-40dB:d=1", "-f", "null", "-")
    for a, b in spans(e, "black"):
        err.append(f"Màn hình đen {a:.1f}–{b:.1f}s")
    hold, t0 = [], 0.0                      # cảnh câu lệnh (LỆNH:) cố ý đứng lâu cho người xem chụp
    for sc, d in zip(scenes, info.get("scenes") or []):
        if sc["prompt"]:
            hold.append((t0, t0 + d))
        t0 += d
    in_hold = lambda a, b: any(h0 - 0.3 <= a and b <= h1 + 0.3 for h0, h1 in hold)
    for a, b in spans(e, "freeze"):
        b = b if b else dur
        if not in_hold(a, b):
            warn.append(f"Hình đứng yên {a:.1f}–{b:.1f}s")
    for a, b in spans(e, "silence"):
        b = b if b else dur
        if a <= 0.05 and b > 1.0:
            err.append(f"Im lặng ở đầu tới {b:.1f}s — lời đọc phải vào trong giây đầu")
        elif b - a >= (1.5 if info.get("scenes") else 3.0) and b < dur - 0.5 and not in_hold(a, b):
            warn.append(f"Im lặng giữa bài {a:.1f}–{b:.1f}s")

    lint_script(meta, scenes, warn, err)
    if not long:
        if meta.get("style") == "anim":
            lint_anim(scenes, warn)
        else:
            lint_static(scenes, info.get("scenes") or [], warn)

    first = contact_sheet(video, sample_times(dur, info.get("scenes")), size, sheet)
    if first is not None and max(ImageStat.Stat(first.convert("L")).stddev) < 6:
        err.append("Khung đầu gần như trống (một màu) — hook không hiện ngay")

    status = "loi" if err else "ok"
    report.write_text(json.dumps({"status": status, "errors": err, "warnings": warn, "duration": round(dur, 1),
                                  "sheet": str(sheet.relative_to(ROOT)), "video_mtime": video.stat().st_mtime,
                                  "checked_at": time.strftime("%Y-%m-%d %H:%M")}, ensure_ascii=False, indent=1),
                      encoding="utf-8")
    print(f"QA {script.stem}: {'LỖI' if err else 'OK'} · {dur:.1f}s · tờ khung hình: {sheet.relative_to(ROOT)}")
    for x in err:
        print("  LỖI:", x)
    for x in warn:
        print("  CẢNH BÁO:", x)
    print("→ Mở tờ khung hình xem: chữ tràn/bị cắt, chữ dưới vạch đỏ dưới, câu lệnh đọc rõ, giây 0 là kết quả.")
    return not err


def passed(script):
    """upload.py gọi: True nếu đã QA ok cho đúng bản video hiện tại."""
    script = Path(script)
    video = ROOT / "output" / f"{script.stem}.mp4"
    rp = ROOT / "output" / f"{script.stem}-qa.json"
    if not (video.exists() and rp.exists()):
        return False, "chưa chạy tools/qa_video.py"
    r = json.loads(rp.read_text(encoding="utf-8"))
    if abs(r.get("video_mtime", 0) - video.stat().st_mtime) > 1:
        return False, "video đã dựng lại sau lần QA — chạy lại tools/qa_video.py"
    if r.get("status") != "ok":
        return False, "QA báo LỖI: " + "; ".join(r.get("errors", []))
    return True, ""


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(0 if check(sys.argv[1]) else 1)
