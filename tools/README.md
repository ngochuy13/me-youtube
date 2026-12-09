# tools/

## Cài 1 lần (Windows, Python 3.10+)

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r tools\requirements.txt
.venv\Scripts\python -m piper_tts.download_voices --download-dir tools\voices vi_VN-vais1000-medium
```

- `imageio-ffmpeg` kèm sẵn ffmpeg, không cần cài riêng.
- Giọng `vi_VN-vais1000-medium` (Piper, chạy trên máy, miễn phí). Thư mục `tools/voices/` không commit.

## Dựng video

```powershell
$env:PYTHONUTF8=1; .venv\Scripts\python tools\make_video.py content\scripts\01-prompt-4-phan.md
```

Ra `output/<tên-kịch-bản>.mp4` (1080×1920, 30 fps) + ảnh/âm từng cảnh trong `output/<tên>/`.
Định dạng kịch bản: xem docstring đầu `make_video.py` hoặc `content/scripts/01-prompt-4-phan.md`.

## Chưa làm
- `upload.py`: xong — xem `playbooks/upload-youtube.md` (anh cần tạo OAuth client + chạy `login`).
- Chèn đoạn quay màn hình thật vào cảnh (hiện mới là cảnh chữ trên nền màu kênh).
- Nhạc nền (YouTube Audio Library, ≈ -20 dB).

## Giọng nhân bản (VieNeu-TTS v3 Turbo, Apache-2.0, chạy CPU)
```powershell
py -3.10 -m venv .venv-tts; .venv-tts\Scripts\python -m pip install vieneu
```
Đặt đoạn 3–8 giây giọng anh ở `content/voice/_ref.wav` → `make_video.py` tự đọc mọi bài bằng giọng đó
(ưu tiên: bản thu riêng của bài > giọng nhân bản > Piper). Vẫn là giọng AI → bật nhãn.
