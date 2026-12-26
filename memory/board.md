# Bảng việc của PM

Vòng 26/12 20:1x-20:3x — 2 sự kiện pipe_posted (bài 98, bài 99 — 99 tự chạy xong dây chuyền
trong lúc xử lý 98, gộp luôn 1 lượt). Cả 2 nay XONG đủ 3 nền tảng, xác nhận thật qua calendar.md
dòng 109-110 (không chỉ tin báo cáo Content).
Vòng 26/12 20:4x — nhận lại sự kiện pipe_posted bài 99 (CŨ, gửi lại) → kiểm calendar.md dòng 110
đã đủ 3 nền tảng từ lượt trước → bỏ qua, không giao lại Content (đúng sự cố #3 bên dưới).

- **Bài 98** (NotebookLM flashcard): YouTube hẹn 08/01/2027 12:00 (G4OzOPn6lxA) · FB hẹn 08/01 12:00
  (IG Off — bug cũ) · TikTok hẹn 18/01/2027 12:00 (nối sau bài 95, đúng nhịp ≥3h/2 bài-ngày).
- **Bài 99** (Nano Banana tách nền ảnh sản phẩm): YouTube hẹn 08/01/2027 19:00 (MuIXhDxy7oo) · FB hẹn
  08/01 19:00 (IG Off) · TikTok hẹn 19/01/2027 07:00 (18/01 đã đủ 2 bài 95+98).

Việc dở — ƯU TIÊN lượt sau:
1. **Bài 100** (Gemini Skills mẫu biên bản họp, 08/01 21:30) — còn "ý tưởng", chưa viết kịch bản.
   Đề tài đã chốt sẵn trong calendar.md dòng 100 + brief, Content viết khi lượt content_make kế tới.
2. Lịch "ý tưởng" sẵn sàng chỉ còn bài 100 — dưới mức tối thiểu 12 dòng, lượt Marketing/PM kế cần
   bù thêm ý tưởng mới (≥101) nếu các chặn cũ (37-39 khó nói, 40 OAuth, 50 Microsoft, 34 chờ số liệu
   bài 33) chưa gỡ.
3. Hàng đợi TikTok kín tới 19/01/2027 07:00 (bài 99) — bài kế cần TikTok xếp sau mốc này, cách ≥3h,
   ≤2 bài/ngày; luôn kiểm lại thật qua TikTok Studio trước khi hẹn (lượt này Content tự kiểm Studio,
   không tin số PM đưa trước — đúng quy trình).
4. Instagram 0 bài (bug Off khi Schedule) — không gấp, đã báo anh nhiều lượt, không tự xử lý thêm.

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
