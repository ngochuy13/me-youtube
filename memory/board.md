# Bảng việc của PM

Vòng 24/12 21:2x — 2 sự kiện hàng đợi: pipe_posted bài 59 + pipe_fix... (thực ra là pipe_posted bài 57 + 59).
- Bài 57: giao Content hẹn Reel FB 28/12 07:00 (cùng giờ YouTube, IG Off — bug cũ) + TikTok 31/12 07:00
  (28/12 và 30/12 đã kín nhịp TikTok). ĐÃ KIỂM THẬT calendar.md dòng 69 khớp báo cáo. XONG cả 3 nền tảng.
- Bài 59: giao Content hẹn Reel FB 30/12 07:00 (cùng giờ YouTube, IG Off — bug cũ) + TikTok 01/01/2027
  07:00 (31/12 đã đủ 2 bài sau khi xếp bài 57 + 1 bài có sẵn "Tổng kết 2026" 12:00, dời sang ngày kế, vẫn
  giữ ≥3 tiếng, tối đa 2 bài/ngày). ĐÃ KIỂM THẬT calendar.md dòng 71 khớp báo cáo. XONG cả 3 nền tảng.

Nhịp TikTok hiện tại (để lượt sau tránh trùng): 24/12 kín (20+29), 25/12 kín (16+51), 26/12 kín (22+23),
27/12 kín (19+28), 28/12 kín (54+55), 29/12 kín (50@12:00+40@19:00), 30/12 kín (bài30@12:00+bài56@19:00),
31/12 kín (bài57@07:00 + "Tổng kết 2026"@12:00), 01/01/2027: bài59@07:00 (mới thêm lượt này), còn trống
các khung khác; 02/01/2027 trở đi trống hoàn toàn.

Việc dở — ƯU TIÊN lượt sau:
1. Bài 58 (29/12 07:00): dây chuyền báo nghiệm thu CHƯA ĐẠT lúc 21:05 (robot + phụ đề đè chữ "ặn" trong
   "không mặn" ở cảnh ket-qua, scene 6 món Crème brûlée bị che). Trạng thái calendar hiện "video xong" —
   cần kiểm `pipeline.py status` / progress.md xem đã tự sửa & add lại chưa, chưa thì PM tự sửa theo đúng
   luật pipe_fix (không giao team) rồi add lại.
2. Dây chuyền đang "Bật làm liên tục" từ 21:08: bài 58, 60-71 — nhiều bài sẽ tự sinh sự kiện pipe_fix/
   pipe_posted các lượt sau; đọc progress.md trước khi giao lại team để tránh trùng việc.
3. Lịch vẫn có thể thiếu ý tưởng ở các khung xa (kiểm ≥12 dòng "ý tưởng" phía trước khi cần).
2b. TikTok bài 54 (28/12 12:00) còn CHỜ ANH quyết xoá/đăng lại bản lỗi cũ — đừng tự xử lý.

--- lịch sử ---
Vòng 24/12 20:5x — pipe_posted bài 56 xong 3 nền tảng; bài 57 (pipe_fix) PM tự sửa ĐÁP cảnh ket-qua rồi
add lại ĐẠT, hẹn YouTube 28/12 07:00.
Vòng 24/12 20:2x — Marketing thêm 4 ý tưởng MỚI (56-59, 27-30/12 07:00); Content viết đủ 4 kịch bản
style:anim, add lần 1 bị mã 3 (thiếu chi tiết nhỏ), sửa rồi add lại ĐẠT cả 4; bài 56 hẹn YouTube xong lượt
đó, 57/58/59 lúc đó còn đang chạy dây chuyền.
Vòng 24/12 17:01 — pipe_posted bài 30: Reel FB + TikTok xong cả 3 nền tảng.
Vòng 22/12 trở về trước: xem lịch sử git (memory/board.md các commit cũ) nếu cần.
SỰ CỐ QUY TRÌNH (ghi nhớ): SendMessage resume agent cũ mặc định chạy NỀN — nếu PM kết thúc lượt ngay thì
nhận báo cáo giả. Luôn dùng Agent mới + run_in_background:false, và LUÔN kiểm progress.md/calendar.md/file
thật trước khi tin báo cáo của team.
