"""Bản video cho Facebook: công cụ tải tệp của Chrome chỉ nhận < 10 MB.

    .venv\\Scripts\\python tools\\fb_video.py output\\06-tu-cham-diem.mp4
→ in ra đường dẫn dùng để tải lên: tệp gốc nếu < 9,5 MB, không thì bản nén ở output/fb/.
Video dài (> 90 giây): hạ xuống 720p, nén 2 lượt, mức nén tính theo độ dài để vừa giới hạn.
"""
import subprocess
import sys
from pathlib import Path

import imageio_ffmpeg

sys.path.insert(0, str(Path(__file__).resolve().parent))
from render import finished, running  # noqa: E402

LIMIT = 9_500_000

src = Path(sys.argv[1]).resolve()
# 24/12/2026: bài 54 lên FB + TikTok bằng bản cũ vì nén lúc đang dựng lại
script = Path(__file__).resolve().parent.parent / "content/scripts" / f"{src.stem}.md"
if running().get("name") == src.stem:
    sys.exit(f"DỪNG: {src.stem} đang dựng lại. Chờ `render.py wait` báo XONG rồi chạy lại lệnh này.")
if script.exists() and not finished(script, src):
    sys.exit(f"DỪNG: video cũ hơn kịch bản {script.name}. Dựng lại + qa_video.py trước khi đăng.")
if src.stat().st_size < LIMIT:
    print(src)
    sys.exit()
dst = src.parent / "fb" / src.name
dst.parent.mkdir(exist_ok=True)
FF = imageio_ffmpeg.get_ffmpeg_exe()
secs = imageio_ffmpeg.count_frames_and_secs(str(src))[1]
if secs > 90:
    v = int(8_700_000 * 8 / 1000 / secs) - 64  # kb/s cho hình, tiếng 64 kb/s
    if v < 80:
        sys.exit(f"DỪNG: video {secs:.0f}s quá dài để nén dưới 9,5 MB")
    base = [FF, "-v", "error", "-y", "-i", str(src), "-vf", "scale=1280:720:force_original_aspect_ratio=decrease:force_divisible_by=2,fps=24",
            "-c:v", "libx264", "-preset", "medium", "-tune", "animation", "-b:v", f"{v}k", "-passlogfile", str(dst.with_suffix(""))]
    subprocess.run(base + ["-pass", "1", "-an", "-f", "null", "-"], check=True)
    subprocess.run(base + ["-pass", "2", "-c:a", "aac", "-b:a", "64k", "-movflags", "+faststart", str(dst)], check=True)
    for f in dst.parent.glob(f"{dst.stem}-*.log*"):
        f.unlink()
    if dst.stat().st_size < LIMIT:
        print(dst)
        sys.exit()
    sys.exit(f"DỪNG: nén xong vẫn ≥ 9,5 MB: {dst}")
for kbps in (1500, 1000, 700):
    subprocess.run([FF, "-v", "error", "-y", "-i", str(src),
                    "-c:v", "libx264", "-preset", "medium", "-b:v", f"{kbps}k", "-maxrate", f"{kbps * 6 // 5}k",
                    "-bufsize", f"{kbps * 2}k", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(dst)],
                   check=True)
    if dst.stat().st_size < LIMIT:
        print(dst)
        sys.exit()
sys.exit(f"DỪNG: nén xong vẫn ≥ 9,5 MB: {dst}")
