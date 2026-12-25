# Bảng việc của PM

Vòng 25/12 14:2x-15:xx — tiếp "chạy hết tốc lực": xử lý pipe_posted 72-74 (FB+TikTok) + content_make
75-83 (kịch bản mới). ĐÃ XÁC NHẬN QUA calendar.md/`pipeline.py status` THẬT:
- Bài 72, 73, 74: XONG cả 3 nền tảng — YouTube (đã hẹn 02/01 07:00/12:00/19:00), FB hẹn cùng giờ, TikTok
  hẹn 08/01 07:00 · 08/01 12:00 · 09/01 07:00 (đúng nhịp ≤2 bài/ngày cách ≥3h, nối sau bài 71 07/01 12:00).
- Bài 75, 76, 78, 79, 80: XONG đăng YouTube (dây chuyền tự dựng/nghiệm thu/hẹn giờ) — CÒN THIẾU FB+TikTok.
- Bài 81: đang dựng/nghiệm thu. Bài 82, 83: đã `pipeline.py add` ĐẠT, chờ dây chuyền chạy.
- Bài 77: nghiệm thu bắt lỗi DỰNG THẬT (không phải đọc sai) — chữ "ỉ" trong "không chỉ" mất dấu hỏi khi
  hiện trong bong bóng ĐÁP cỡ nhỏ (small=true, theme chanh/Verdana, fontSize 38/weight 600). PM đã xác
  nhận bằng mắt qua ảnh QA, đổi `theme: chanh` → `giay` (Cambria) rồi `pipeline.py add` lại — đang chờ
  kết quả. CHƯA RÕ lỗi do riêng font Verdana hay do Chromium/Remotion cắt dấu hook-above ở cỡ chữ nhỏ nói
  chung — nếu bài 77 (giay) vẫn mất dấu thì là lỗi rộng hơn, cần báo anh sửa `Video.jsx` (Bubble/Reply).

Việc dở — ƯU TIÊN lượt sau:
1. pipe_posted sẽ đến cho bài 75, 76, 78, 79, 80 (và 81-83 khi xong) → giao Content làm FB Reel (hẹn cùng
   giờ YouTube) + TikTok (tiếp nhịp sau bài 74 09/01 07:00, kiểm hàng đợi thật qua TikTok Studio).
2. Theo dõi bài 77: `pipeline.py status 77` — nếu lại "CHỜ SỬA KỊCH BẢN" vì mất dấu "ỉ" dù đã đổi theme
   thì đây là lỗi renderer rộng (không phải lỗi script/font riêng) → báo anh, không tự đoán sửa thêm.
3. Lịch 72-83 đã dùng hết (không còn "ý tưởng" sau bài 83) → lượt sau cần giao Marketing thêm ý mới.
4. Bài 81-83 còn đang chạy nền trong dây chuyền lúc kết thúc lượt này — không phải lỗi, chỉ cần
   `pipeline.py status` lượt sau để xem kết quả, không add lại.

--- lịch sử ---
Vòng 25/12 13:2x-14:2x — Marketing thêm 12 ý 72-83; Content làm trọn 70/71 (3 nền tảng) + viết mới 72-74.
Vòng 25/12 09:0x-09:3x — dọn pipe_posted 63-66 + content_make 68-69 + 2 pipe_fix (AI cộng sai, hook sai số).
Vòng 25/12 08:2x-09:0x — dọn hàng đợi tồn 24/12 + bài 63 giảm cân bị chặn → thay ý + content_make 63-67.
Vòng 24/12 21:2x — pipe_posted 57+59 xong 3 nền tảng; dây chuyền tự chạy 58,60-71 qua nhiều pipe_fix.
SỰ CỐ QUY TRÌNH (ghi nhớ): SendMessage resume agent cũ mặc định chạy NỀN — nếu PM kết thúc lượt ngay thì
nhận báo cáo giả. Luôn dùng Agent mới + run_in_background:false, và LUÔN kiểm progress.md/calendar.md/file
thật trước khi tin báo cáo của team.
