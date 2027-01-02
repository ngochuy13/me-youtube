# Bảng việc của PM

**01/01/2027 — KÊNH MỞ LẠI, LÀM BÀI MỚI NGAY.** Mọi dòng "kênh vẫn ĐÓNG"/"chờ 09/01" đã hết hiệu lực.
Mức chi về lại trước 26/12 ($8/5h, $105/tuần). Tìm + chọn xu hướng do Claude tự WebSearch, Qwen chỉ làm việc đơn giản.

Vòng 02/01 08:31 (pipe_posted bài 108+109): Content đã hẹn Reel FB đúng giờ YouTube (108: 05/01 16:00, 109:
06/01 16:00), xác nhận thật qua Content Library. Cả 2 bài gặp lỗi cũ: Share to Instagram tự tắt khi chọn
Schedule, không bật lại được (đã báo anh nhiều lượt, không tự xử lý thêm). TikTok: kiểm trực tiếp hàng đợi
TikTok Studio — 05/01 và 06/01 đều đã kín 2 bài/ngày (7:00, 12:00) → bỏ qua, không chèn bài thứ 3, đúng luật.
Cả 2 bài 108/109 coi như XONG hết phần được giao (YouTube + FB), chỉ còn TikTok treo chờ hàng đợi giảm.

Việc dở — ƯU TIÊN lượt sau:
1. TikTok bài 105, 106, 108, 109 — hàng đợi TikTok Studio kín tới ~20/01 (kiểm 02/01). Kiểm lại THẬT mỗi
   vài ngày xem đã vơi chưa trước khi hẹn thêm; không chèn vượt trần 2 bài/ngày.
2. Content viết kịch bản bài 110, 111 (tiếp loạt bài 53: còn bao lâu hết thử việc; công ty phá sản còn lấy
   tiền thâm niên không) — tự thử luật lao động thật qua Chrome/Gemini trước khi viết, và đối chiếu đúng
   những gì lệnh/mô tả hứa có đủ cảnh ĐÁP tương ứng (bài học lỗi bài 108: hứa 3 điều khoản phải có đủ 3 cảnh).
   Bài 107 (AI Hay VN, bị chặn đăng nhập) giữ nguyên, không đề xuất lại trừ khi có cách thử không cần đăng nhập.
3. Lịch hiện còn 110, 111 = 2 dòng "ý tưởng" sẵn sàng (sau khi 108,109 đã lên) — dưới mức tối thiểu 12,
   lượt sau cần thêm ý mới (Claude tự WebSearch xu hướng).
4. Instagram 0 bài (bug Off khi Schedule) — đã báo anh nhiều lượt, không tự xử lý thêm.
5. Bài 34 (video dài tuần 4) — chỉ làm khi bài 33 đạt tỉ lệ bấm ≥ 2% (chưa đủ số).
6. Loạt "khó nói" (37-39) tạm dừng — % ở lại xem thấp, chưa đổi hook.

SỰ CỐ QUY TRÌNH (ghi nhớ, gộp):
1. SendMessage resume agent cũ mặc định chạy NỀN → báo cáo giả. Dùng Agent mới + run_in_background:false.
2. Sửa lỗi RENDERER (không phải kịch bản) mà chỉ `pipeline.py add` suông sẽ KHÔNG re-render — touch lại
   kịch bản hoặc xoá mp4/.json cũ trong output/ trước khi add lại.
3. always-on tick có thể gửi lại sự kiện CŨ đã xử lý — luôn kiểm trạng thái thật trước khi hành động.
4. Budget hiện tại: $8/5h, $105/tuần (về lại mức trước 26/12, theo lệnh 01/01 trưa).
5. `ĐÁP: @thu N` nội dung dài dễ vượt 220 ký tự → renderer ẩn phụ đề cả cảnh — viết tay ĐÁP ngắn.
6. TikTok MAX 30 bài lên lịch cùng lúc — hết chỗ thì chờ bài cũ đăng thật, không dùng "Bây giờ" để né.
7. Python script in tiếng Việt có dấu trên console Windows cần `PYTHONIOENCODING=utf-8` (cp1252 lỗi).
8. `scout.py checked <n>` — `<n>` là SỐ BÀI THẮNG (vd 53), KHÔNG phải số lượng bài mới thêm — đọc kỹ
   trước khi gõ số.
9. Kịch bản hứa gì trong LỆNH/mô tả thì PHẢI có đủ cảnh ĐÁP tương ứng (bài học bài 108 nghiệm thu lần 1).
