# Bảng việc của PM

Vòng 24/12 11:00-11:08 — pipe_posted (bài 55): giao Content hẹn FB 25/12 12:00 (cùng giờ YT) + TikTok
28/12 19:00 (24–27/12 đã kín 2 bài/ngày; 28/12 12:00 có bài 54 đang chờ anh quyết, không đụng; 19:00
cách ≥3h, đúng nhịp). ĐÃ KIỂM THẬT: calendar.md dòng 55 có đủ 3 link + nhãn AI bật cả FB/TT, progress.md
khớp báo cáo. XONG cả 3 nền tảng. Lưu ý cho lượt sau: bài 50 YouTube đã hẹn 28/12/2026 19:00 (chưa có
FB/TT) — khi xử lý pipe_posted của bài 50, KHÔNG xếp TikTok vào 28/12 19:00 nữa (đã bị bài 55 chiếm),
dùng 29/12 trở đi.

Vòng 24/12 10:46 — xử lý 2 sự kiện pipe_fix (bài 55) + pipe_posted (bài 26):
- Bài 55 bị dây chuyền trả về ở nghiệm thu (phụ đề trống 18.5s cảnh lenh). Tự sửa kịch bản (thêm cụm
  "chỗ nào bạn hay dùng cũng được" vào ĐỌC cảnh lenh để lấp khoảng trống; rút ngắn ĐỌC hook vì soát kịch bản
  lần 1 chặn >2s) rồi `pipeline.py add` lại — SOÁT ĐẠT, dây chuyền chạy xong ngay trong lượt này: đã hẹn giờ
  YouTube 25/12/2026 12:00 (https://youtube.com/shorts/bj0Lr_NzJ-I), nghiệm thu AI sonnet $0.45.
  → Còn thiếu Reel FB + TikTok cho bài 55 (dây chuyền sẽ tự gửi pipe_posted ở lượt sau, lúc đó giao Content).
- Bài 26 (CUỐI NĂM: tổng kết 2026 + 3 mục tiêu 2027, YouTube hẹn 31/12/2026 12:00,
  https://youtube.com/shorts/_oSB48YqpvE) đã lên YouTube từ vòng trước → giao Content (foreground, đã chờ xong)
  hẹn Reel FB 31/12 12:00 (nhãn AI bật, Share to Instagram tự Off khi Schedule — bug cũ quen thuộc) + TikTok
  31/12 12:00 (bài đầu tiên trong ngày, không phạm nhịp 2 bài/ngày — TikTok đã kín lịch tới 28/12 bài 54).
  Đã kiểm calendar.md dòng 26 cập nhật đúng cả 2 cột. XONG.

Việc dở — ƯU TIÊN lượt sau:
1. Theo dõi dây chuyền có gửi pipe_posted cho bài 55 không → khi có, giao Content hẹn Reel FB + TikTok
   25/12 12:00 (kiểm nhịp TikTok: 25/12 12:00 đã có bài 16 TT hẹn cùng giờ — PHẢI đổi giờ TikTok bài 55 sang
   khung khác cùng ngày cách ≥3 tiếng, hoặc ngày gần nhất còn trống, không trùng giờ bài 16).
2. Lịch vẫn có thể thiếu ý tưởng: 37/38/39 loạt khó nói tạm dừng, 40/50 chờ anh duyệt OAuth/đăng nhập,
   34 chờ số liệu bài 33 (video dài), khung 25/12 19:00 còn trống.
3. TikTok bài 54 (28/12 12:00) còn CHỜ ANH quyết xoá/đăng lại bản lỗi — đừng tự xử lý.

--- lịch sử ---
Vòng 24/12 10:23 — content_make bài 55, 26: 2 kịch bản soạn xong, pipeline.py add thành công (SOÁT ĐẠT),
chạy nền; bài 55 sau đó bị trả về ở nghiệm thu (xem trên).
Vòng 24/12 08:08 — content_make bài 54 XONG (YouTube 25/12 07:00, FB 25/12 07:00, TikTok 28/12 12:00).
Vòng 24/12 07:59 — mkt_trend: chọn "Nhập bộ nhớ vào Gemini", thêm bài 54+55 vào calendar.md (55 sau đổi ý).
Vòng 22/12 trở về trước: xem lịch sử git (memory/board.md các commit cũ) nếu cần.
SỰ CỐ QUY TRÌNH (ghi nhớ): SendMessage resume agent cũ mặc định chạy NỀN — nếu PM kết thúc lượt ngay thì
nhận báo cáo giả. Luôn dùng Agent mới + run_in_background:false, và LUÔN kiểm progress.md/calendar.md/file
thật trước khi tin báo cáo của team.
