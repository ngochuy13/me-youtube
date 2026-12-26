# Bảng việc của PM

Vòng 27/12 02:01 — pipe_posted bài 101, 102: giao team Content đăng FB+IG+TikTok (YouTube đã hẹn giờ
sẵn, không mở lại video). ĐÃ XÁC NHẬN THẬT (`calendar.md` dòng 112-113, `progress.md`):
- Bài 101: FB hẹn 09/01/2027 07:00 (nhãn AI bật, IG tự tắt — bug cũ). TikTok hẹn 20/01/2027 07:00.
- Bài 102: FB hẹn 09/01/2027 12:00 (nhãn AI bật, IG tự tắt — bug cũ). TikTok hẹn 20/01/2027 10:00.
- Phát hiện: hàng đợi TikTok 19/01 thực ra đã KÍN bởi 2 bài (99 lúc 07:00, 100 lúc 10:00), không
  phải chỉ bài 100 như board ghi lượt trước — team tự kiểm lại thật qua tiktokstudio/content trước
  khi hẹn, đúng luật "không tin số cũ". Hàng đợi TikTok giờ kín tới 20/01/2027 10:00 (bài 102).

Vòng 27/12 01:31 — content_make: giao team Content soạn kịch bản + đưa vào dây chuyền bài 101, 102
(2 bài "ý tưởng" sớm nhất, dòng 112-113). ĐÃ XÁC NHẬN THẬT (`pipeline.py status`, `calendar.md`):
- Bài 101 (Gemini Skills — giọng email cá nhân): tự thử câu lệnh qua `try_prompt.py`, sửa hook quá dài
  rồi `pipeline.py add` ĐẠT ($0.033). File `content/scripts/101-giong-email-ca-nhan.md`. Trạng thái
  pipeline: đang dựng video.
- Bài 102 (NotebookLM điện thoại): tự thử thật qua Chrome (notebook.google.com, sổ "Bộ Luật Lao Động"),
  không cài được app di động thật trong môi trường này nên dùng web tương đương (ghi rõ trong kịch bản).
  `pipeline.py add` ĐẠT lần đầu ($0.057). File `content/scripts/102-notebooklm-dien-thoai.md`. Trạng thái
  pipeline: chờ chạy (thử câu lệnh).
- Cả 2 đã cập nhật `content/calendar.md` → "kịch bản xong". Không chờ dây chuyền dựng xong (đúng luật).

Vòng 27/12 01:21 — mkt_trend (đã xong trước đó): thêm bài 101, 102 vào lịch (trạng thái lúc đó "ý tưởng").

Việc dở — ƯU TIÊN lượt sau:
1. Lịch "ý tưởng" sẵn sàng giờ = 0 (101, 102 đã sang "kịch bản xong"). Lượt Marketing/PM kế tiếp vẫn
   cần thêm ý tưởng mới (≥103), trừ khi gỡ được chặn cũ (37-39 khó nói tạm dừng đổi hook,
   40 OAuth anh duyệt, 50 Microsoft anh đăng nhập, 34 chờ số liệu bài 33 ≥2% bấm).
2. Hàng đợi TikTok kín tới 20/01/2027 10:00 (bài 102) — bài kế cần TikTok xếp sau mốc này, cách ≥3h,
   ≤2 bài/ngày; luôn kiểm lại thật qua TikTok Studio trước khi hẹn (lượt 27/12 02:01 phát hiện board cũ
   ghi thiếu 1 bài trong ngày 19/01, đừng tin số cũ).
3. Instagram 0 bài (bug Off khi Schedule) — không gấp, đã báo anh nhiều lượt, không tự xử lý thêm.
4. `memory/brief.md` đang 60 dòng, vượt mức ≤40 — Marketing lượt sau nên dọn bớt mục cũ đã xử lý xong
   (vd. "Khán giả hỏi gì" các lượt kiểm cũ) khi tiện, không bắt buộc riêng lượt này.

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
