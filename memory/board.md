# Bảng việc của PM

Vòng 24/12 20:5x — 2 sự kiện hàng đợi: pipe_posted bài 56 + pipe_fix bài 57.
- Bài 56: giao Content hẹn Reel FB 27/12 07:00 (cùng giờ YouTube, IG Off — bug cũ) + TikTok 30/12 19:00
  (30/12 12:00 đã có bài 30, cách ≥3h đúng luật). ĐÃ KIỂM THẬT calendar.md dòng 56 khớp báo cáo. XONG cả
  3 nền tảng.
- Bài 57: PM tự sửa (không giao team, đúng luật pipe_fix) — cảnh ket-qua ĐÁP từng viết "Đúng nội dung ghi
  chú, không bịa thêm" như kết quả đã kiểm chứng trong khi tested: ghi rõ KHÔNG bấm Tạo thật → đổi thành
  "Dự kiến: chia thành từng khung truyện" / "Theo Google: bám đúng nội dung ghi chú". `pipeline.py add`
  lại: soát kịch bản ĐẠT ($0.053), dây chuyền chạy xong luôn trong lượt này → XONG, đã hẹn YouTube 28/12
  07:00 https://youtube.com/shorts/8naBvwGKlYg ($0.36 tổng). ĐÃ KIỂM THẬT calendar.md dòng 57 = "đã hẹn
  giờ". CHƯA làm Reel FB/TikTok bài 57 (không có sự kiện pipe_posted cho bài này trong lượt này) — để
  lượt sau khi sự kiện pipe_posted bài 57 tới, hoặc nếu không tự sinh thì PM chủ động giao Content (như
  từng làm với bài 40).

Bối cảnh chi — hôm nay (24/12) đã tiêu ~$31+ (gấp đôi mức ngày $15, theo progress.md 20:22). Lượt này chỉ
xử lý đúng 2 sự kiện trong hàng đợi, KHÔNG mở thêm content_make/mkt_trend mới, không tự ý làm thêm việc
ngoài 2 sự kiện trên để tiết kiệm token.

Nhịp TikTok hiện tại (để lượt sau tránh trùng): 24/12 kín (20+29), 25/12 kín (16+51), 26/12 kín (22+23),
27/12 kín (19+28), 28/12 kín (54+55), 29/12 kín (50@12:00+40@19:00), 30/12: bài30@12:00 + bài56@19:00
(mới thêm lượt này). 30/12 còn trống các khung khác; 31/12 trở đi trống hoàn toàn.

Việc dở — ƯU TIÊN lượt sau:
1. Bài 57: chưa có Reel FB + TikTok — kiểm xem sự kiện pipe_posted đã tự sinh chưa, chưa có thì PM giao
   Content trực tiếp (mẫu bài 56/40 ở lịch sử dưới).
2. Lịch vẫn có thể thiếu ý tưởng: 37/38/39 loạt "khó nói" tạm dừng (hook yếu), 34 chờ số liệu bài 33 (tỉ
   lệ bấm ≥2% mới làm), khung 25/12 19:00 trên lịch gốc đã có bài 27 lấp.
2b. TikTok bài 54 (28/12 12:00) còn CHỜ ANH quyết xoá/đăng lại bản lỗi cũ — đừng tự xử lý.
3. Rà lại các bài "đã hẹn giờ"/"đã đăng" khác xem có sót FB/TT (việc dở từ phiên bị ngắt giữa chừng không
   phải lúc nào cũng tự sinh lại sự kiện pipe_posted).

--- lịch sử ---
Vòng 24/12 20:2x — Marketing thêm 4 ý tưởng MỚI (56-59, 27-30/12 07:00); Content viết đủ 4 kịch bản
style:anim, add lần 1 bị mã 3 (thiếu chi tiết nhỏ), sửa rồi add lại ĐẠT cả 4; bài 56 hẹn YouTube xong lượt
đó, 57/58/59 lúc đó còn đang chạy dây chuyền.
Vòng 24/12 17:01 — pipe_posted bài 30: Reel FB + TikTok xong cả 3 nền tảng.
Vòng 24/12 ~16:4x — content_make bài 30 (ý tưởng cuối cùng dùng được): viết kịch bản, add ĐẠT lần 2.
Vòng 24/12 ~11:2x — pipe_posted bài 40 lặp lại (đã xử lý trước) → BỎ QUA.
Vòng 24/12 11:1x — pipe_posted bài 50 + phát hiện bài 40 còn sót FB/TT từ phiên trước → xử lý cả 2.
Vòng 22/12 trở về trước: xem lịch sử git (memory/board.md các commit cũ) nếu cần.
SỰ CỐ QUY TRÌNH (ghi nhớ): SendMessage resume agent cũ mặc định chạy NỀN — nếu PM kết thúc lượt ngay thì
nhận báo cáo giả. Luôn dùng Agent mới + run_in_background:false, và LUÔN kiểm progress.md/calendar.md/file
thật trước khi tin báo cáo của team.
