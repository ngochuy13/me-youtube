# Bảng việc của PM

Vòng 31/12 21:52 — sự kiện `content_optimize` BỊ BỎ QUA lần nữa (giống hệt vòng 29/12 14:25 bên dưới):
chỉ thị "sửa mở đầu" vẫn là chỉ thị TỪ TRƯỚC quyết định ĐÓNG KÊNH (27/12 chiều), CLAUDE.md mới nhất
vẫn ghi đè ("không làm bài mới, không sửa mở đầu, bỏ mốc 31/01"). Không có gì thay đổi từ vòng 29/12
nên không giao team Content, không mở docs/scout/report.md.

Vòng 31/12 21:51 — sự kiện `mkt_report` (sau lỗi OAuth 2 lần 19:33/21:36, anh đăng nhập lại 21:50) BỊ
BỎ QUA: số liệu script đã gom 0 token lúc 19:33 (brief.md mục Số liệu/Bài thắng) — kết luận GIỐNG HỆT
vòng 29/12 đã xử lý (bài 53 thắng 4 like/506v, bài 16/41 đã có loạt đủ). Kênh vẫn ĐÓNG (27/12 chiều)
nên không thêm loạt bài 53 — giữ nguyên quyết định vòng 29/12 bên dưới. Không giao agent Marketing vì
không có gì mới để phân tích (tốn token vô ích).

Vòng 29/12 14:25 — sự kiện `content_optimize` (giao "sửa chất lượng mở đầu") BỊ BỎ QUA: đây là chỉ thị
từ TRƯỚC quyết định ĐÓNG KÊNH (27/12 chiều), đã bị CLAUDE.md mới nhất ghi đè ("Không làm bài mới,
không sửa mở đầu; mốc 31/01 bỏ"). Không giao team Content, không mở docs/scout/report.md.

Vòng 29/12 13:58 — anh bấm BẬT LẠI agent (dừng từ 27/12 13:15) + tự bấm "chạy ngay" cho mkt_trend.
Kênh vẫn ở trạng thái ĐÓNG KÊNH (quyết 27/12 chiều) — không làm bài mới trừ khi anh bảo thẳng.
Xử lý 3 việc tồn: (1) mkt_trend — giao Marketing nghiên cứu xu hướng (chỉ research, không viết
kịch bản/không pipeline.py). KẾT QUẢ: cả 3 ứng viên trend.md đều loại (Mac-only, gắn phần cứng
ô tô không tự kiểm qua Chrome được, hoặc quá chung chung) → không thêm dòng ý tưởng vào
calendar.md, chỉ cập nhật docs/research.md + brief.md. (2) check_stats — giao Content kiểm hàng
đợi TikTok (timer hẹn từ 27/12 cho bài 103+104). KẾT QUẢ: hàng đợi đã vơi, hẹn TikTok THÀNH CÔNG
cho cả 2 bài đúng giờ YouTube/FB (103: 09/01 19:00, 104: 09/01 21:30), nhãn AI xác nhận bật qua
find(), xác nhận thật qua tiktokstudio/content?tab=scheduled. calendar.md dòng 114+115 cập nhật
đủ cả 3 nền tảng — bài 103/104 KHÔNG còn việc dở. (3) mkt_report — số liệu đã gom sẵn 0 token
(docs/scout/report.md + brief.md mục Số liệu/Bài thắng, script 29/12 14:22): THẮNG = bài 53
(4 like/509v), 16 (4 like/673v), 41 (3 like/607v). Kiểm calendar.md: 16 và 41 đã có loạt (bài
52, 27, 95, 96) — đủ. **Bài 53 CHƯA có loạt** (0 dòng khớp "bài 53" trong calendar.md, đã treo
từ brief 26/12) nhưng KHÔNG thêm — kênh đang ĐÓNG, việc "thêm ý tưởng/viết kịch bản" bị chặn bởi
quyết định 27/12 chiều, ưu tiên cao hơn luật "thắng → làm loạt" của mkt_report. KHÔNG chạy
`scout.py checked 53` (để script còn nhắc lại khi kênh mở lại, tránh quên).

Việc dở — ƯU TIÊN lượt sau:
1. **Kênh vẫn ĐÓNG** — không tự ý coi việc anh bật lại agent hôm nay là mở lại kênh. Nếu lượt
   sau có content_make/content_optimize/mkt_trend/mkt_report lại đòi thêm ý tưởng, loạt bài 53,
   hay "sửa mở đầu", tiếp tục giữ nguyên tắc không viết kịch bản mới / không pipeline.py / không
   sửa mở đầu cho tới khi anh nói rõ "mở lại" hoặc giao thẳng 1 bài cụ thể.
2. Instagram 0 bài (bug Off khi Schedule) — đã báo anh nhiều lượt, không tự xử lý thêm.
3. `memory/brief.md` — đã có mục lượt 29/12, canh lại nếu vượt ~40 dòng ở lượt sau.
4. Bài 53 chưa có loạt tiếp theo — làm ngay khi kênh mở lại (khuôn: câu hỏi đời thật → đáp án
   cụ thể, email/tin nhắn, giống bài 53 gốc).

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
