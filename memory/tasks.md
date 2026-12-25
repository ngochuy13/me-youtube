# Việc dở (agent đọc mỗi lần chạy; xong thì xoá dòng)

- [ ] Chờ anh trả lời việc TikTok bài 05 đăng trùng 2 lần (đã hỏi qua `ask`) — không tự xoá.
- [ ] Viết lại content/plan-tuan-1.md theo lịch mới.
- [ ] Theo dõi cảnh báo 19/12 08:4x: nghi có phiên Claude/agent khác chạy trùng giờ cùng điều khiển Chrome (TikTok Studio báo "người khác đang thao tác" lúc đăng bài 42) — đã kiểm lại không có hậu quả, nhưng cần xem agent.py/Task Scheduler có khởi chạy trùng phiên không.
- [ ] (25/12 15:1x) Bài 82 đang dựng lại lần 2 (sau khi sửa lỗi renderer thật — xem logs/journal.md 25/12 15:1x). Lượt sau: `pipeline.py status 82`, nếu vẫn mất dấu "*" ở công thức thì lỗi KHÔNG phải ở `make_video.py:515` (đã sửa đúng, test tay bằng regex xác nhận giữ được "*") — cần tìm tiếp ở `qa_video.py`/`review_script.py` (có thể bước nghiệm thu AI đọc nhầm, hoặc Remotion cache khác). Đã xác nhận nguyên nhân LẦN 1 (chưa sửa đúng): `render.py` step_dung dùng `finished()` so mtime kịch bản vs mp4 cũ — sửa code renderer không đổi mtime kịch bản nên bị coi "đã dựng xong", dùng lại video cache có lỗi. Sửa bằng cách `touch` lại kịch bản trước khi `pipeline.py add` khi lỗi là do SỬA CODE DỰNG (không phải sửa kịch bản).
- [ ] (25/12 15:1x) Lịch content/calendar.md hết "ý tưởng" sau bài 83 — lượt sau cần giao Marketing thêm ý mới trước khi Content hết việc để làm.
