# Bảng việc của PM

Vòng 26/12 14:5x — sự kiện pipe_posted (bài 94, agent ae8e9dd9b). Giao team Content làm nốt Reel FB + TikTok
cho bài 94 (YouTube đã hẹn giờ 07/01/2027 12:00). Kết quả đã XÁC NHẬN THẬT:
- FB Reel: hẹn giờ 07/01/2027 12:00 (Content Library > Scheduled), IG tự tắt khi chọn Schedule (bug cũ).
- TikTok: hẹn giờ 16/01/2027 12:00 (hàng đợi kín tới 16/01 07:00 — bài 93, nối tiếp) — xác nhận qua
  tiktokstudio/content. Nhãn AI tạo đã bật (kiểm 2 lần), bản quyền/nội dung OK.
- content/calendar.md dòng bài 94 đã đúng (dòng 105). Bài 93 cũng đã xong cả FB+TikTok (vòng 14:31).

Việc dở — ƯU TIÊN lượt sau:
1. Instagram vẫn 0 bài dù FB đã hẹn/đăng nhiều (bug auto-share cũ) — chưa gấp, không chặn đăng.
2. TikTok rà lại 2 tuần vẫn 0 view/0 like/0 bình luận toàn bộ (bài cũ) — đã báo anh nhiều lượt, không tự xử lý thêm.
3. Bài 95, 96 (07/01 19:00, 21:30) còn "ý tưởng", chưa viết kịch bản — làm ở vòng content_make kế tiếp.

SỰ CỐ QUY TRÌNH (ghi nhớ, gộp):
1. SendMessage resume agent cũ mặc định chạy NỀN → báo cáo giả. Luôn dùng Agent mới + run_in_background:false,
   và LUÔN kiểm progress.md/calendar.md/file thật trước khi tin báo cáo của team (không chỉ note hay "xong" —
   câu trả lời cuối có chữ "đang chờ/sẽ tiếp tục" là CHƯA xong, phải giao lại ngay trong cùng lượt).
2. Sửa lỗi RENDERER (không phải kịch bản) mà chỉ `pipeline.py add` suông sẽ KHÔNG re-render (mtime kịch bản
   không đổi) — phải `touch` lại kịch bản hoặc xoá mp4/.json cũ trong output/ trước khi add lại.
3. always-on tick có thể bắt cùng 1 sự kiện trước khi PM kịp giao tay — không phải lỗi, chỉ là 2 lượt Agent
   chạy nối tiếp cùng phiên. Kiểm progress.md xem phiên nào đã thực sự làm trước khi giao lại lần 2.
