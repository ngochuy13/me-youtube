# Bảng việc của PM

Vòng 25/12 15:0x-15:1x — dọn sự kiện pipe_posted 75,76,78,79,80,81,83 (FB+TikTok) + pipe_fix 77, 82 +
content_make (đã hết việc để viết). ĐÃ XÁC NHẬN QUA calendar.md/`pipeline.py status` THẬT:
- Bài 75, 76, 78, 79, 80, 81, 83: XONG cả 3 nền tảng — FB Reel hẹn cùng giờ YouTube (IG vẫn lỗi cũ "On"
  nhưng không nhận bài), TikTok hẹn tiếp nhịp 2 bài/ngày cách ≥3h sau bài 74 (09/01 12:00 · 10/01 07:00 ·
  10/01 12:00 · 11/01 07:00 · 11/01 12:00 · 12/01 07:00 · 12/01 12:00), đã kiểm nhãn AI qua `find`.
- Bài 77: XONG qua dây chuyền (đổi `theme: chanh` → `giay` sửa lỗi mất dấu "ỉ" trong bong bóng ĐÁP nhỏ).
- Bài 82: SỬA 2 LỖI THẬT trong code dựng (không phải lỗi kịch bản):
  1. `tools/make_video.py:515` `load_replies()` dùng regex `[*#\`]+` xoá MỌI dấu `*` trong câu trả lời
     thật — ăn luôn dấu nhân trong công thức `(7 * 2 - 8) / 1 = 6`. Đổi thành `\*\*+|#+|\`+` (chỉ xoá
     markdown `**`/`#`/backtick, giữ dấu `*` đơn).
  2. `tools/render.py` `step_dung()` dùng `finished()` so mtime kịch bản vs mp4 cũ để quyết định dựng
     lại — sửa CODE dựng không đổi mtime kịch bản nên bị coi "đã dựng xong", dùng lại video cache cũ
     (vẫn còn lỗi) dù đã sửa code. Phải `touch` lại kịch bản trước khi `pipeline.py add` mỗi khi lỗi
     được sửa ở PHÍA CODE (make_video.py/render.py/Video.jsx), không chỉ sửa nội dung kịch bản.
  Đã touch + add lại lần 2, đang chạy dựng video thật với code đã sửa — CHƯA XÁC NHẬN ĐẠT.

Việc dở — ƯU TIÊN lượt sau:
1. `pipeline.py status 82` — nếu vẫn mất dấu "*" dù đã sửa 2 lỗi trên thì KHÔNG tự đoán sửa thêm,
   báo anh (có thể lỗi ở `qa_video.py`/bước nghiệm thu AI đọc nhầm, không phải renderer).
2. Lịch content/calendar.md hết "ý tưởng" sau bài 83 → giao Marketing thêm ý mới trước khi Content hết
   việc để viết.
3. Theo dõi lỗi Instagram auto-share (toggle "On" nhưng @ngochuy13 không nhận bài) — vẫn chưa rõ nguyên
   nhân, nhiều bài đã dính, cần Marketing/PM kiểm cách nối tài khoản trong Meta Business Suite khi rảnh.

--- lịch sử ---
Vòng 25/12 14:2x-15:0x — Content làm trọn 75-83 (9 kịch bản mới), phát hiện lỗi dựng bài 77 (dấu "ỉ").
Vòng 25/12 13:2x-14:2x — Marketing thêm 12 ý 72-83; Content làm trọn 70/71 (3 nền tảng) + viết mới 72-74.
Vòng 25/12 09:0x-09:3x — dọn pipe_posted 63-66 + content_make 68-69 + 2 pipe_fix (AI cộng sai, hook sai số).
Vòng 25/12 08:2x-09:0x — dọn hàng đợi tồn 24/12 + bài 63 giảm cân bị chặn → thay ý + content_make 63-67.
Vòng 24/12 21:2x — pipe_posted 57+59 xong 3 nền tảng; dây chuyền tự chạy 58,60-71 qua nhiều pipe_fix.
SỰ CỐ QUY TRÌNH (ghi nhớ): SendMessage resume agent cũ mặc định chạy NỀN — nếu PM kết thúc lượt ngay thì
nhận báo cáo giả. Luôn dùng Agent mới + run_in_background:false, và LUÔN kiểm progress.md/calendar.md/file
thật trước khi tin báo cáo của team.
SỰ CỐ QUY TRÌNH 2 (ghi nhớ, 25/12): sửa lỗi RENDERER (không phải kịch bản) mà chỉ `pipeline.py add` suông
sẽ KHÔNG re-render — `render.py` coi mp4 cũ "đã dựng xong" vì mtime kịch bản không đổi. Luôn `touch` lại
kịch bản (hoặc xoá mp4/.json cũ trong output/) trước khi add lại khi vừa sửa code dựng.
