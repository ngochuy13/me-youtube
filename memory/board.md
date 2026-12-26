# Bảng việc của PM

Vòng 26/12 14:31 — sự kiện pipe_posted (bài 93, phiên fc4fa613 + xác nhận lại a46cd2b89541b3a5d). Giao team
Content làm nốt Reel FB + TikTok cho bài 93 (YouTube đã hẹn giờ 07/01/2027 07:00, không đụng video). Kết quả
đã XÁC NHẬN THẬT (không chỉ tin báo cáo):
- FB Reel: hẹn giờ THÀNH CÔNG 07/01/2027 07:00 (toast + Planner), IG tự tắt khi chọn Schedule (bug cũ đã biết).
- TikTok: hẹn giờ THÀNH CÔNG 16/01/2027 07:00 (hàng đợi TikTok kín tới 15/01 12:00, nối sau bài 91) — kiểm lại
  qua tiktokstudio/content thấy đúng trong danh sách. Nhãn AI tạo đã bật, bản quyền nhạc OK.
- content/calendar.md dòng bài 93 đã đúng, không cần sửa thêm.

SỰ CỐ QUY TRÌNH 4 (ghi nhớ, 26/12): Content báo "xong" + đã sửa calendar.md xong thật, nhưng câu trả lời cuối
lại nói "đang chờ kiểm tra, sẽ tiếp tục sau" — tức là agent tự kết thúc lượt giữa chừng (TikTok mới điền
nháp, CHƯA bấm Lên lịch thật) dù đã viết note như xong. Phải luôn đọc kỹ câu trả lời cuối của team (không
chỉ xem note/calendar đã đổi) — thấy chữ "đang chờ/sẽ tiếp tục" là CHƯA xong, phải giao lại ngay trong cùng
lượt để xác nhận thật, không được coi file đã sửa là bằng chứng đủ.

Việc dở — ƯU TIÊN lượt sau:
1. Instagram vẫn 0 bài dù FB đã hẹn/đăng nhiều (bug auto-share cũ) — chưa gấp, không chặn đăng.
2. TikTok rà lại 2 tuần vẫn 0 view/0 like/0 bình luận toàn bộ (bài cũ) — đã báo anh nhiều lượt, không tự xử lý thêm.
3. Bài 95, 96 (07/01 19:00, 21:30) còn "ý tưởng", chưa viết kịch bản — làm ở vòng content_make kế tiếp.
4. Bài 94 (07/01 12:00): YouTube đã hẹn giờ (https://youtube.com/shorts/UvGYsX6JuIc) nhưng CHƯA làm FB/TikTok
   — sẽ có sự kiện pipe_posted riêng, xử lý giống bài 93 khi tới lượt.

SỰ CỐ QUY TRÌNH (ghi nhớ): SendMessage resume agent cũ mặc định chạy NỀN — nếu PM kết thúc lượt ngay thì
nhận báo cáo giả. Luôn dùng Agent mới + run_in_background:false, và LUÔN kiểm progress.md/calendar.md/file
thật trước khi tin báo cáo của team.
SỰ CỐ QUY TRÌNH 2 (ghi nhớ, 25/12): sửa lỗi RENDERER (không phải kịch bản) mà chỉ `pipeline.py add` suông
sẽ KHÔNG re-render — `render.py` coi mp4 cũ "đã dựng xong" vì mtime kịch bản không đổi. Luôn `touch` lại
kịch bản (hoặc xoá mp4/.json cũ trong output/) trước khi add lại khi vừa sửa code dựng.
SỰ CỐ QUY TRÌNH 3 (ghi nhớ, 26/12): always-on tick có thể bắt cùng 1 sự kiện (vd. mkt_report) trước khi PM
kịp giao tay trong lượt — không phải lỗi, 2 lượt Agent chỉ là chạy nối tiếp trong cùng phiên. Trước khi
giao lại việc lần 2 vì tưởng agent "chạy nền bỏ lượt", luôn kiểm progress.md xem phiên nào đã thực sự làm.
