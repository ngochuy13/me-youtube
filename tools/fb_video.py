"""Bản video cho Facebook: công cụ tải tệp của Chrome chỉ nhận < 10 MB.

    .venv\\Scripts\\python tools\\fb_video.py output\\06-tu-cham-diem.mp4
→ in ra đường dẫn dùng để tải lên: tệp gốc nếu < 9,5 MB, không thì bản nén ở output/fb/.
"""
import subprocess
import sys
from pathlib import Path

import imageio_ffmpeg

LIMIT = 9_500_000

src = Path(sys.argv[1]).resolve()
if src.stat().st_size < LIMIT:
    print(src)
    sys.exit()
dst = src.parent / "fb" / src.name
dst.parent.mkdir(exist_ok=True)
for kbps in (1500, 1000, 700):
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-v", "error", "-y", "-i", str(src),
                    "-c:v", "libx264", "-preset", "medium", "-b:v", f"{kbps}k", "-maxrate", f"{kbps * 6 // 5}k",
                    "-bufsize", f"{kbps * 2}k", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(dst)],
                   check=True)
    if dst.stat().st_size < LIMIT:
        print(dst)
        sys.exit()
sys.exit(f"DỪNG: nén xong vẫn ≥ 9,5 MB: {dst}")
