# Bảng việc của PM

Vòng 26/12 18:1x — sự kiện content_make. Lịch chỉ còn bài 95, 96 (07/01, khuôn thắng 16/41) là
"ý tưởng" gần giờ đăng nhất chưa viết kịch bản (mọi dòng từ nay tới 07/01 12:00 đã "đã hẹn giờ").
Giao team Content viết kịch bản 95 (ôn thi bằng lái, khuôn bài 16) + 96 (chia tiền hoá đơn nhóm,
khuôn bài 41) rồi `pipeline.py add` từng bài, KHÔNG tự dựng/đăng tay. Kết quả ĐÃ XÁC NHẬN THẬT
(không chỉ tin báo cáo — coi board sự cố #1):
- File thật: content/scripts/95-on-thi-bang-lai.md, content/scripts/96-chia-tien-hoa-don-nhom.md.
- `pipeline.py status` (không phải lời báo cáo của Content) xác nhận cả 2 ĐÃ VÀO dây chuyền:
  95 "đang chạy · dựng video", 96 "chờ chạy · thử câu lệnh". progress.md khớp log add $0.061/$0.027.
- Content ghi chú: try_prompt.py (Qwen3 8B local) tính sai phép chia tiền phức tạp cho bài 96 lúc đầu
  (cộng nhầm phí dịch vụ) → đã đơn giản hoá đề bài tới khi tổng khớp mới điền ĐÁP — đúng luật
  "câu trả lời thật, không bịa".

Việc dở — ƯU TIÊN lượt sau:
1. Bài 95, 96 đang chạy ngầm trong dây chuyền (code, không tốn token) — lượt sau kiểm
   `pipeline.py status 95` / `status 96`, nếu XONG thì không cần làm gì (code tự hẹn YouTube);
   nếu KẸT thì giao Content sửa đúng chỗ báo lỗi.
2. Lịch "ý tưởng" sẵn sàng sau khi dùng 95/96: còn 97-100 (08/01) — đủ việc cho content_make kế tiếp,
   KHÔNG cần Marketing tìm thêm ý ngay (đã có ≥4 dòng dự phòng).
3. Instagram vẫn 0 bài, TikTok 0 view toàn bộ — không gấp, đã báo anh nhiều lượt, không tự xử lý thêm.
4. Event #354 cũ (13/12) — ĐÃ SUPERSEDED, bỏ qua không xử lý lại.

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
