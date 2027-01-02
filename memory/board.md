# Bảng việc của PM

**01/01/2027 — KÊNH MỞ LẠI, LÀM BÀI MỚI NGAY.** Mọi dòng "kênh vẫn ĐÓNG"/"chờ 09/01" đã hết hiệu lực.
Mức chi về lại trước 26/12 ($8/5h, $105/tuần). Tìm + chọn xu hướng do Claude tự WebSearch, Qwen chỉ làm việc đơn giản.

Vòng 02/01 08:15 (content_optimize) — brief.md KHÔNG có mục "Bài cũ nên tối ưu" lúc này (các bài ở lại xem
thấp 16/17/18/21/25/41/42/44 đã xử lý bằng cách đổi hook cho bài sau, không phải sửa tiêu đề/mô tả) → theo
đúng nhánh dự phòng của sự kiện, chuyển sang ưu tiên #1 của board: giao Content viết kịch bản **bài 109**
(loạt bài thắng 53, "nghỉ không lương được bao lâu"). Content đã tự thử THẬT qua Gemini — phát hiện giả
thuyết ban đầu của lịch (có số tuần tối đa cố định) SAI: luật không đặt trần, do hai bên thoả thuận (Điều
115 khoản 3) → đã đổi hướng hook đúng sự thật, thêm 2 mốc thật (mất BHXH nếu nghỉ ≥14 ngày/tháng — Luật BHXH
41/2024/QH15; tính phép năm nếu cộng dồn ≤1 tháng/năm — NĐ 145/2020). Kịch bản
`content/scripts/109-nghi-khong-luong.md`, `pipeline.py add` ĐẠT, vào hàng đợi.

Cùng lúc (08:20): dây chuyền trả **bài 108** về (nghiệm thu chưa đạt) — lệnh + mô tả hứa đối chiếu 3 điều
khoản (thử việc 80%, bồi thường nghỉ trước hạn, mức đóng BHXH) nhưng kịch bản chỉ có 2 cảnh ĐÁP, thiếu cảnh
BHXH/Điều 21. PM tự sửa (không giao team, đúng luật `pipe_fix`): thêm cảnh `bhxh` giữa `nghi-truoc-han` và
`ket` trong `content/scripts/108-hop-dong-lao-dong.md`, `pipeline.py add` lại ĐẠT, vào hàng đợi lại.

Việc dở — ƯU TIÊN lượt sau:
1. Chờ dây chuyền báo kết quả bài 108 (lần 2, đã sửa thiếu cảnh BHXH) và bài 109 (đang dựng) — kiểm
   `pipeline.py status` trước khi làm gì thêm với 2 bài này.
2. Content viết kịch bản bài 107 (AI Hay VN, BỊ CHẶN đăng nhập — giữ nguyên, không đề xuất lại trừ khi có
   cách thử không cần đăng nhập) và bài 110, 111 (tiếp loạt bài 53: còn bao lâu hết thử việc; công ty phá
   sản còn lấy tiền thâm niên không) — nhớ tự thử luật lao động thật qua Chrome/Gemini trước khi viết, và
   đối chiếu đúng những gì lệnh/mô tả hứa có đủ cảnh ĐÁP tương ứng (bài học từ lỗi bài 108).
3. TikTok bài 105, 106 — hàng đợi TikTok Studio từng kín 02/01→20/01 (kiểm 01/01), cần kiểm lại THẬT trước
   khi hẹn (giữ ≥3h cách bài khác, ≤2 bài/ngày).
4. Lịch sau khi 109 chuyển "kịch bản xong": còn 107 (bị chặn), 110, 111 = 3 dòng "ý tưởng" sẵn sàng — dưới
   mức tối thiểu 12, lượt sau cần thêm ý mới.
5. Instagram 0 bài (bug Off khi Schedule) — đã báo anh nhiều lượt, không tự xử lý thêm.
6. Bài 34 (video dài tuần 4) — chỉ làm khi bài 33 đạt tỉ lệ bấm ≥ 2% (chưa đủ số).
7. Loạt "khó nói" (37-39) tạm dừng — % ở lại xem thấp, chưa đổi hook.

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
9. **MỚI 02/01 — kịch bản hứa gì trong LỆNH/mô tả thì PHẢI có đủ cảnh ĐÁP tương ứng**: bài 108 bị nghiệm
   thu từ chối vì lệnh hứa đối chiếu 3 điều khoản nhưng chỉ dựng 2 cảnh trả lời — kiểm đếm số ý trong
   LỆNH/mô tả khớp đúng số cảnh ĐÁP trước khi `pipeline.py add`.
