# Bộ nhớ của agent luôn bật (chỉ mục — đọc đầu mỗi lần chạy)

Theo bài "Building always-on agents": bộ nhớ chỉ giữ cái **không tra lại được**; cái đã có chỗ khác thì ghi con trỏ.

| Loại | Ở đâu |
|---|---|
| Lời dặn của anh (luật, quyền) | `CLAUDE.md` (mục 1, 2, 6) |
| Ghi chú về anh / kênh | `memory/notes.md` |
| Tin đã báo anh (đừng lặp lại) | `memory/sent.md` |
| Việc dở + bước tiếp | `memory/tasks.md` |
| Sổ tiến độ từng bước (tắt máy vẫn còn) | `memory/progress.md` — đọc 15 dòng cuối trước khi làm |
| Lịch bài + trạng thái | `content/calendar.md` (con trỏ, không chép) |
| Số liệu + trend | `docs/research.md` |
| Nhật ký ngày | `logs/journal.md` |
| Hộp thư đến / hẹn giờ / hộp thư đi | `state/agent.db` (máy, không commit) — xem bằng `tools\agent.py status` |
