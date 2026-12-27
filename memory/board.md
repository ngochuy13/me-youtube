# Bảng việc của PM

Vòng 27/12 ~09:10 — content_make: giao Content soạn kịch bản bài 103, 104 (2 bài "ý tưởng" duy
nhất, giờ đăng gần nhất phía trước, không bị chặn). Content tự kiểm THẬT qua Chrome (Google "Chế
độ AI", 2 câu hỏi thật khác góc nhau) lấy ĐÁP đúng, viết `content/scripts/103-chedo-ai-len-ke-
hoach.md` + `104-chedo-ai-so-sanh-mua-gi.md`, cập nhật calendar dòng 114-115 → "kịch bản xong",
`pipeline.py add` cả 2 ĐẠT (103 $0.063, 104 $0.052 sau 1 lần sửa câu hỏi kết theo soát Haiku).
Đã KIỂM LẠI thật: calendar khớp, 2 file tồn tại, `pipeline.py status` xác nhận 103 "đang chạy ·
dựng video", 104 "chờ chạy · thử câu lệnh" — không phải báo cáo giả. Không cần chờ, dây chuyền tự
báo khi xong/kẹt.

Vòng 27/12 ~03:30 — mkt_trend: giao Marketing tìm ý thay thế cho 103/104 (Gemini Live bị huỷ).
KẾT QUẢ: Marketing đổi 103/104 sang **Google Tìm kiếm "Chế độ AI"** (103: câu hỏi dài lên kế
hoạch; 104: so sánh 2 lựa chọn mua sắm) — đã tự kiểm THẬT qua Chrome (google.com tài khoản VN,
gõ 2 câu hỏi thật, ra "Câu trả lời của Chế độ AI" tiếng Việt, free, không đòi nâng cấp). Đã sửa
`content/calendar.md` dòng 114-115 + `memory/brief.md` mục Xu hướng. Xác nhận thật qua file.
**Lịch 103/104 nay sẵn sàng viết kịch bản** (Content cần tự đọc lại câu trả lời bằng
`get_page_text` trước khi chốt ĐÁP:, Marketing chưa chốt nội dung câu trả lời dùng trong video).

Vòng 27/12 03:06 — content_make: Content kiểm gemini.google.com qua Chrome — web chỉ có "Nhập
bằng giọng nói" (STT), KHÔNG có chế độ Live/camera như app điện thoại → không kiểm chứng được,
DỪNG đúng luật, không viết kịch bản 103/104 cũ (đã thay thế, xem trên).

Vòng 27/12 02:01/01:31 (trước đó) — bài 101, 102 đã xong đủ pipeline + YouTube + FB/IG + TikTok
(TikTok hẹn 20/01 07:00 & 10:00; phát hiện 19/01 thực ra đã kín 2 bài 99+100).

Việc dở — ƯU TIÊN lượt sau:
1. **Lịch 0 dòng ý tưởng sẵn sàng** — mkt_trend hẹn lại 1h nữa tìm ý thay thế cho khung 09/01
   19:00 & 21:30; 37-39/40/50/34 vẫn bị chặn như cũ. Ý mới PHẢI kiểm chứng được qua Chrome/máy,
   tránh lặp lỗi Gemini Live (tính năng chỉ có trên app điện thoại).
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
