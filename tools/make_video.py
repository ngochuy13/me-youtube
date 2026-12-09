"""Dựng 1 Short dọc 1080x1920 từ kịch bản markdown (content/scripts/NN-*.md).

Dùng:  .venv/Scripts/python tools/make_video.py content/scripts/01-prompt-4-phan.md
Ra:    output/01-prompt-4-phan.mp4 (+ thư mục output/01-prompt-4-phan/ chứa ảnh/âm từng cảnh)

Định dạng kịch bản: front-matter (title, description, tags, tool, tested) rồi các cảnh `## tên`:
  CHỮ:   các dòng chữ trên màn hình. Dòng bắt đầu "! " = vàng to, "> " = xanh ngọc to.
  LỆNH:  câu lệnh mẫu, hiện trong khung (thay cho CHỮ).
  ĐỌC:   lời đọc (Piper TTS tiếng Việt, chạy trên máy).
  GIỮ:   số giây tối thiểu của cảnh (mặc định = độ dài lời đọc + 0.5s).
"""
import os
import re
import subprocess
import sys
import wave
from pathlib import Path

import imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
VOICE = ROOT / "tools/voices/vi_VN-vais1000-medium.onnx"
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
W, H = 1080, 1920
BG, CYAN, YELLOW, WHITE, BOX = "#0F172A", "#22D3EE", "#FACC15", "#F8FAFC", "#1E293B"
FONT_B = "C:/Windows/Fonts/arialbd.ttf"
FONT_R = "C:/Windows/Fonts/arial.ttf"
MARGIN = 90           # lề trái/phải
SAFE_TOP, SAFE_BOTTOM = 260, 1450   # tránh vùng nút/chú thích của Shorts
VOICE_SPEED = 1.0     # length_scale của Piper: <1 nhanh hơn


def font(path, size):
    return ImageFont.truetype(path, size)


def parse(md: str):
    meta, body = {}, md
    m = re.match(r"---\n(.*?)\n---\n(.*)", md, re.S)
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
        body = m.group(2)
    scenes = []
    for block in re.split(r"^## ", body, flags=re.M)[1:]:
        name, *lines = block.strip().splitlines()
        sc = {"name": name.strip(), "text": [], "prompt": "", "voice": "", "hold": 0.0}
        key = None
        for ln in lines:
            if ln.startswith("CHỮ:"):
                key = "text"
                rest = ln[4:].strip()
                if rest:
                    sc["text"].append(rest)
            elif ln.startswith("LỆNH:"):
                key, sc["prompt"] = None, ln[5:].strip()
            elif ln.startswith("ĐỌC:"):
                key, sc["voice"] = None, ln[4:].strip()
            elif ln.startswith("GIỮ:"):
                key, sc["hold"] = None, float(ln[4:].strip())
            elif key == "text" and ln.strip():
                sc["text"].append(ln.strip())
        scenes.append(sc)
    return meta, scenes


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = f"{cur} {w}".strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def brand(draw, idx, total):
    draw.text((MARGIN, 150), "MẸO AI DÙNG NGAY", font=font(FONT_B, 40), fill=CYAN)
    # thanh tiến độ theo cảnh
    seg = (W - 2 * MARGIN) / total
    for i in range(total):
        x0 = MARGIN + i * seg
        draw.rectangle([x0 + 4, 215, x0 + seg - 4, 223], fill=CYAN if i <= idx else BOX)


def render_text(sc, idx, total, out):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    brand(d, idx, total)
    rows = []  # (text, font, color, gap_after)
    for ln in sc["text"]:
        if ln.startswith("! "):
            f, c, s = font(FONT_B, 92), YELLOW, ln[2:]
        elif ln.startswith("> "):
            f, c, s = font(FONT_B, 110), CYAN, ln[2:]
        else:
            f, c, s = font(FONT_B if not ln.startswith('"') else FONT_R, 64), WHITE, ln
        for part in wrap(d, s, f, W - 2 * MARGIN):
            rows.append((part, f, c, int(f.size * 0.35)))
        rows[-1] = rows[-1][:3] + (int(f.size * 0.8),)
    total_h = sum(r[1].size + r[3] for r in rows)
    y = SAFE_TOP + max(0, (SAFE_BOTTOM - SAFE_TOP - total_h) // 2)
    for text, f, c, gap in rows:
        d.text((MARGIN, y), text, font=f, fill=c)
        y += f.size + gap
    img.save(out)


def render_prompt(sc, idx, total, out):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    brand(d, idx, total)
    d.text((MARGIN, SAFE_TOP + 20), "CÂU LỆNH MẪU · chụp lại", font=font(FONT_B, 52), fill=YELLOW)
    f = font(FONT_R, 50)
    pad = 50
    lines = []
    for para in sc["prompt"].split("\n"):
        lines += wrap(d, para, f, W - 2 * MARGIN - 2 * pad)
    box_h = len(lines) * 68 + 2 * pad
    top = SAFE_TOP + 120
    d.rounded_rectangle([MARGIN, top, W - MARGIN, top + box_h], radius=28, fill=BOX, outline=CYAN, width=4)
    y = top + pad
    for ln in lines:
        d.text((MARGIN + pad, y), ln, font=f, fill=WHITE)
        y += 68
    img.save(out)


def tts(text, out):
    subprocess.run(
        [sys.executable, "-m", "piper_tts", "-m", str(VOICE), "-f", str(out),
         "--length-scale", str(VOICE_SPEED), "--sentence-silence", "0.2"],
        input=text.encode("utf-8"), check=True, capture_output=True,
        env={**os.environ, "PYTHONUTF8": "1"},
    )
    with wave.open(str(out)) as w:
        return w.getnframes() / w.getframerate()


def build(script_path: Path):
    meta, scenes = parse(script_path.read_text(encoding="utf-8"))
    name = script_path.stem
    work = ROOT / "output" / name
    work.mkdir(parents=True, exist_ok=True)
    parts = []
    for i, sc in enumerate(scenes):
        png, wav, mp4 = work / f"{i:02d}.png", work / f"{i:02d}.wav", work / f"{i:02d}.mp4"
        (render_prompt if sc["prompt"] else render_text)(sc, i, len(scenes), png)
        dur = tts(sc["voice"], wav) + 0.5 if sc["voice"] else 0
        dur = max(dur, sc["hold"], 1.5)
        subprocess.run(
            [FFMPEG, "-y", "-loglevel", "error", "-loop", "1", "-i", str(png), "-i", str(wav),
             "-af", "apad", "-t", f"{dur:.2f}", "-r", "30", "-c:v", "libx264", "-tune", "stillimage",
             "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "44100", "-ac", "2", str(mp4)],
            check=True,
        )
        parts.append((mp4, dur))
    lst = work / "list.txt"
    lst.write_text("".join(f"file '{p.as_posix()}'\n" for p, _ in parts), encoding="utf-8")
    final = ROOT / "output" / f"{name}.mp4"
    subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
                    "-c", "copy", str(final)], check=True)
    total = sum(d for _, d in parts)
    print(f"{final}  {total:.1f}s  {len(parts)} cảnh")
    if not 30 <= total <= 45:
        print("CẢNH BÁO: ngoài khung 30–45 giây")
    return final, meta, total


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    build(Path(sys.argv[1]))
