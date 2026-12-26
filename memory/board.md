# Bảng việc của PM

Vòng 26/12 18:4x — 2 sự kiện: pipe_fix bài 95 (lần 1/3), pipe_posted bài 96.

- **pipe_fix bài 95**: SỰ KIỆN CŨ/stale — nội dung giống hệt lỗi đã PM tự sửa và add lại ở vòng
  trước (18:46, xem sự cố #6). `pipeline.py status 95` xác nhận thật: "đang chạy · dựng video"
  (KHÔNG còn kẹt ở nghiệm thu) → bỏ qua, không sửa lại, không add lại. Lượt sau tự kiểm status 95
  xem đã XONG/đăng YouTube chưa.
- **pipe_posted bài 96**: giao Content làm phần còn lại (Reel FB + TikTok), đã CHỜ xong (không
  nền). Kết quả xác nhận thật qua calendar.md dòng 96 + lời Content: FB Reel hẹn 07/01/2027 21:30
  (Content Library > Scheduled xác nhận), IG tự Off khi Schedule (bug cũ, không phải lỗi mới).
  TikTok hẹn 17/01/2027 07:00 (hàng đợi đã kín tới 16/01 12:00 — bài 94, nối đúng nhịp 2 bài/ngày
  cách ≥3h), nhãn AI tạo bật + xác nhận qua find + tiktokstudio/content. Xong hoàn toàn.
- Trong lúc xử lý, pipeline tự chạy xong bài 97 (0 token): đã hẹn giờ YouTube 08/01/2027 07:00,
  nghiệm thu đạt ($0.08). Không cần làm gì thêm cho 97.

Việc dở — ƯU TIÊN lượt sau:
1. Bài 95 đang dựng lại (bản đã sửa ĐÁP ngắn) — lượt sau kiểm `pipeline.py status 95`: XONG/đăng
   thì thôi; còn kẹt nghiệm thu thì đọc đúng lỗi MỚI (đừng tưởng là lỗi cũ) rồi mới sửa.
2. Lịch "ý tưởng" còn 98-100 (08/01) — đủ việc cho content_make kế tiếp.
3. Instagram 0 bài (bug Off khi Schedule, lặp lại mọi bài gần đây), TikTok một số bài 0 view —
   không gấp, đã báo anh nhiều lượt, không tự xử lý thêm.
4. Hàng đợi TikTok hiện kín tới 17/01/2027 07:00 (bài 96) — bài kế tiếp cần TikTok thì xếp sau mốc
   này, cách ≥3h, ≤2 bài/ngày.

SỰ CỐ QUY TRÌNH (ghi nhớ, gộp):
1. SendMessage resume agent cũ mặc định chạy NỀN → báo cáo giả. Luôn dùng Agent mới + run_in_background:false,
   và LUÔN kiểm progress.md/calendar.md/file/pipeline.py status thật trước khi tin báo cáo của team.
2. Sửa lỗi RENDERER (không phải kịch bản) mà chỉ `pipeline.py add` suông sẽ KHÔNG re-render (mtime kịch bản
   không đổi) — phải `touch` lại kịch bản hoặc xoá mp4/.json cũ trong output/ trước khi add lại.
3. always-on tick có thể bắt cùng 1 sự kiện (hoặc gửi lại sự kiện CŨ đã xử lý) trước khi PM kịp giao tay
   — LUÔN kiểm `pipeline.py status` / progress.md thật trước khi hành động lại, đừng sửa trùng (vd. 26/12
   18:4x: event pipe_fix bài 95 hoá ra đã được PM xử lý xong ở vòng ngay trước).
4. Budget 26/12 (anh duyệt): 8→20$/5h, 105→200$/tuần — đọc tools/agent.py WINDOW_USD/WEEK_USD, đừng tin số cũ.
5. Gate "lịch sắp hết ý" (calendar < 12 dòng "ý tưởng" chưa bị chặn) ghi đè mức tối thiểu 168h/tuần của
   mkt_trend — ĐÚNG THIẾT KẾ, không phải lỗi lặp.
6. `ĐÁP: @thu N` với nội dung tự nhiên dài (vd. MCQ đủ 4 đáp án) dễ vượt ngưỡng 220 ký tự → renderer tự
   ẩn phụ đề cả cảnh (bài 95, 26/12). Kịch bản quiz/trắc nghiệm `style: anim`: viết tay 1-2 dòng ĐÁP
   ngắn (rút gọn thật từ tested/*.md) thay vì `@thu` kéo nguyên dòng dài; dùng `@thu` thì chỉ n=1 và
   kiểm độ dài trước khi add.
