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
         Ảnh (.png) được đặt trong khung cửa sổ trình duyệt; mọi cảnh tĩnh có máy quay chậm (zoom/lia).
  PHÓNG: điểm cần phóng to trên ảnh CLIP, theo lời đọc: "x,y[,độ phóng]; x,y…" — x,y là % từ góc trên trái,
         vd "50,0,1; 30,60,1.8". Bỏ trống → tự đổi góc nhìn mỗi ~4 giây. (Không dùng cho hook và cảnh LỆNH.)
  Shorts: cảnh giữa bài chỉ có CHỮ sẽ tự mượn 1 ảnh CLIP khác của bài, chữ hiện dần theo lời đọc.
Bộ dựng: Remotion (tools/remotion, cần Node) nếu đã `npm i`; ENGINE=ffmpeg → bộ dựng PIL+ffmpeg cũ.
Front-matter `theme: dem|giay|neon|chanh|rung|sang` chọn giao diện; bỏ trống → xoay vòng theo số bài.
Front-matter `format: long` → video ngang 1920×1080 (video dài hằng tuần, 3–12 phút) + ảnh bìa thumb.png.
  Kèm `style: anim` → ảnh bìa robot: `thumb: DÒNG 1 | DÒNG 2`, `thumb_hoi:` (câu hỏi), `thumb_dap:` (câu trả lời thật, ngắn).
Front-matter `style: anim` → KIỂU HOẠT HÌNH (thử từ 22/12/2026): nhân vật robot hoạt hình + bong bóng chat, ít chữ,
  không cần ảnh chụp Chrome. Thêm các dòng: HÌNH: 1–3 biểu tượng lớn ("🧾 → 📊"); HỎI: bong bóng người dùng;
  ĐÁP: bong bóng AI (nhiều dòng, hoặc `@thu [n]` = n dòng câu trả lời thật từ tools/try_prompt.py);
  MẪU: dữ liệu giả để try_prompt.py thử câu lệnh (không hiện lên video). Hook chỉ cần CHỮ ≤ 5 chữ + HÌNH/ĐÁP.
Front-matter thêm `music: tên.mp3` (trong content/music/, nhạc YouTube Audio Library) → nhạc nền ≈ -20 dB.

GIỌNG THẬT: đặt bản thu ở content/voice/<tên-kịch-bản>.m4a (hoặc .wav/.mp3…), đọc lần lượt
các dòng ĐỌC:, nghỉ ~1,5 giây giữa các cảnh. Công cụ tự lọc ồn, cân âm lượng, cắt theo chỗ nghỉ.
Không có bản thu → dùng giọng AI Piper và ghi ai_voice=true vào output/<tên>.json (upload.py gắn nhãn AI).
"""
import json
import os
import re
import shutil
import subprocess
import sys
import wave
from pathlib import Path

import imageio_ffmpeg
from PIL import Image, ImageColor, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
VOICE = ROOT / "tools/voices/vi_VN-vais1000-medium.onnx"
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
W, H = 1080, 1920
# Mỗi video 1 theme (màu, phông, căn chữ, kiểu đầu trang) — không để 2 bài liền nhau giống khuôn.
# Kịch bản ghi `theme: <tên>` để chọn; không ghi → xoay vòng theo số bài (NN).
THEMES = {
    "dem":   dict(bg="#0F172A", bg2="#020617", a1="#22D3EE", a2="#FACC15", fg="#F8FAFC", box="#1E293B", boxfg="#F8FAFC",
                  fb="arialbd.ttf", fr="arial.ttf", align="left", head="bar", dark=True),
    "giay":  dict(bg="#FAF7F0", bg2="#ECE4D3", a1="#E11D48", a2="#1D4ED8", fg="#1F2937", box="#FFFFFF", boxfg="#111827",
                  fb="cambriab.ttf", fr="cambria.ttc", align="left", head="pill", dark=False),
    "neon":  dict(bg="#1A0B33", bg2="#05010D", a1="#C084FC", a2="#4ADE80", fg="#F5F3FF", box="#26123F", boxfg="#F5F3FF",
                  fb="seguisb.ttf", fr="segoeui.ttf", align="center", head="line", dark=True),
    "chanh": dict(bg="#FFE45C", bg2="#FFC91F", a1="#111827", a2="#B91C1C", fg="#111827", box="#111827", boxfg="#FFFFFF",
                  fb="verdanab.ttf", fr="verdana.ttf", align="left", head="pill", dark=False),
    "rung":  dict(bg="#07362F", bg2="#021815", a1="#34D399", a2="#FDE68A", fg="#ECFDF5", box="#0C443C", boxfg="#ECFDF5",
                  fb="calibrib.ttf", fr="calibri.ttf", align="center", head="bar", dark=True),
    "sang":  dict(bg="#EEF2FF", bg2="#D9E0FF", a1="#4338CA", a2="#DB2777", fg="#0F172A", box="#FFFFFF", boxfg="#0F172A",
                  fb="tahomabd.ttf", fr="tahoma.ttf", align="center", head="line", dark=False),
}
T = dict(THEMES["dem"])


def fpath(key):
    return f"C:/Windows/Fonts/{T[key]}"


def pick_theme(name, meta):
    if meta.get("theme") in THEMES:
        return meta["theme"]
    m = re.match(r"(\d+)", name)
    return list(THEMES)[(int(m[1]) - 1) % len(THEMES)] if m else "dem"
MARGIN = 90           # lề trái/phải
SAFE_TOP, SAFE_BOTTOM = 260, 1450   # tránh vùng nút/chú thích của Shorts
VOICE_SPEED = 1.0     # length_scale của Piper: <1 nhanh hơn
VOICE_DIR, CLIP_DIR, MUSIC_DIR = ROOT / "content/voice", ROOT / "content/clips", ROOT / "content/music"
CLONE_REF = VOICE_DIR / "_ref.wav"   # đoạn 3–8 giây giọng anh, cắt từ _mau-giong.*
TTS_PY = ROOT / ".venv-tts/Scripts/python.exe"
# Kênh tiếng Anh (docs/en-pilot.md): front-matter `lang: en` → giọng anh nói tiếng Anh (Chatterbox, .venv-en-tts)
EN_TTS_PY = ROOT / ".venv-en-tts/Scripts/python.exe"
LABELS = {"vi": {"brand": "MẸO AI DÙNG NGAY", "prompt": "CÂU LỆNH MẪU · chụp lại"},
          "en": {"brand": "COPY THIS PROMPT", "prompt": "COPY THIS PROMPT · screenshot it"}}
LANG = {"code": "vi"}
AUDIO_EXT = (".m4a", ".wav", ".mp3", ".aac", ".ogg", ".opus", ".flac", ".webm", ".3gp", ".amr")
CLIP_W, CLIP_H, CLIP_Y = 960, 820, 680   # khung clip quay màn hình
CLIP_X = None         # None = giữa; video dài: clip bên phải, chữ bên trái
TEXT_W_CLIP = None    # bề rộng chữ khi cảnh có clip (None = cả khung)
MUSIC_VOL = 0.1       # ≈ -20 dB so với giọng


def font(path, size):
    return ImageFont.truetype(path, size)


def parse_focus(s):
    """"30,60,1.8; 50,0" → [[0.3, 0.6, 1.8], [0.5, 0.0, 1.5]]"""
    out = []
    for part in filter(str.strip, s.split(";")):
        v = [float(x) for x in part.split(",")]
        if len(v) not in (2, 3):
            sys.exit(f"DỪNG: PHÓNG sai cú pháp \"{part.strip()}\" — cần x,y hoặc x,y,độ phóng")
        out.append([min(max(v[0] / 100, 0), 1), min(max(v[1] / 100, 0), 1), max(v[2] if len(v) == 3 else 1.5, 1)])
    return out


def borrow_clips(scenes):
    """{chỉ số cảnh: ảnh mượn} cho cảnh giữa bài chỉ có chữ: ảnh gần nhất (ưu tiên cảnh sau), khác ảnh vừa chiếu."""
    out, prev = {}, ""
    for i, sc in enumerate(scenes):
        if 0 < i < len(scenes) - 1 and not sc["clip"] and not sc["prompt"]:
            near = sorted((j for j, s in enumerate(scenes) if s["clip"] and is_image(s["clip"])),
                          key=lambda j: (abs(j - i), j < i))
            pool = [scenes[j]["clip"] for j in near]
            pick = next((c for c in pool if c != prev), pool[0] if pool else "")
            if pick:
                out[i] = pick
        prev = sc["clip"] or out.get(i, "") or prev
    return out


def line_times(lines, voice, speech):
    """Giây hiện của từng dòng chữ: lúc lời đọc tới cụm 2 từ chung với dòng đó; không khớp → chia đều."""
    norm = lambda x: re.findall(r"\w+", x.lower())
    raw = voice.split()
    pos, t = [], 0.15                       # ước lượng như phụ đề (Video.jsx · chunks)
    tot = sum(len(w) + 2 for w in raw) or 1
    for w in raw:
        pos += [(n, t) for n in norm(w)]
        t += max(speech - 0.15, 0) * (len(w) + 2) / tot
    out = []
    for i, ln in enumerate(lines):
        if i == 0:
            out.append(0.0)
            continue
        ws = norm(ln)
        pairs = set(zip(ws, ws[1:]))
        hit = next((a[1] for a, b in zip(pos, pos[1:]) if (a[0], b[0]) in pairs and a[1] > out[-1] + 0.8), None)
        even = speech * i / len(lines)
        at = hit if hit is not None else even
        out.append(round(max(out[-1] + 0.3, min(at, speech * 0.7)), 2))
    return out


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
        sc = {"name": name.strip(), "text": [], "prompt": "", "voice": "", "hold": 0.0, "clip": "", "chapter": "", "focus": [],
              "icons": "", "ask": "", "reply": [], "sample": ""}
        key = None
        for ln in lines:
            if ln.startswith("CHỮ:"):
                key = "text"
                rest = ln[4:].strip()
                if rest:
                    sc["text"].append(rest)
            elif ln.startswith("ĐÁP:"):          # kiểu hoạt hình: bong bóng AI trả lời (`@thu` = lấy câu trả lời thật)
                key = "reply"
                rest = ln[4:].strip()
                if rest:
                    sc["reply"].append(rest)
            elif ln.startswith("MẪU:"):          # dữ liệu giả để tools/try_prompt.py thử câu lệnh (không hiện lên video)
                key, sc["sample"] = "sample", ln[4:].strip()
            elif ln.startswith("HỎI:"):          # kiểu hoạt hình: bong bóng người dùng hỏi
                key, sc["ask"] = None, ln[4:].strip()
            elif ln.startswith("HÌNH:"):         # kiểu hoạt hình: 1–3 biểu tượng lớn, vd "🧾 → 📊"
                key, sc["icons"] = None, ln[5:].strip()
            elif ln.startswith("LỆNH:"):
                key, sc["prompt"] = None, ln[5:].strip()
            elif ln.startswith("ĐỌC:"):
                key, sc["voice"] = None, ln[4:].strip()
            elif ln.startswith("CHƯƠNG:"):
                key, sc["chapter"] = None, ln[7:].strip()
            elif ln.startswith("CLIP:"):
                key, sc["clip"] = None, ln[5:].strip()
            elif ln.startswith("PHÓNG:"):
                key, sc["focus"] = None, parse_focus(ln[6:])
            elif ln.startswith("GIỮ:"):
                key, sc["hold"] = None, float(ln[4:].strip())
            elif key in ("text", "reply") and ln.strip():
                sc[key].append(ln.strip())
            elif key == "sample":
                sc["sample"] += "\n" + ln
        sc["sample"] = sc["sample"].strip()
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


def background(seed):
    """Nền chuyển màu dọc + 2 vòng tròn mờ (vị trí theo seed) cho có chiều sâu."""
    import random
    from PIL import ImageFilter
    top, bot = Image.new("RGB", (W, H), T["bg"]), Image.new("RGB", (W, H), T["bg2"])
    mask = Image.linear_gradient("L").resize((W, H))
    img = Image.composite(bot, top, mask)
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    g = ImageDraw.Draw(glow)
    rnd = random.Random(seed)
    for col in (T["a1"], T["a2"]):
        r = rnd.randint(W // 3, W // 2)
        cx, cy = rnd.choice([0, W]) + rnd.randint(-80, 80), rnd.randint(H // 5, H - H // 5)
        rgb = ImageColor.getrgb(col)
        g.ellipse([cx - r, cy - r, cx + r, cy + r], fill=rgb + (38 if T["dark"] else 30,))
    glow = glow.filter(ImageFilter.GaussianBlur(120))
    img.paste(glow, (0, 0), glow)
    return img


def text_x(d, s, f, box_w=None):
    if T["align"] == "center":
        return MARGIN + ((box_w or W - 2 * MARGIN) - d.textlength(s, font=f)) / 2
    return MARGIN


def brand(draw, idx, total):
    label, f = LABELS[LANG["code"]]["brand"], font(fpath("fb"), 40)
    head = T["head"]
    if head == "pill":
        tw = draw.textlength(label, font=f)
        x = text_x(draw, label, f) - 28
        draw.rounded_rectangle([x, 130, x + tw + 56, 200], radius=35, fill=T["a1"])
        draw.text((x + 28, 142), label, font=f, fill=T["bg"])
        for i in range(total):   # chấm tiến độ
            cx = MARGIN + 12 + i * 34
            draw.ellipse([cx - 9, 226, cx + 9, 244], fill=T["a2"] if i <= idx else T["box"])
    elif head == "line":
        draw.text((text_x(draw, label, f), 140), label, font=f, fill=T["a1"])
        draw.rounded_rectangle([MARGIN, 214, W - MARGIN, 222], radius=4, fill=T["box"])
        draw.rounded_rectangle([MARGIN, 214, MARGIN + (W - 2 * MARGIN) * (idx + 1) / total, 222], radius=4, fill=T["a1"])
    else:
        draw.text((MARGIN, 150), label, font=f, fill=T["a1"])
        seg = (W - 2 * MARGIN) / total
        for i in range(total):
            x0 = MARGIN + i * seg
            draw.rectangle([x0 + 4, 215, x0 + seg - 4, 223], fill=T["a1"] if i <= idx else T["box"])


def window(shot, w, h):
    """Ảnh chụp màn hình trong khung cửa sổ trình duyệt có bóng đổ — nhìn như màn hình thật."""
    from PIL import ImageFilter
    bar = 54
    s = shot.copy()
    s.thumbnail((w - 8, h - bar - 8))
    fw, fh = s.width + 8, s.height + bar + 8
    out = Image.new("RGBA", (fw + 80, fh + 80), (0, 0, 0, 0))
    sh = Image.new("RGBA", out.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([40, 52, 40 + fw, 52 + fh], radius=26, fill=(0, 0, 0, 150 if T["dark"] else 70))
    out = Image.alpha_composite(out, sh.filter(ImageFilter.GaussianBlur(22)))
    d = ImageDraw.Draw(out)
    chrome = "#2A2D36" if T["dark"] else "#E5E7EB"
    d.rounded_rectangle([40, 40, 40 + fw, 40 + fh], radius=24, fill=chrome)
    for i, c in enumerate(("#FF5F57", "#FEBC2E", "#28C840")):
        d.ellipse([70 + i * 34, 40 + bar // 2 - 9, 88 + i * 34, 40 + bar // 2 + 9], fill=c)
    out.paste(s.convert("RGB"), (44, 40 + bar))
    return out, (fw, fh)


def render_text(sc, idx, total, out, seed=""):
    img = background(seed + str(idx))
    d = ImageDraw.Draw(img)
    brand(d, idx, total)
    rows = []  # (text, font, color, gap_after)
    for ln in sc["text"]:
        if ln.startswith("! "):
            f, c, s = font(fpath("fb"), 92), T["a2"], ln[2:]
        elif ln.startswith("> "):
            f, c, s = font(fpath("fb"), 110), T["a1"], ln[2:]
        else:
            f, c, s = font(fpath("fb") if not ln.startswith('"') else fpath("fr"), 64), T["fg"], ln
        tw = TEXT_W_CLIP if sc["clip"] and TEXT_W_CLIP else W - 2 * MARGIN
        for part in wrap(d, s, f, tw):
            rows.append((part, f, c, int(f.size * 0.35)))
        rows[-1] = rows[-1][:3] + (int(f.size * 0.8),)
    total_h = sum(r[1].size + r[3] for r in rows)
    y = SAFE_TOP + 40 if sc["clip"] else SAFE_TOP + max(0, (SAFE_BOTTOM - SAFE_TOP - total_h) // 2)
    tw = TEXT_W_CLIP if sc["clip"] and TEXT_W_CLIP else None
    for text, f, c, gap in rows:
        d.text((text_x(d, text, f, tw), y), text, font=f, fill=c)
        y += f.size + gap
    if sc["clip"] and is_image(sc["clip"]):
        win, (fw, fh) = window(Image.open(CLIP_DIR / sc["clip"]), CLIP_W, CLIP_H)
        x = (CLIP_X + (CLIP_W - fw) // 2) if CLIP_X else (W - fw) // 2
        top = max(CLIP_Y, y + 10)              # không đè lên chữ
        if fh > CLIP_H + CLIP_Y - top:
            win, (fw, fh) = window(Image.open(CLIP_DIR / sc["clip"]), CLIP_W, CLIP_H + CLIP_Y - top)
            x = (CLIP_X + (CLIP_W - fw) // 2) if CLIP_X else (W - fw) // 2
        img.paste(win, (x - 40, top + (CLIP_H + CLIP_Y - top - fh) // 2 - 40), win)
    img.save(out)


def render_prompt(sc, idx, total, out, seed=""):
    img = background(seed + str(idx))
    d = ImageDraw.Draw(img)
    brand(d, idx, total)
    lf = font(fpath("fb"), 52)
    label = LABELS[LANG["code"]]["prompt"]
    d.text((text_x(d, label, lf), SAFE_TOP + 20), label, font=lf, fill=T["a2"])
    f = font(fpath("fr"), 50)
    pad = 50
    lines = []
    for para in sc["prompt"].split("\n"):
        lines += wrap(d, para, f, W - 2 * MARGIN - 2 * pad)
    box_h = len(lines) * 68 + 2 * pad
    top = SAFE_TOP + 120
    d.rounded_rectangle([MARGIN + 10, top + 14, W - MARGIN + 10, top + box_h + 14], radius=28, fill=T["bg2"])
    d.rounded_rectangle([MARGIN, top, W - MARGIN, top + box_h], radius=28, fill=T["box"], outline=T["a1"], width=4)
    y = top + pad
    for ln in lines:
        d.text((MARGIN + pad, y), ln, font=f, fill=T["boxfg"])
        y += 68
    img.save(out)


def is_image(name):
    return Path(name).suffix.lower() in (".png", ".jpg", ".jpeg", ".webp")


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
    """Đọc mọi dòng ĐỌC: bằng giọng nhân bản trong 1 lần nạp mô hình → [(wav, giây)].
    Tệp cNN.wav đã có sẵn (phiên trước bị ngắt), đọc được và đúng lời → giữ lại, không tạo lại."""
    jobs_all = [{"text": sc["voice"], "out": str(work / f"c{i:02d}.wav")}
                for i, sc in enumerate(scenes) if sc["voice"]]

    def valid(p):
        try:
            with wave.open(p) as w:
                return w.getnframes() / w.getframerate() > 0.3
        except Exception:
            return False

    # cNN.txt ghi lời của cNN.wav: kịch bản đổi lời thì giọng cũ không được dùng lại
    def fresh(j):
        note = Path(j["out"]).with_suffix(".txt")
        return note.exists() and note.read_text(encoding="utf-8") == j["text"] and valid(j["out"])

    jobs = [j for j in jobs_all if not fresh(j)]
    for j in jobs:
        Path(j["out"]).unlink(missing_ok=True)
        Path(j["out"]).with_suffix(".txt").write_text(j["text"], encoding="utf-8")
    if jobs:
        jp = work / "clone_jobs.json"
        jp.write_text(json.dumps(jobs, ensure_ascii=False), encoding="utf-8")
        py, tool = ((EN_TTS_PY, "tools/clone_tts_en.py") if LANG["code"] == "en" else (TTS_PY, "tools/clone_tts.py"))
        subprocess.run([str(py), str(ROOT / tool), str(CLONE_REF), str(jp)],
                       check=True, capture_output=True, env={**os.environ, "PYTHONUTF8": "1"})
    out = []
    for j in jobs_all:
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


MOTIONS = (  # máy quay chậm trên ảnh tĩnh: đẩy vào / kéo ra / lia ngang — đỡ cảm giác "slide"
    ("1+0.045*on/{n}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"),
    ("1.045-0.045*on/{n}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"),
    ("1.04", "(iw-iw/zoom)*on/{n}", "ih/2-(ih/zoom/2)"),
)


def scene_video(png, wav, dur, out, clip=None, motion=0):
    if clip and not is_image(clip):
        args = ["-loop", "1", "-i", png, "-stream_loop", "-1", "-i", CLIP_DIR / clip, "-i", wav]
        ox = f"{CLIP_X}+({CLIP_W}-w)/2" if CLIP_X else "(W-w)/2"
        fc = (f"[1:v]scale={CLIP_W}:{CLIP_H}:force_original_aspect_ratio=decrease,setsar=1,fps=30[c];"
              f"[0:v][c]overlay={ox}:{CLIP_Y}+({CLIP_H}-h)/2,format=yuv420p[v]")
        args += ["-filter_complex", fc, "-map", "[v]", "-map", "2:a"]
    else:
        n = max(int(dur * 30), 1)
        z, x, y = (e.format(n=n) for e in MOTIONS[motion % len(MOTIONS)])
        vf = (f"scale={W * 2}:{H * 2},zoompan=z='{z}':x='{x}':y='{y}':d={n}:s={W}x{H}:fps=30,"
              "format=yuv420p")
        args = ["-i", png, "-i", wav, "-filter_complex", f"[0:v]{vf}[v]", "-map", "[v]", "-map", "1:a"]
    ff(*args, "-af", "apad", "-t", f"{dur:.2f}", "-r", "30", "-c:v", "libx264", "-preset", "veryfast",
       "-c:a", "aac", "-ar", "44100", "-ac", "2", out)


def use_long():
    """Bố cục ngang 16:9 cho video dài."""
    global W, H, MARGIN, SAFE_TOP, SAFE_BOTTOM, CLIP_W, CLIP_H, CLIP_Y, CLIP_X, TEXT_W_CLIP
    W, H, MARGIN, SAFE_TOP, SAFE_BOTTOM = 1920, 1080, 140, 230, 1000
    CLIP_X, CLIP_W, CLIP_H, CLIP_Y, TEXT_W_CLIP = 760, 1060, 700, 260, 560


def render_thumb_anim(meta, theme, work, out):
    """Ảnh bìa robot + kết quả: `thumb: DÒNG 1 | DÒNG 2`, `thumb_hoi:`, `thumb_dap:` (câu trả lời THẬT, ngắn)."""
    th = dict(THEMES[theme])
    th["font"] = FAMILY.get(Path(th["fr"]).stem, "Arial")
    pf = work / "thumb.json"
    pf.write_text(json.dumps({"theme": th, "lines": [x.strip() for x in meta.get("thumb", meta["title"]).split("|")][:3],
                              "ask": meta.get("thumb_hoi", ""), "reply": meta.get("thumb_dap", "")}, ensure_ascii=False), encoding="utf-8")
    r = subprocess.run([shutil.which("node"), str(REMOTION_CLI), "still", "src/index.jsx", "Thumb", str(out), "--frame=0",
                        f"--props={pf}", "--log=error"], cwd=REMOTION_DIR)
    if r.returncode:
        sys.exit("DỪNG: dựng ảnh bìa lỗi")


def render_thumb(meta, out):
    global W, H
    W0, H0 = W, H
    W, H = 1280, 720
    img = background(meta.get("title", ""))
    W, H = W0, H0
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 1280, 16], fill=T["a1"])
    f = font(fpath("fb"), 96)
    lines = wrap(d, meta.get("thumb", meta["title"]).upper(), f, 1280 - 160)[:3]
    y = (720 - len(lines) * 115) // 2
    for i, ln in enumerate(lines):
        d.text((80, y + i * 115), ln, font=f, fill=T["a2"] if i == len(lines) - 1 else T["fg"])
    d.text((80, 640), "AI DÙNG NGAY", font=font(fpath("fb"), 40), fill=T["a1"])
    img.save(out)


REMOTION_DIR = ROOT / "tools/remotion"
REMOTION_CLI = REMOTION_DIR / "node_modules/@remotion/cli/remotion-cli.js"
FAMILY = {"arial": "Arial", "cambria": "Cambria", "segoeui": "Segoe UI", "verdana": "Verdana",
          "calibri": "Calibri", "tahoma": "Tahoma"}
ANIM = {"dem": "up", "giay": "left", "neon": "scale", "chanh": "up", "rung": "scale", "sang": "left"}


def use_remotion():
    return os.environ.get("ENGINE", "remotion") != "ffmpeg" and REMOTION_CLI.exists() and shutil.which("node")


def load_replies(name, scenes):
    """`ĐÁP: @thu [n]` → n dòng đầu (mặc định 6) câu trả lời THẬT trong content/tested/<tên>.md (tools/try_prompt.py)."""
    for sc in scenes:
        if sc["reply"] and sc["reply"][0].startswith("@thu"):
            f = ROOT / "content/tested" / f"{name}.md"
            if not f.exists():
                sys.exit(f"DỪNG: chưa thử câu lệnh — chạy tools/try_prompt.py cho {name} trước (ĐÁP: @thu)")
            n = int((sc["reply"][0][4:].strip() or "6"))
            ans = f.read_text(encoding="utf-8").split("## Đáp", 1)[-1]
            lines = [re.sub(r"\*\*+|#+|`+", "", x).strip() for x in ans.splitlines()]
            sc["reply"] = [x for x in lines if x][:n]


def render_remotion(name, theme, scenes, timing, work, music, out, long, anim=False):
    """Dựng bằng Remotion: chữ bay vào, gõ câu lệnh, phụ đề chạy theo lời, cửa sổ trình duyệt động."""
    pub = work / "pub"
    if pub.exists():
        shutil.rmtree(pub)
    pub.mkdir()
    items = []
    borrowed = {} if long or anim else borrow_clips(scenes)
    for i, (sc, (wav, dur, speech)) in enumerate(zip(scenes, timing)):
        audio = ""
        if sc["voice"] and wav and Path(wav).exists():
            audio = f"a{i:02d}{Path(wav).suffix}"
            shutil.copy(wav, pub / audio)
        clip = sc["clip"] or borrowed.get(i, "")
        if clip:
            shutil.copy(CLIP_DIR / clip, pub / clip)
        live = {}                           # Shorts, cảnh giữa bài: chữ theo lời + ảnh đổi góc nhìn
        if anim:
            live = {"icons": sc["icons"], "ask": sc["ask"], "reply": sc["reply"], "chapter": sc["chapter"]}
        elif not long and 0 < i < len(scenes) - 1 and not sc["prompt"]:
            live["lineAt"] = line_times(sc["text"], sc["voice"], speech)
            if clip and is_image(clip):
                with Image.open(CLIP_DIR / clip) as im:
                    live["imgW"], live["imgH"] = im.size
                live["focus"] = sc["focus"]
        items.append({**live, "dur": round(dur, 3), "text": sc["text"], "prompt": sc["prompt"], "clip": clip,
                      "clipIsImage": bool(clip) and is_image(clip), "audio": audio,
                      "voice": sc["voice"], "speech": round(speech, 3), "promptLabel": LABELS[LANG["code"]]["prompt"]})
    mus = ""
    if music:
        mus = "music" + Path(music).suffix
        shutil.copy(MUSIC_DIR / music, pub / mus)
    th = dict(THEMES[theme])
    th["font"] = FAMILY.get(Path(th["fr"]).stem, "Arial")
    props = {"width": W, "height": H, "long": long, "anim": ANIM.get(theme, "up"), "brand": LABELS[LANG["code"]]["brand"],
             "style": "anim" if anim else "", "theme": th, "music": mus or None, "musicVol": MUSIC_VOL, "scenes": items}
    pf = work / "props.json"
    pf.write_text(json.dumps(props, ensure_ascii=False), encoding="utf-8")
    r = subprocess.run([shutil.which("node"), str(REMOTION_CLI), "render", "src/index.jsx", "Video", str(out),
                        f"--props={pf}", f"--public-dir={pub}", "--log=error"], cwd=REMOTION_DIR)
    if r.returncode:
        sys.exit("DỪNG: Remotion dựng lỗi (thử ENGINE=ffmpeg để dùng bộ dựng cũ)")


def build(script_path: Path):
    meta, scenes = parse(script_path.read_text(encoding="utf-8"))
    long = meta.get("format") == "long"
    if long:
        use_long()
    name = script_path.stem
    LANG["code"] = "en" if meta.get("lang") == "en" else "vi"
    anim = meta.get("style") == "anim"
    if anim:
        load_replies(name, scenes)
    if not long and anim:
        h = scenes[0] if scenes else {}
        if not (h.get("text") and (h.get("icons") or h.get("reply") or h.get("clip"))):
            sys.exit("DỪNG: kiểu hoạt hình — cảnh đầu phải có CHỮ (≤ 5 chữ, nêu KẾT QUẢ) + HÌNH: hoặc ĐÁP: "
                     "để khung 0 có hình (CLAUDE.md mục 3 · Hook).")
    elif not long:
        h = scenes[0] if scenes else {}
        if not (h.get("clip") and h.get("text")):
            sys.exit("DỪNG: cảnh đầu (## hook) phải có CHỮ (câu nêu KẾT QUẢ) + CLIP (ảnh kết quả/trước-sau). "
                     "Khung 0 trống hoặc chỉ có chữ → người xem lướt qua (xem CLAUDE.md mục 3 · Hook).")
    theme = pick_theme(name, meta)
    T.clear()
    T.update(THEMES[theme])
    print(f"Theme: {theme}")
    work = ROOT / "output" / name
    work.mkdir(parents=True, exist_ok=True)
    rec = find_recording(name)
    if rec:
        voices = split_recording(rec, sum(1 for s in scenes if s["voice"]), work)
        print(f"Giọng thật: {rec.name}")
    elif CLONE_REF.exists() and (EN_TTS_PY if LANG["code"] == "en" else TTS_PY).exists():
        voices = clone_all(scenes, work)
        print("Giọng nhân bản của anh (AI) → phải gắn nhãn.")
    else:
        voices = None
        print("CẢNH BÁO: chưa có bản thu content/voice/" + name + ".* → dùng giọng AI (phải gắn nhãn).")
    for sc in scenes:
        if sc["clip"] and not (CLIP_DIR / sc["clip"]).exists():
            sys.exit(f"DỪNG: thiếu clip content/clips/{sc['clip']}")
    remo = use_remotion()
    if anim and not remo:
        sys.exit("DỪNG: kiểu hoạt hình (style: anim) chỉ dựng được bằng Remotion")
    print("Bộ dựng:", "Remotion" if remo else "ffmpeg", "· hoạt hình" if anim else "")
    parts, vi, chapters, timing = [], 0, [], []
    for i, sc in enumerate(scenes):
        png, mp4 = work / f"{i:02d}.png", work / f"{i:02d}.mp4"
        wav, dur = work / f"{i:02d}.wav", 0.0
        if sc["voice"]:
            if voices:
                wav, dur = voices[vi]
                vi += 1
                speech, dur = dur, dur + 0.2
            else:
                speech = tts(sc["voice"], wav)
                dur = speech + 0.5
        else:
            speech = 0.0
            if not remo:
                ff("-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", "0.1", wav)
        dur = max(dur, sc["hold"], 1.5)
        if sc["chapter"]:
            chapters.append((round(sum(d for _, d in parts)), sc["chapter"]))
        if not remo:
            (render_prompt if sc["prompt"] else render_text)(sc, i, len(scenes), png, name)
            scene_video(png, wav, dur, mp4, sc["clip"], i)
        parts.append((mp4, dur))
        timing.append((wav, dur, speech))
    final = ROOT / "output" / f"{name}.mp4"
    total = sum(d for _, d in parts)
    music = meta.get("music")
    if remo:
        render_remotion(name, theme, scenes, timing, work, music, final, long, anim)
    else:
        lst = work / "list.txt"
        lst.write_text("".join(f"file '{p.as_posix()}'\n" for p, _ in parts), encoding="utf-8")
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
            "music": music or None, "style": "anim" if anim else "", "theme": theme, "engine": "remotion" if remo else "ffmpeg", "duration": round(total, 1), "long": long, "chapters": chapters,
            "scenes": [round(d, 2) for _, d in parts]}
    if long:
        thumb = final.with_name(f"{name}-thumb.png")
        render_thumb_anim(meta, theme, work, thumb) if anim else render_thumb(meta, thumb)
    final.with_suffix(".json").write_text(json.dumps(info, ensure_ascii=False), encoding="utf-8")
    print(f"{final}  {total:.1f}s  {len(parts)} cảnh  {info}")
    lo, hi = (180, 720) if long else (30, 45)
    if not lo <= total <= hi:
        print(f"CẢNH BÁO: ngoài khung {lo}–{hi} giây")
    print("Tiếp theo: tools/qa_video.py " + str(script_path) + " (bắt buộc trước khi đăng)")
    return final, meta, total


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    build(Path(sys.argv[1]))
