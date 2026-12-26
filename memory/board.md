# Bảng việc của PM

Vòng 26/12 19:0x — 1 sự kiện: pipe_posted bài 97.

- **pipe_posted bài 97** (Xoá sáng tạo Paint): giao Content làm phần còn lại (Reel FB + TikTok),
  đã CHỜ xong (không nền). Kết quả xác nhận THẬT qua calendar.md dòng 97 (cả FB + TT đã ghi) và
  progress.md (Content tự ghi 2 bước). FB hẹn 08/01/2027 07:00 (cùng giờ YouTube), IG tự Off khi
  Schedule (bug cũ, không phải lỗi mới). TikTok hẹn 17/01/2027 12:00 (nối sau bài 96 17/01 07:00,
  đúng nhịp 2 bài/ngày cách ≥3h), nhãn AI tạo bật + xác nhận qua find. Bài 97 xong đủ 3 nền tảng.

Việc dở — ƯU TIÊN lượt sau:
1. Bài 95 — kiểm lại `pipeline.py status 95`: lượt trước đang "dựng lại" bản đã sửa ĐÁP ngắn;
   nếu đã XONG/đăng thì cập nhật calendar + giao Content làm FB/TikTok như các bài khác.
2. Lịch "ý tưởng" còn 98-100 (08/01) — đủ việc cho content_make kế tiếp; bài 99, 100 còn thiếu
   cả kịch bản.
3. Hàng đợi TikTok hiện kín tới 17/01/2027 12:00 (bài 97) — bài kế tiếp cần TikTok thì xếp sau
   mốc này, cách ≥3h, ≤2 bài/ngày.
4. Instagram 0 bài (bug Off khi Schedule, lặp lại mọi bài gần đây) — không gấp, đã báo anh nhiều
   lượt, không tự xử lý thêm.

SỰ CỐ QUY TRÌNH (ghi nhớ, gộp):
1. SendMessage resume agent cũ mặc định chạy NỀN → báo cáo giả. Luôn dùng Agent mới + run_in_background:false,
   và LUÔN kiểm progress.md/calendar.md/file/pipeline.py status thật trước khi tin báo cáo của team.
2. Sửa lỗi RENDERER (không phải kịch bản) mà chỉ `pipeline.py add` suông sẽ KHÔNG re-render (mtime kịch bản
   không đổi) — phải `touch` lại kịch bản hoặc xoá mp4/.json cũ trong output/ trước khi add lại.
3. always-on tick có thể bắt cùng 1 sự kiện (hoặc gửi lại sự kiện CŨ đã xử lý) trước khi PM kịp giao tay
   — LUÔN kiểm `pipeline.py status` / progress.md thật trước khi hành động lại, đừng sửa trùng.
4. Budget 26/12 (anh duyệt): 8→20$/5h, 105→200$/tuần — đọc tools/agent.py WINDOW_USD/WEEK_USD, đừng tin số cũ.
5. Gate "lịch sắp hết ý" (calendar < 12 dòng "ý tưởng" chưa bị chặn) ghi đè mức tối thiểu 168h/tuần của
   mkt_trend — ĐÚNG THIẾT KẾ, không phải lỗi lặp.
6. `ĐÁP: @thu N` với nội dung tự nhiên dài (vd. MCQ đủ 4 đáp án) dễ vượt ngưỡng 220 ký tự → renderer tự
   ẩn phụ đề cả cảnh (bài 95, 26/12). Kịch bản quiz/trắc nghiệm `style: anim`: viết tay 1-2 dòng ĐÁP
   ngắn (rút gọn thật từ tested/*.md) thay vì `@thu` kéo nguyên dòng dài; dùng `@thu` thì chỉ n=1 và
   kiểm độ dài trước khi add.
