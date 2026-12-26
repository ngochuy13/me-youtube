# Bảng việc của PM

Vòng 26/12 23:49-27/12 00:00 — content_make: bài 100 (Gemini Skills, mẫu biên bản công ty) là ý
tưởng DUY NHẤT còn chưa hẹn giờ phía trước (93-99 đã đủ "đã hẹn giờ"). Content viết kịch bản
`content/scripts/100-mau-bien-ban-cong-ty.md`, `pipeline.py add` nhận (SOÁT ĐẠT $0.044), đang dựng
(`pipeline.py status` xác nhận thật). Content tiện sửa luôn bug số bài 2 chữ số (`p.stem[:2]`) ở
pipeline.py/upload.py/agent.py vì bài 100 là số 3 chữ số đầu tiên — đã rà diff, đổi nhất quán sang
tách theo `-`, không ảnh hưởng bài cũ.

- **Bài 98** (NotebookLM flashcard): YouTube hẹn 08/01/2027 12:00 (G4OzOPn6lxA) · FB hẹn 08/01 12:00
  (IG Off — bug cũ) · TikTok hẹn 18/01/2027 12:00 (nối sau bài 95, đúng nhịp ≥3h/2 bài-ngày).
- **Bài 99** (Nano Banana tách nền ảnh sản phẩm): YouTube hẹn 08/01/2027 19:00 (MuIXhDxy7oo) · FB hẹn
  08/01 19:00 (IG Off) · TikTok hẹn 19/01/2027 07:00 (18/01 đã đủ 2 bài 95+98).

Việc dở — ƯU TIÊN lượt sau:
1. XONG 27/12 00:00: bài 100 đã có kịch bản + vào dây chuyền (đang dựng, status xác nhận thật).
2. Lịch "ý tưởng" sẵn sàng = 0 (chỉ còn 37-39 khó nói + 34, cả 4 đều đang bị chặn) — DƯỚI mức tối
   thiểu 12 dòng. Lượt Marketing/PM kế BẮT BUỘC thêm ý tưởng mới (≥101) vào khung giờ trống kế tiếp,
   trừ khi gỡ được 1 trong các chặn cũ (37-39 khó nói tạm dừng đổi hook, 40 OAuth anh duyệt, 50
   Microsoft anh đăng nhập, 34 chờ số liệu bài 33 ≥2% bấm).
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
