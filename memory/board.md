# Bảng việc của PM

Vòng 26/12 19:1x — 2 sự kiện: pipe_fix bài 95 (cũ, bỏ qua) + pipe_posted bài 95.

- **pipe_fix bài 95**: sự kiện CŨ — đã tự sửa lúc 19:14 (upload.py đổi dấu `< >` thành `[ ]` trong
  mô tả, chạy lại đăng, thành công). Bỏ qua, không dựng lại.
- **pipe_posted bài 95** (Ôn lý thuyết thi bằng lái xe): giao Content làm FB Reel + TikTok, đã CHỜ
  xong (không nền). FB hẹn 07/01/2027 19:00 (cùng giờ YouTube, xác nhận qua Content Library >
  Scheduled). TikTok hẹn 18/01/2027 07:00 (hàng đợi 17/01 đã đủ 2 bài — 96 07:00 + 97 12:00 — nên
  dời sang ngày kế, đúng luật ≤2 bài/ngày cách ≥3h; xác nhận thật qua TikTok Studio). Nhãn AI bật
  cả 2 nền tảng, xác nhận qua find/preview. calendar.md dòng 95 đã cập nhật. Bài 95 xong đủ 3 nền
  tảng (YouTube, FB, TikTok).

Việc dở — ƯU TIÊN lượt sau:
1. Lịch "ý tưởng" còn 98-100 (08/01) — đủ việc cho content_make kế tiếp; bài 99, 100 còn thiếu
   cả kịch bản.
2. Hàng đợi TikTok hiện kín tới 18/01/2027 07:00 (bài 95) — bài kế tiếp cần TikTok thì xếp sau
   mốc này, cách ≥3h, ≤2 bài/ngày. Luôn kiểm lại thật qua TikTok Studio trước khi hẹn (hàng đợi
   hay lệch so với ghi chú do nhiều bài hẹn cùng lúc).
3. Instagram 0 bài (bug Off khi Schedule, lặp lại mọi bài gần đây) — không gấp, đã báo anh nhiều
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
7. upload.py mô tả có dấu `< >` (vd. câu lệnh mẫu `<câu hỏi>`) → YouTube API trả lỗi 400 "invalid
   video description". Đã sửa upload.py tự đổi `< >` thành `[ ]` (commit 29ff987, 26/12). Bài cũ lỗi
   tương tự chỉ cần chạy lại bước đăng, không cần dựng lại.
