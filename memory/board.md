# Bảng việc của PM

Vòng 26/12 09:1x — giao mkt_report (Số liệu) cho Marketing. PHÁT HIỆN: always-on tick (phiên 89c04bc2)
đã tự bắt sự kiện này TRƯỚC khi em kịp giao tay → 2 lượt Agent của em chạy nối tiếp trong CÙNG phiên đó
(không phải 2 tiến trình ghi đè nhau; đã kiểm `content/calendar.md` không trùng/hỏng — chỉ 1 dòng 95, 1
dòng 96). KẾT QUẢ THẬT: bài 16, 41 vẫn THẮNG (kiểm chéo YouTube+FB+IG+TikTok, FB mỗi bài +1 like/0 bình
luận, IG/TikTok không có gì mới); 45/04/21/51 (đáng thử lại) không đổi; cả 4 nền tảng vẫn 0 bình luận
khán giả thật cần trả lời. Đã nối loạt đủ 3-4 ý cho khuôn 16 (52, 95) và khuôn 41 (27, 96); đã
`scout.py checked 16 41 45 04 21 51`. KHÔNG đụng bài 85 (đúng yêu cầu). Bảng 84-94 đã xong cả 3 nền
tảng từ vòng trước (xem progress.md).

Việc dở — ƯU TIÊN lượt sau:
1. Instagram vẫn 0 bài dù FB đã hẹn/đăng nhiều (bug auto-share cũ) — chưa gấp, không chặn đăng.
2. TikTok rà lại 2 tuần vẫn 0 view/0 like/0 bình luận toàn bộ — đã báo anh nhiều lượt, không tự xử lý thêm.
3. Chờ anh trả lời việc xoá bản Reel cũ bài 85 (affiliate) — không tự xử lý.
4. Bài 93, 94, 95, 96 còn ở trạng thái "ý tưởng", chưa viết kịch bản — Content viết + add vào pipeline.

SỰ CỐ QUY TRÌNH (ghi nhớ): SendMessage resume agent cũ mặc định chạy NỀN — nếu PM kết thúc lượt ngay thì
nhận báo cáo giả. Luôn dùng Agent mới + run_in_background:false, và LUÔN kiểm progress.md/calendar.md/file
thật trước khi tin báo cáo của team.
SỰ CỐ QUY TRÌNH 2 (ghi nhớ, 25/12): sửa lỗi RENDERER (không phải kịch bản) mà chỉ `pipeline.py add` suông
sẽ KHÔNG re-render — `render.py` coi mp4 cũ "đã dựng xong" vì mtime kịch bản không đổi. Luôn `touch` lại
kịch bản (hoặc xoá mp4/.json cũ trong output/) trước khi add lại khi vừa sửa code dựng.
SỰ CỐ QUY TRÌNH 3 (ghi nhớ, 26/12): always-on tick có thể bắt cùng 1 sự kiện (vd. mkt_report) trước khi PM
kịp giao tay trong lượt — không phải lỗi, 2 lượt Agent chỉ là chạy nối tiếp trong cùng phiên. Trước khi
giao lại việc lần 2 vì tưởng agent "chạy nền bỏ lượt", luôn kiểm progress.md xem phiên nào đã thực sự làm.

Vòng 26/12 14:16 — sự kiện mkt_trend (phiên 092298ac). PM BỎ QUA, không giao Marketing: việc Xu hướng
tuần này đã làm XONG sáng nay (08:59, thêm bài 93/94) rồi nối thêm 95/96 lúc 09:19 — đủ theo luật "tuần 1
lần". Làm lại nghiên cứu (WebSearch + Chrome Studio) ngay bây giờ là trùng việc vừa xong trong ngày, trong
khi 5 giờ qua ngân sách đã vượt mức ($11.3/$8, nhiều việc khác đã tự bỏ qua). Lịch còn 8 dòng "ý tưởng"
(dưới mức 12 nhưng 93-96 còn mới, 37-39 và 34 đang bị chặn có chủ đích) — chưa tới mức khẩn "sắp hết ý"
cần chạy thêm. Đã hẹn `timer add 7d mkt_trend` (đúng nhịp tuần). Không đụng calendar/brief lần này.
