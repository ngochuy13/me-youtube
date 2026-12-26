# Bảng việc của PM

Vòng 27/12 03:01 — mkt_trend: giao Marketing việc Xu hướng. XÁC NHẬN THẬT (`calendar.md` dòng
114-115): lịch chỉ còn 4 dòng "ý tưởng" (37-39 khó nói tạm dừng, 34 chờ số liệu bài 33) đều bị
chặn → thêm bài 103, 104 (09/01 19:00 & 21:30, Gemini Live — camera hỏi bài toán / đồ hỏng; free
mọi gói từ 05/2025, kiểm 1 WebSearch). Đã ghi `docs/research.md` + `memory/brief.md`.
LƯU Ý CONTENT: Gemini Live là tính năng camera điện thoại, không kiểm qua Chrome — phải tự thử
thật bằng điện thoại trước khi viết kịch bản 103/104 (như bài 102).

Vòng 27/12 02:01/01:31 (trước đó) — bài 101, 102 đã xong đủ pipeline + YouTube + FB/IG + TikTok
(TikTok hẹn 20/01 07:00 & 10:00; phát hiện 19/01 thực ra đã kín 2 bài 99+100).

Việc dở — ƯU TIÊN lượt sau:
1. Lịch "ý tưởng" sẵn dùng = 2 (bài 103, 104, nhưng cần tự thử Gemini Live qua điện thoại trước).
   Vẫn cần thêm ý mới nếu 37-39/40/50/34 chưa gỡ chặn.
2. Hàng đợi TikTok kín tới 20/01/2027 10:00 — bài kế xếp sau mốc này, ≥3h cách nhau, ≤2 bài/ngày,
   luôn kiểm thật qua TikTok Studio trước khi hẹn (đừng tin số cũ).
3. Instagram 0 bài (bug Off khi Schedule) — đã báo anh nhiều lượt, không tự xử lý thêm.
4. `memory/brief.md` ~62 dòng, vượt mức ≤40 — cần dọn gọn (giao riêng lượt sau).

SỰ CỐ QUY TRÌNH (ghi nhớ, gộp):
1. SendMessage resume agent cũ mặc định chạy NỀN → báo cáo giả. Dùng Agent mới + run_in_background:false,
   LUÔN kiểm progress.md/calendar.md/pipeline.py status thật trước khi tin báo cáo của team.
2. Sửa lỗi RENDERER (không phải kịch bản) mà chỉ `pipeline.py add` suông sẽ KHÔNG re-render — phải
   touch lại kịch bản hoặc xoá mp4/.json cũ trong output/ trước khi add lại.
3. always-on tick có thể gửi lại sự kiện CŨ đã xử lý — luôn kiểm trạng thái thật trước khi hành động.
4. Budget 26/12: 8→20$/5h, 105→200$/tuần (tools/agent.py WINDOW_USD/WEEK_USD).
5. `ĐÁP: @thu N` nội dung dài (MCQ) dễ vượt 220 ký tự → renderer ẩn phụ đề cả cảnh (bài 95). Quiz
   `style: anim`: viết tay ĐÁP ngắn, hoặc `@thu` chỉ n=1 + kiểm độ dài.
6. upload.py mô tả có `< >` → lỗi 400; đã fix tự đổi thành `[ ]` (commit 29ff987).
