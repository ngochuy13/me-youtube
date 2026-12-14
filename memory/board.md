# Bảng việc của PM

Vòng 14/12 (~14:0x) — content_make: GIAO XONG. Ngày đã vượt ngân sách ($13.4/$10) nên vòng này chỉ chạy content_make (mkt_trend/report/comments bị gate bỏ qua, đúng luật "vượt mức ngày thì chỉ còn làm bài").
- Bài 25 (CV theo JD) — việc dở ưu tiên 1 từ vòng trước, đã XONG trọn: thử mẹo thật trên Gemini free (CV/JD mẫu giả định, không dữ liệu thật), dựng, qua qa_video.py sạch. Đã hẹn giờ cùng 21:30 hôm nay cả 3 nền tảng: YouTube (https://youtube.com/shorts/LgR6HZ44InM), FB Reel, TikTok (nhãn AI đã bật, kiểm bằng find). TikTok đủ điều kiện (bài 12 đăng ~13:0x, cách ≥3h, vẫn trong hạn 2 bài/ngày).
- Phát hiện mới: hẹn giờ Reel FB thì công tắc "Share to Instagram" bị khoá tắt (disabled khi chọn Schedule) — không phải lỗi thao tác, khác giả thuyết cũ (nghĩ chỉ lỗi cross-post sau khi đăng). Cần kiểm lại khi có dịp, không gấp.

Vòng 14/12 (~09:14-09:2x) — tiktok_post + content_optimize: GIAO XONG.
- TikTok: hàng đợi đã duyệt 15→12→11→10→31. Phát hiện bài 15 và bài 10 đã đăng thật từ trước (server tự chạy lịch hẹn) — đã sửa calendar.md, không đăng lại. Đăng mới bài 12 lúc 13:0x (đang "xét duyệt"). Bài học: LUÔN kiểm TikTok Studio trước khi đăng để tránh trùng — lịch hẹn TikTok chạy phía server, không cần Chrome lúc tới giờ, chỉ cần Chrome lúc thao tác.
- content_optimize: bài 04 (8,5% ở lại xem) và bài 07 (0 view) không phải lỗi tiêu đề/mô tả → không sửa. Viết khung kịch bản bài #40 "Gemini Tasks đọc hộp mail" (content/scripts/40-gemini-tasks-mail.md, ưu tiên 1 theo brief) — CHƯA thử mẹo thật, có cảnh báo an toàn (chỉ lưu nháp, không tự gửi).

Việc dở — ƯU TIÊN lượt sau:
1. Bài 40 (Gemini Tasks đọc hộp mail) — kịch bản xong, cần Chrome để tự thử mẹo thật (tạo tác vụ Gmail) trước khi dựng.
2. Đọc % ở lại xem bài 35 (Acnbwm-qPs8) — quyết có làm tiếp 37-39 (loạt KHÓ NÓI) không. QUAN TRỌNG NHẤT, vẫn chưa đọc được qua Chrome (bị chặn nhiều lần).
3. Đọc số liệu bài 16, 17, 18, 21, 22, 23, 25 (YouTube %ở lại xem + Facebook) — chưa đọc lần nào qua Chrome.
4. Hàng đợi TikTok còn lại: 11 → 31 (mốc gần nhất: bài 25 hẹn 21:30 hôm nay — kiểm Studio trước khi xếp bài 11 kế tiếp, giữ nhịp ≥3h + tối đa 2 bài/ngày). Bài 36 (hẹn 19:00 hôm nay) — xác nhận đã lên YouTube/FB rồi mới xếp TikTok.
5. Bài 07 (hVjJmQmX5UA): 0 view tuyệt đối >4 ngày — mở Studio kiểm trạng thái (giới hạn phân phối ẩn?).

Mang theo từ vòng trước (chưa đổi):
- Bài 13/14/15: view cao nhưng % ở lại xem YT 4,8-6,6% — việc đẩy rộng do thuật toán, không phải hook tốt. Đừng copy khuôn này cho 37-39 trước khi có số liệu bài 35.
- Bài 01: 24,8% ở lại xem (ổn). Bài 04: 8,5% — KHÔNG dựng lại tiêu đề nữa (đã thử, không đủ); nếu làm tiếp bài cùng dạng thì sửa hook/khung đầu ngay từ đầu.
- Instagram @ngochuy13 vẫn 0 bài (lỗi cross-post) — đã báo nhiều lần, không lặp lại trong send tới khi có thay đổi thật.
- Việc dở: chờ anh trả lời `ask` TikTok bài 05 trùng 2 lần (không tự xoá); video dài tuần 2 (20/12) cân nhắc không đăng FB dạng Reel.
- Theo dõi: lock `tools/agent.py` từng chạy trùng 2 phiên 13/12 sáng — đã báo anh, chờ duyệt sửa.
