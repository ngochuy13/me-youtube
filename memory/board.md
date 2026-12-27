# Bảng việc của PM

Vòng 27/12 ~09:16 — pipe_posted bài 103 (và bài 104 tự chạy xong trong lúc xử lý, xử lý luôn
cùng lượt): giao Content hẹn Reel FB (+ Instagram) cho cả 2 bài, đúng giờ YouTube (103: 09/01
19:00, 104: 09/01 21:30). KẾT QUẢ: FB cả 2 bài hẹn giờ THÀNH CÔNG (xác nhận thật qua Content
Library > Scheduled); Instagram vẫn Off (bug cũ, đã biết). TikTok CẢ 2 bài BỊ CHẶN — hàng đợi
tiktokstudio đã kín MAX 30 bài lên lịch (lỗi thật "Bạn chỉ có thể lên lịch đăng tối đa 30 bài"),
đã xác nhận qua find()/network, Hủy bỏ draft an toàn, KHÔNG đăng "Bây giờ" để né luật ≥3h/2
bài-ngày. Đã cập nhật calendar.md dòng 114 (bài 103) + 115 (bài 104) ghi rõ tình trạng. Đã hẹn
timer `check_stats` 28/12 09:46 "kiểm hàng đợi TikTok vơi chưa, hẹn lại cả 2 bài" — lúc đó PM
phải giao CONTENT (không phải marketing) vì đây là việc hẹn giờ đăng, không phải đọc số liệu.

Vòng 27/12 ~09:10 — content_make: giao Content soạn kịch bản bài 103, 104 (Google Tìm kiếm
"Chế độ AI", thay thế Gemini Live đã huỷ). Content tự kiểm THẬT qua Chrome, viết kịch bản,
`pipeline.py add` cả 2 ĐẠT → dây chuyền tự dựng + hẹn giờ YouTube (103: 09/01 19:00
https://youtube.com/shorts/EQnIwGiFYIE, 104: 09/01 21:30 https://youtube.com/shorts/OHbvzU-csnY).

Việc dở — ƯU TIÊN lượt sau:
1. **TikTok hàng đợi đầy MAX 30 bài** — bài 103 + 104 đang chờ. Timer 28/12 09:46 sẽ nhắc kiểm
   lại; PM giao CONTENT kiểm tiktokstudio/content, nếu đã vơi chỗ thì hẹn lại cả 2 bài cùng giờ
   YouTube, giữ luật ≥3h cách nhau/≤2 bài-ngày.
2. **Lịch 0 dòng ý tưởng sẵn sàng sau bài 104** — lượt sau cần mkt_trend tìm ý mới ≥105, ý phải
   tự kiểm chứng được qua Chrome/máy (tránh lặp lỗi Gemini Live).
3. Instagram 0 bài (bug Off khi Schedule) — đã báo anh nhiều lượt, không tự xử lý thêm.
4. `memory/brief.md` ~62 dòng, vượt mức ≤40 — cần dọn gọn (giao riêng lượt sau).

SỰ CỐ QUY TRÌNH (ghi nhớ, gộp):
1. SendMessage resume agent cũ mặc định chạy NỀN → báo cáo giả. Dùng Agent mới + run_in_background:false,
   LUÔN kiểm progress.md/calendar.md/pipeline.py status thật trước khi tin báo cáo của team.
2. Sửa lỗi RENDERER (không phải kịch bản) mà chỉ `pipeline.py add` suông sẽ KHÔNG re-render — phải
   touch lại kịch bản hoặc xoá mp4/.json cũ trong output/ trước khi add lại.
3. always-on tick có thể gửi lại sự kiện CŨ đã xử lý — luôn kiểm trạng thái thật trước khi hành động;
   cũng có thể dây chuyền âm thầm chạy xong 1 bài KHÁC trong lúc đang xử lý sự kiện khác (27/12: bài
   104 tự xong trong lúc xử lý pipe_posted bài 103) — luôn kiểm calendar.md các dòng lân cận trước khi
   kết thúc lượt.
4. Budget 26/12: 8→20$/5h, 105→200$/tuần (tools/agent.py WINDOW_USD/WEEK_USD).
5. `ĐÁP: @thu N` nội dung dài (MCQ) dễ vượt 220 ký tự → renderer ẩn phụ đề cả cảnh (bài 95). Quiz
   `style: anim`: viết tay ĐÁP ngắn, hoặc `@thu` chỉ n=1 + kiểm độ dài.
6. upload.py mô tả có `< >` → lỗi 400; đã fix tự đổi thành `[ ]` (commit 29ff987).
7. TikTok giới hạn hàng đợi MAX 30 bài lên lịch cùng lúc (27/12 phát hiện) — hết chỗ thì PHẢI chờ bài
   cũ đăng thật mới hẹn thêm được, không có cách né khác ngoài "Bây giờ" (cấm, phá nhịp luật đăng).
