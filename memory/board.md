# Bảng việc của PM

**01/01/2027 — KÊNH MỞ LẠI, LÀM BÀI MỚI NGAY.** Mọi dòng "kênh vẫn ĐÓNG"/"chờ 09/01" đã hết hiệu lực.
Mức chi về lại trước 26/12 ($8/5h, $105/tuần). Tìm + chọn xu hướng do Claude tự WebSearch, Qwen chỉ làm việc đơn giản.

Vòng 02/01 09:13 (pipe_fix bài 110): token YouTube API vẫn hỏng — dây chuyền DỪNG ở bước đăng, video đã
nghiệm thu đạt. Content đăng qua Chrome Studio (playbooks/dang-youtube-chrome.md); gặp thêm giới hạn Chrome
file_upload bridge <10MB (file gốc 15MB) → nén bằng `tools/fb_video.py` (bản sao 9MB, file gốc giữ nguyên).
Đã đăng XONG: hẹn giờ 07/01/2027 16:00, https://youtube.com/shorts/8cOIMH_C7kw, calendar.md = "đã hẹn giờ".
Chưa hẹn FB/TikTok cho 110 (để lượt pipe_posted sau, như 108/109). Bài 111 còn chạy trong dây chuyền (nghiệm thu).

Vòng 02/01 08:31 (pipe_posted 108+109): Content đã hẹn Reel FB đúng giờ YouTube (108: 05/01 16:00, 109:
06/01 16:00). TikTok bỏ qua cả 2 vì hàng đợi TikTok Studio kín 2 bài/ngày tới ~20/01. Coi như XONG phần
được giao, chỉ còn TikTok treo chờ hàng đợi giảm.

Việc dở — ƯU TIÊN lượt sau:
1. Token YouTube API — chờ anh `upload.py login`, timer tự kiểm 02/01 13:10. Bài tới giờ đăng mà token
   vẫn hỏng → Chrome Studio (không tự đăng nhập). Bài 110 đã làm xong bằng cách này, dùng lại khi cần.
2. TikTok bài 105, 106, 108, 109 — hàng đợi kín tới ~20/01 (kiểm 02/01), kiểm lại THẬT trước khi hẹn thêm.
3. Bài 107 (AI Hay VN, chặn đăng nhập) giữ nguyên, không đề xuất lại trừ khi có cách thử không cần đăng nhập.
4. Lịch sau 111 gần hết ý tưởng sẵn sàng — dưới mức tối thiểu 12, lượt sau cần thêm ý mới (Claude WebSearch).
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
9. Kịch bản hứa gì trong LỆNH/mô tả thì PHẢI có đủ cảnh ĐÁP tương ứng (bài học bài 108 nghiệm thu lần 1).
10. Chrome `file_upload` (browser bridge) chỉ nhận tệp < 10MB — video > 10MB (vd YouTube Shorts dài/nặng)
    dùng `tools/fb_video.py <mp4>` để lấy bản nén, KHÔNG phải chỉ dành riêng cho Facebook. File gốc giữ nguyên.
