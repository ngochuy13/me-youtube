# Bảng việc của PM

Vòng 26/12 18:3x — sự kiện content_optimize. Brief không chỉ đích danh bài cũ nào cần sửa tiêu
đề/mô tả/nối link (mục 1-3 chỉ là bài học áp dụng cho bài MỚI, không sửa bài đã hẹn giờ) → theo
đúng chỉ dẫn "không có gì đáng sửa thì viết kịch bản bài kế": giao Content viết bài 97 (Paint Xoá
sáng tạo) + add pipeline.

PM tự kiểm `pipeline.py status` (không tin báo cáo Content — sự cố #1): 96 "đang chạy · dựng
video" OK, 97 "chờ chạy · thử câu lệnh" OK, nhưng **95 "CHỜ SỬA KỊCH BẢN · nghiệm thu"** — Content
báo "không kẹt" là SAI. Lỗi: cảnh `ket-qua` dùng `ĐÁP: @thu 3` (3 dòng MCQ đầy đủ, mỗi dòng
~180-220 ký tự) → tổng > 220 ký tự → renderer coi "heavy" (Video.jsx dòng 367-368) → tự ẨN hẳn phụ
đề cảnh đó. PM tự sửa (việc nhỏ, không giao lại Content): bỏ `@thu 3`, viết tay 2 dòng ĐÁP ngắn
(rút gọn thật từ `content/tested/95-*.md`, không bịa) → dưới ngưỡng 220 → phụ đề hiện lại.
`pipeline.py add` lại: SOÁT KỊCH BẢN ĐẠT ($0.025), đã vào lại dây chuyền.

Việc dở — ƯU TIÊN lượt sau:
1. Bài 95/96/97 đang chạy ngầm (0 token) — lượt sau TỰ kiểm `pipeline.py status` cả 3 (không tin
   báo cáo); KẸT thì sửa đúng chỗ báo lỗi (xem sự cố #6 nếu lại là "heavy"/mất phụ đề).
2. Lịch "ý tưởng" còn 98-100 (08/01) — đủ việc cho content_make kế tiếp, chưa cần Marketing tìm ý.
3. Instagram 0 bài, TikTok 0 view toàn bộ — không gấp, đã báo anh nhiều lượt, không tự xử lý thêm.
4. Event #354 cũ (13/12) — ĐÃ SUPERSEDED, bỏ qua.

SỰ CỐ QUY TRÌNH (ghi nhớ, gộp):
1. SendMessage resume agent cũ mặc định chạy NỀN → báo cáo giả. Luôn dùng Agent mới + run_in_background:false,
   và LUÔN kiểm progress.md/calendar.md/file/pipeline.py status thật trước khi tin báo cáo của team.
2. Sửa lỗi RENDERER (không phải kịch bản) mà chỉ `pipeline.py add` suông sẽ KHÔNG re-render (mtime kịch bản
   không đổi) — phải `touch` lại kịch bản hoặc xoá mp4/.json cũ trong output/ trước khi add lại.
3. always-on tick có thể bắt cùng 1 sự kiện trước khi PM kịp giao tay — kiểm progress.md xem phiên nào
   đã thực sự làm trước khi giao lại lần 2.
4. Budget 26/12 (anh duyệt): 8→20$/5h, 105→200$/tuần — đọc tools/agent.py WINDOW_USD/WEEK_USD, đừng tin số cũ.
5. Gate "lịch sắp hết ý" (calendar < 12 dòng "ý tưởng" chưa bị chặn) ghi đè mức tối thiểu 168h/tuần của
   mkt_trend — ĐÚNG THIẾT KẾ, không phải lỗi lặp.
6. `ĐÁP: @thu N` với nội dung tự nhiên dài (vd. MCQ đủ 4 đáp án) dễ vượt ngưỡng 220 ký tự → renderer tự
   ẩn phụ đề cả cảnh (bài 95, 26/12). Kịch bản quiz/trắc nghiệm `style: anim`: viết tay 1-2 dòng ĐÁP
   ngắn (rút gọn thật từ tested/*.md) thay vì `@thu` kéo nguyên dòng dài; dùng `@thu` thì chỉ n=1 và
   kiểm độ dài trước khi add.
