# Bảng việc của PM

Vòng 27/12 00:16-00:23 — pipe_posted: bài 100 đã lên YouTube (hẹn 08/01/2027 21:30,
https://youtube.com/shorts/VsyiMd5WGV4), Content làm nốt FB+TikTok:
- **Bài 100**: FB Reel hẹn 08/01/2027 21:30 (IG Off — bug cũ) · TikTok hẹn 19/01/2027 10:00 (xác
  nhận thật qua Studio, nối sau bài 99 @19/01 07:00, cách 3h đúng nhịp ≤2 bài/ngày). XONG trọn 3
  nền tảng, đã cập nhật content/calendar.md dòng 100.
- **Bài 98**: YouTube hẹn 08/01/2027 12:00 (G4OzOPn6lxA) · FB hẹn 08/01 12:00 (IG Off) · TikTok hẹn
  18/01/2027 12:00.
- **Bài 99**: YouTube hẹn 08/01/2027 19:00 (MuIXhDxy7oo) · FB hẹn 08/01 19:00 (IG Off) · TikTok hẹn
  19/01/2027 07:00.

Việc dở — ƯU TIÊN lượt sau:
1. Lịch "ý tưởng" sẵn sàng = 0 (chỉ còn 37-39 khó nói + 34, cả 4 đều đang bị chặn) — DƯỚI mức tối
   thiểu 12 dòng. Lượt Marketing/PM kế BẮT BUỘC thêm ý tưởng mới (≥101) vào khung giờ trống kế tiếp,
   trừ khi gỡ được 1 trong các chặn cũ (37-39 khó nói tạm dừng đổi hook, 40 OAuth anh duyệt, 50
   Microsoft anh đăng nhập, 34 chờ số liệu bài 33 ≥2% bấm).
2. Hàng đợi TikTok kín tới 19/01/2027 10:00 (bài 100) — bài kế cần TikTok xếp sau mốc này, cách ≥3h,
   ≤2 bài/ngày; luôn kiểm lại thật qua TikTok Studio trước khi hẹn.
3. Instagram 0 bài (bug Off khi Schedule) — không gấp, đã báo anh nhiều lượt, không tự xử lý thêm.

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
