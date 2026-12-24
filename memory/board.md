# Bảng việc của PM

Vòng 24/12 ~11:2x (lần 2) — sự kiện content_make (bài 55, 26) lặp lại: calendar.md + pipeline.py status
xác nhận cả 2 bài đã XONG cả 3 nền tảng từ phiên trước (bài 55: YT 25/12 12:00 / FB 25/12 12:00 / TT
28/12 19:00; bài 26: YT 31/12 12:00 / FB 31/12 12:00 / TT 31/12 12:00) → BỎ QUA, không giao team.
Ứng viên kế tiếp khi có content_make mới: bài 30 (ý tưởng, ngày cũ 15/12 đã qua, cần dời khung trống gần
nhất); bài 37-39 và 34 vẫn giữ trạng thái chờ theo ghi chú cũ, không tự mở lại.

Vòng 24/12 ~11:2x — sự kiện pipe_posted bài 40 lặp lại (đã xử lý xong ở vòng trước): đối chiếu
calendar.md dòng 40 khớp đủ 3 nền tảng (YT 26/12 12:00, FB 26/12 12:00, TT 29/12 19:00) → BỎ QUA, không
giao team, không có việc mới trong vòng này.

Vòng 24/12 11:1x — xử lý sự kiện pipe_posted (bài 50) + phát hiện việc dở sót lại (bài 40, cũng đã lên
YouTube 26/12 12:00 nhưng chưa có FB/TT từ phiên trước):
- Bài 50 (YouTube hẹn 28/12 19:00, https://youtube.com/shorts/nhbk7hrdGbI) → giao Content: Reel FB hẹn
  28/12 19:00 (IG Off — bug cũ), TikTok hẹn 29/12 12:00 (28/12 đã kín: bài 54@12:00 + bài 55@19:00).
  ĐÃ KIỂM THẬT calendar.md dòng 50 khớp báo cáo. XONG cả 3 nền tảng.
- Bài 40 (YouTube hẹn 26/12 12:00, https://youtube.com/shorts/rIAv7qbI_Gk) → giao Content: Reel FB hẹn
  26/12 12:00 (IG Off — bug cũ), TikTok hẹn 29/12 19:00 (26/12 đã kín: bài 22+23; 29/12 12:00 vừa bị bài
  50 chiếm; cách bài 50 7 tiếng, đủ luật ≥3h). ĐÃ KIỂM THẬT calendar.md dòng 40 khớp báo cáo. XONG cả 3
  nền tảng.

Nhịp TikTok hiện tại (để lượt sau tránh trùng): 24/12 kín (bài20+29), 25/12 kín (bài16+51), 26/12 kín
(bài22+23), 27/12 kín (bài19+28), 28/12 kín (bài54+55), 29/12 kín (bài50@12:00 + bài40@19:00). TikTok
30/12 trở đi còn trống hoàn toàn.

Việc dở — ƯU TIÊN lượt sau:
1. Lịch vẫn có thể thiếu ý tưởng: 37/38/39 loạt "khó nói" tạm dừng (hook yếu, xem ghi chú dòng 37-39
   trong calendar.md), 34 chờ số liệu bài 33 (video dài, tỉ lệ bấm ≥2% mới làm), khung 25/12 19:00 còn
   trống trên lịch gốc (đã có bài 27 lấp).
2. TikTok bài 54 (28/12 12:00) còn CHỜ ANH quyết xoá/đăng lại bản lỗi cũ — đừng tự xử lý.
3. Rà lại các bài "đã hẹn giờ"/"đã đăng" khác xem có sót FB/TT như bài 40 vừa phát hiện không (việc dở
   từ phiên bị ngắt giữa chừng không phải lúc nào cũng tự sinh lại sự kiện pipe_posted).

--- lịch sử ---
Vòng 24/12 10:46 — pipe_fix (bài 55) + pipe_posted (bài 26): bài 55 sửa lỗi nghiệm thu (phụ đề trống +
hook dài), add lại SOÁT ĐẠT, hẹn YouTube 25/12 12:00; bài 26 hẹn Reel FB + TikTok 31/12 12:00. Cả 2 đã
kiểm thật khớp calendar.md.
Vòng 24/12 10:23 — content_make bài 55, 26: 2 kịch bản soạn xong, pipeline.py add thành công.
Vòng 24/12 08:08 — content_make bài 54 XONG (YouTube 25/12 07:00, FB 25/12 07:00, TikTok 28/12 12:00).
Vòng 24/12 07:59 — mkt_trend: chọn "Nhập bộ nhớ vào Gemini", thêm bài 54+55 vào calendar.md.
Vòng 22/12 trở về trước: xem lịch sử git (memory/board.md các commit cũ) nếu cần.
SỰ CỐ QUY TRÌNH (ghi nhớ): SendMessage resume agent cũ mặc định chạy NỀN — nếu PM kết thúc lượt ngay thì
nhận báo cáo giả. Luôn dùng Agent mới + run_in_background:false, và LUÔN kiểm progress.md/calendar.md/file
thật trước khi tin báo cáo của team.
