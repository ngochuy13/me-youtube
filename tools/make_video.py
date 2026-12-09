"""Dựng 1 Short dọc 1080x1920 từ kịch bản markdown (content/scripts/NN-*.md).

Dùng:  .venv/Scripts/python tools/make_video.py content/scripts/01-prompt-4-phan.md
Ra:    output/01-prompt-4-phan.mp4 (+ thư mục output/01-prompt-4-phan/ chứa ảnh/âm từng cảnh)

Định dạng kịch bản: front-matter (title, description, tags, tool, tested) rồi các cảnh `## tên`:
  CHỮ:   các dòng chữ trên màn hình. Dòng bắt đầu "! " = vàng to, "> " = xanh ngọc to.
  LỆNH:  câu lệnh mẫu, hiện trong khung (thay cho CHỮ).
  ĐỌC:   lời đọc (Piper TTS tiếng Việt, chạy trên máy).
  GIỮ:   số giây tối thiểu của cảnh (mặc định = độ dài lời đọc + 0.5s).
  CHƯƠNG: tên chương (video dài) → ghi mốc thời gian vào mô tả YouTube.
  CLIP:  tên tệp quay màn hình trong content/clips/ → chiếu dưới chữ (chữ cảnh đó nên ≤ 3 dòng).
Front-matter `format: long` → video ngang 1920×1080 (video dài hằng tuần, 6–12 phút) + ảnh bìa thumb.png.
Front-matter thêm `music: tên.mp3` (trong content/music/, nhạc YouTube Audio Library) → nhạc nền ≈ -20 dB.

GIỌNG THẬT: đặt bản thu ở content/voice/<tên-kịch-bản>.m4a (hoặc .wav/.mp3…), đọc lần lượt
các dòng ĐỌC:, nghỉ ~1,5 giây giữa các cảnh. Công cụ tự lọc ồn, cân âm lượng, cắt theo chỗ nghỉ.
Không có bản thu → dùng giọng AI Piper và ghi ai_voice=true vào output/<tên>.json (upload.py gắn nhãn AI).
"""
import json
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
VOICE_DIR, CLIP_DIR, MUSIC_DIR = ROOT / "content/voice", ROOT / "content/clips", ROOT / "content/music"
CLONE_REF = VOICE_DIR / "_ref.wav"   # đoạn 3–8 giây giọng anh, cắt từ _mau-giong.*
TTS_PY = ROOT / ".venv-tts/Scripts/python.exe"
AUDIO_EXT = (".m4a", ".wav", ".mp3", ".aac", ".ogg", ".opus", ".flac", ".webm", ".3gp", ".amr")
CLIP_W, CLIP_H, CLIP_Y = 960, 820, 680   # khung clip quay màn hình
CLIP_X = None         # None = giữa; video dài: clip bên phải, chữ bên trái
TEXT_W_CLIP = None    # bề rộng chữ khi cảnh có clip (None = cả khung)
MUSIC_VOL = 0.1       # ≈ -20 dB so với giọng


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
        sc = {"name": name.strip(), "text": [], "prompt": "", "voice": "", "hold": 0.0, "clip": "", "chapter": ""}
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
            elif ln.startswith("CHƯƠNG:"):
                key, sc["chapter"] = None, ln[7:].strip()
            elif ln.startswith("CLIP:"):
                key, sc["clip"] = None, ln[5:].strip()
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
        tw = TEXT_W_CLIP if sc["clip"] and TEXT_W_CLIP else W - 2 * MARGIN
        for part in wrap(d, s, f, tw):
            rows.append((part, f, c, int(f.size * 0.35)))
        rows[-1] = rows[-1][:3] + (int(f.size * 0.8),)
    total_h = sum(r[1].size + r[3] for r in rows)
    y = SAFE_TOP + 40 if sc["clip"] else SAFE_TOP + max(0, (SAFE_BOTTOM - SAFE_TOP - total_h) // 2)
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


def clone_all(scenes, work):
    """Đọc mọi dòng ĐỌC: bằng giọng nhân bản trong 1 lần nạp mô hình → [(wav, giây)]."""
    jobs = [{"text": sc["voice"], "out": str(work / f"c{i:02d}.wav")}
            for i, sc in enumerate(scenes) if sc["voice"]]
    jp = work / "clone_jobs.json"
    jp.write_text(json.dumps(jobs, ensure_ascii=False), encoding="utf-8")
    subprocess.run([str(TTS_PY), str(ROOT / "tools/clone_tts.py"), str(CLONE_REF), str(jp)],
                   check=True, capture_output=True, env={**os.environ, "PYTHONUTF8": "1"})
    out = []
    for j in jobs:
        wav = Path(j["out"]).with_name(Path(j["out"]).stem + "_n.wav")
        ff("-i", j["out"], "-af", "loudnorm=I=-16:TP=-1.5,apad=pad_dur=0.3", "-ar", "44100", "-ac", "1", wav)
        with wave.open(str(wav)) as w:
            out.append((wav, w.getnframes() / w.getframerate()))
    return out


def ff(*args):
    subprocess.run([FFMPEG, "-y", "-loglevel", "error", *map(str, args)], check=True)


def ff_stderr(*args):
    return subprocess.run([FFMPEG, *map(str, args)], capture_output=True, text=True,
                          encoding="utf-8", errors="replace").stderr


def probe_dur(path):
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", ff_stderr("-i", path))
    return int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3])


def find_recording(name):
    for ext in AUDIO_EXT:
        p = VOICE_DIR / f"{name}{ext}"
        if p.exists():
            return p
    return None


def split_recording(rec, n, work):
    """Cắt 1 bản thu thành n đoạn tại n-1 khoảng nghỉ dài nhất (anh nghỉ ~1,5s giữa các cảnh)."""
    clean = work / "voice_clean.wav"
    ff("-i", rec, "-af", "highpass=f=80,afftdn=nf=-25,loudnorm=I=-16:TP=-1.5:LRA=11",
       "-ar", "44100", "-ac", "1", clean)
    err = ff_stderr("-i", clean, "-af", "silencedetect=noise=-35dB:d=0.7", "-f", "null", "-")
    starts = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", err)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", err)]
    total = probe_dur(clean)
    sil = list(zip(starts, ends + [total] * (len(starts) - len(ends))))
    lead = next((e for s, e in sil if s <= 0.3), 0.0)
    tail = next((s for s, e in sil if e >= total - 0.3 and s > lead), total)
    gaps = [(e - s, s, e) for s, e in sil if s > lead and e < tail]
    if len(gaps) < n - 1:
        sys.exit(f"DỪNG: bản thu {rec.name} chỉ có {len(gaps)} chỗ nghỉ, cần {n - 1}. "
                 "Đọc lại, nghỉ ~1,5 giây giữa các cảnh.")
    cuts = sorted(sorted(gaps, reverse=True)[: n - 1], key=lambda g: g[1])
    segs, prev = [], max(lead - 0.15, 0)
    for _, s, e in cuts:
        segs.append((prev, s + 0.15))
        prev = e - 0.15
    segs.append((prev, min(tail + 0.3, total)))
    out = []
    for i, (a, b) in enumerate(segs):
        p = work / f"{i:02d}.wav"
        ff("-i", clean, "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-ar", "44100", "-ac", "1", p)
        out.append((p, b - a))
    return out


def scene_video(png, wav, dur, out, clip=None):
    args = ["-loop", "1", "-i", png]
    if clip:
        args += ["-stream_loop", "-1", "-i", CLIP_DIR / clip]
    args += ["-i", wav]
    a_idx = 2 if clip else 1
    if clip:
        ox = f"{CLIP_X}+({CLIP_W}-w)/2" if CLIP_X else "(W-w)/2"
        fc = (f"[1:v]scale={CLIP_W}:{CLIP_H}:force_original_aspect_ratio=decrease,setsar=1,fps=30[c];"
              f"[0:v][c]overlay={ox}:{CLIP_Y}+({CLIP_H}-h)/2,format=yuv420p[v]")
        args += ["-filter_complex", fc, "-map", "[v]", "-map", f"{a_idx}:a"]
    else:
        args += ["-tune", "stillimage", "-pix_fmt", "yuv420p"]
    ff(*args, "-af", "apad", "-t", f"{dur:.2f}", "-r", "30", "-c:v", "libx264",
       "-c:a", "aac", "-ar", "44100", "-ac", "2", out)


def use_long():
    """Bố cục ngang 16:9 cho video dài."""
    global W, H, MARGIN, SAFE_TOP, SAFE_BOTTOM, CLIP_W, CLIP_H, CLIP_Y, CLIP_X, TEXT_W_CLIP
    W, H, MARGIN, SAFE_TOP, SAFE_BOTTOM = 1920, 1080, 140, 230, 1000
    CLIP_X, CLIP_W, CLIP_H, CLIP_Y, TEXT_W_CLIP = 760, 1060, 700, 260, 560


def render_thumb(meta, out):
    img = Image.new("RGB", (1280, 720), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 1280, 16], fill=CYAN)
    f = font(FONT_B, 96)
    lines = wrap(d, meta.get("thumb", meta["title"]).upper(), f, 1280 - 160)[:3]
    y = (720 - len(lines) * 115) // 2
    for i, ln in enumerate(lines):
        d.text((80, y + i * 115), ln, font=f, fill=YELLOW if i == len(lines) - 1 else WHITE)
    d.text((80, 640), "AI DÙNG NGAY", font=font(FONT_B, 40), fill=CYAN)
    img.save(out)


def build(script_path: Path):
    meta, scenes = parse(script_path.read_text(encoding="utf-8"))
    long = meta.get("format") == "long"
    if long:
        use_long()
    name = script_path.stem
    work = ROOT / "output" / name
    work.mkdir(parents=True, exist_ok=True)
    rec = find_recording(name)
    if rec:
        voices = split_recording(rec, sum(1 for s in scenes if s["voice"]), work)
        print(f"Giọng thật: {rec.name}")
    elif CLONE_REF.exists() and TTS_PY.exists():
        voices = clone_all(scenes, work)
        print("Giọng nhân bản của anh (AI) → phải gắn nhãn.")
    else:
        voices = None
        print("CẢNH BÁO: chưa có bản thu content/voice/" + name + ".* → dùng giọng AI (phải gắn nhãn).")
    for sc in scenes:
        if sc["clip"] and not (CLIP_DIR / sc["clip"]).exists():
            sys.exit(f"DỪNG: thiếu clip content/clips/{sc['clip']}")
    parts, vi, chapters = [], 0, []
    for i, sc in enumerate(scenes):
        png, mp4 = work / f"{i:02d}.png", work / f"{i:02d}.mp4"
        (render_prompt if sc["prompt"] else render_text)(sc, i, len(scenes), png)
        wav, dur = work / f"{i:02d}.wav", 0.0
        if sc["voice"]:
            if voices:
                wav, dur = voices[vi]
                dur += 0.2
                vi += 1
            else:
                dur = tts(sc["voice"], wav) + 0.5
        else:
            ff("-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", "0.1", wav)
        dur = max(dur, sc["hold"], 1.5)
        if sc["chapter"]:
            chapters.append((round(sum(d for _, d in parts)), sc["chapter"]))
        scene_video(png, wav, dur, mp4, sc["clip"])
        parts.append((mp4, dur))
    lst = work / "list.txt"
    lst.write_text("".join(f"file '{p.as_posix()}'\n" for p, _ in parts), encoding="utf-8")
    final = ROOT / "output" / f"{name}.mp4"
    total = sum(d for _, d in parts)
    music = meta.get("music")
    if music:
        joined = work / "joined.mp4"
        ff("-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", joined)
        fc = (f"[1:a]volume={MUSIC_VOL},afade=t=out:st={max(total - 1.5, 0):.2f}:d=1.5[m];"
              "[0:a][m]amix=inputs=2:duration=first:normalize=0[a]")
        ff("-i", joined, "-stream_loop", "-1", "-i", MUSIC_DIR / music, "-filter_complex", fc,
           "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", final)
    else:
        ff("-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", final)
    info = {"ai_voice": rec is None, "voice": "thu" if rec else ("nhan-ban" if voices else "piper"), "clips": sum(1 for s in scenes if s["clip"]),
            "music": music or None, "duration": round(total, 1), "long": long, "chapters": chapters}
    if long:
        render_thumb(meta, final.with_name(f"{name}-thumb.png"))
    final.with_suffix(".json").write_text(json.dumps(info, ensure_ascii=False), encoding="utf-8")
    print(f"{final}  {total:.1f}s  {len(parts)} cảnh  {info}")
    lo, hi = (360, 720) if long else (30, 45)
    if not lo <= total <= hi:
        print(f"CẢNH BÁO: ngoài khung {lo}–{hi} giây")
    return final, meta, total


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    build(Path(sys.argv[1]))
