# tools/

Chưa có gì — agent sẽ viết ở bước ③ và ④ (`docs/prompts.md`):

- `make_video` — kịch bản → video dọc 9:16 (chữ lớn, giọng đọc TV chạy trên máy, nhạc nền nhỏ).
- `upload` — tải lên + hẹn giờ qua YouTube Data API.

Yêu cầu dự kiến: Python 3.11+, `ffmpeg`, một engine TTS tiếng Việt chạy offline (ví dụ Piper với giọng `vi_VN`).
