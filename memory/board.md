# Bảng việc của PM

Vòng 26/12 14:20 — sự kiện content_make (phiên df38acd9). PM tự viết kịch bản (không giao Content agent,
việc nhỏ 2 bài) cho bài 93 (NotebookLM "Tổng quan bằng video", style anim, theme dem) và bài 94 (ảnh chân
dung → vẽ linh vật giống mình, trào lưu VN, theme rung) — đây là 2 dòng "ý tưởng" gần nhất phía trước
(07/01/2027 07:00 và 12:00), bài 92 đã "đã hẹn giờ" nên không đụng. Cả 2 đã `pipeline.py add` THÀNH CÔNG:
93 đạt ngay ($0.056); 94 đạt sau khi thêm "Mẹo 94/30" vào câu kết, còn 1 cảnh báo (không chặn) thiếu
HÌNH: phụ ở cảnh `lenh`. Dây chuyền đang tự thử câu lệnh/dựng/kiểm tra/nghiệm thu/hẹn giờ YouTube — KHÔNG
chờ, lượt sau kiểm `pipeline.py status 93`/`94` trước khi làm gì tiếp (đừng add lại nếu đang chạy).

Việc dở — ƯU TIÊN lượt sau:
1. Instagram vẫn 0 bài dù FB đã hẹn/đăng nhiều (bug auto-share cũ) — chưa gấp, không chặn đăng.
2. TikTok rà lại 2 tuần vẫn 0 view/0 like/0 bình luận toàn bộ — đã báo anh nhiều lượt, không tự xử lý thêm.
3. Chờ anh trả lời việc xoá bản Reel cũ bài 85 (affiliate) — ĐÃ XONG 26/12 13:24, anh duyệt, đã xoá bản cũ.
4. Bài 95, 96 (07/01 19:00, 21:30) còn "ý tưởng", chưa viết kịch bản — làm ở vòng content_make kế tiếp
   (93/94 vừa add, không làm quá 2 bài/lượt theo luật giao việc).
5. pipeline.py status 93/94: theo dõi tới "đã hẹn giờ"; KẸT thì đọc lỗi, sửa đúng chỗ, add lại — không
   giao Content agent cho việc sửa nhỏ này.

SỰ CỐ QUY TRÌNH (ghi nhớ): SendMessage resume agent cũ mặc định chạy NỀN — nếu PM kết thúc lượt ngay thì
nhận báo cáo giả. Luôn dùng Agent mới + run_in_background:false, và LUÔN kiểm progress.md/calendar.md/file
thật trước khi tin báo cáo của team.
SỰ CỐ QUY TRÌNH 2 (ghi nhớ, 25/12): sửa lỗi RENDERER (không phải kịch bản) mà chỉ `pipeline.py add` suông
sẽ KHÔNG re-render — `render.py` coi mp4 cũ "đã dựng xong" vì mtime kịch bản không đổi. Luôn `touch` lại
kịch bản (hoặc xoá mp4/.json cũ trong output/) trước khi add lại khi vừa sửa code dựng.
SỰ CỐ QUY TRÌNH 3 (ghi nhớ, 26/12): always-on tick có thể bắt cùng 1 sự kiện (vd. mkt_report) trước khi PM
kịp giao tay trong lượt — không phải lỗi, 2 lượt Agent chỉ là chạy nối tiếp trong cùng phiên. Trước khi
giao lại việc lần 2 vì tưởng agent "chạy nền bỏ lượt", luôn kiểm progress.md xem phiên nào đã thực sự làm.
