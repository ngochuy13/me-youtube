# Bảng việc của PM

Vòng 14/12 (~09:14-09:2x) — tiktok_post + content_optimize: GIAO XONG.
- TikTok: hệ thống hẹn giờ báo nhầm "đăng bài 12" — PM sửa lại theo đúng hàng đợi đã duyệt (15→12→11→10→31). Content kiểm TikTok Studio trước khi đăng (đúng quy trình) và phát hiện **bài 15 đã đăng thật từ 12/12 12:00** (TikTok tự chạy lịch hẹn phía server dù Chrome từng mất kết nối sáng nay — khác lần thử đăng MỚI lúc 08:11 bị chặn, đó là khi thao tác qua giao diện, không phải lịch đã đặt). Link thật: https://www.tiktok.com/@dev.aidungngay/video/7718230725178264839 (0 xem/thích/bình luận). Đã sửa content/calendar.md dòng 15 → "đã đăng" + link thật. KHÔNG đăng bài 12 (giữ nhịp ≥3h, chưa có bài TikTok mới nào hôm nay).
- content_optimize: bài 04 (8,5% ở lại xem) và bài 07 (0 view bất thường) đều KHÔNG phải lỗi tiêu đề/mô tả → bỏ qua, không sửa metadata bài nào (0/2). Theo đúng chỉ đạo dự phòng, Content viết khung kịch bản bài mới #40 "Gemini Tasks đọc hộp mail, soạn sẵn email chờ duyệt" (content/scripts/40-gemini-tasks-mail.md, ưu tiên 1 theo brief 14/12) — CHƯA thử mẹo thật, đã ghi rõ cảnh báo an toàn (chỉ lưu nháp, không tự gửi). calendar.md dòng 40 → "kịch bản xong".
- Bài học mới: hàng đợi TikTok phải LUÔN kiểm Studio trước khi đăng để biết bài nào server đã tự chạy lịch hẹn xong, tránh đăng trùng — lịch hẹn TikTok không phụ thuộc Chrome lúc tới giờ, chỉ lúc THAO TÁC (tạo mới/kiểm tra) mới cần Chrome.

Việc dở — ƯU TIÊN lượt sau:
1. Bài 25 (CV theo JD, content/scripts/25-cv-theo-jd.md) — kịch bản xong, còn thiếu thử mẹo thật + dựng + đăng. Đã trễ giờ 21:30 hôm 13/12.
2. Bài 40 (Gemini Tasks đọc hộp mail) — kịch bản xong, cần Chrome để tự thử mẹo thật (tạo tác vụ Gmail) trước khi dựng, đúng theo CLAUDE.md "mọi mẹo phải tự thử lại được".
3. Đọc % ở lại xem bài 35 (Acnbwm-qPs8) — quyết có làm tiếp 37-39 (loạt KHÓ NÓI) không. QUAN TRỌNG NHẤT, vẫn chưa đọc được qua Chrome.
4. Đọc số liệu bài 16, 17, 18, 21, 22, 23 (YouTube %ở lại xem + Facebook) — chưa đọc lần nào qua Chrome.
5. Hàng đợi TikTok còn lại: 11 → 31 (bài 12 đăng thật 14/12 13:0x — kiểm Studio trước, xác nhận chưa có, đăng "Bây giờ", đang "xét duyệt"; bài 10 phát hiện ĐÃ có sẵn từ đợt đăng dồn 10/12 7:51 CH — không phải hàng đợi này, đã sửa calendar.md, không đăng lại). Mốc TikTok gần nhất giờ là bài 12, 14/12 13:0x — bài 11 phải chờ ≥3h kể từ mốc này mới đăng, và đã đủ 2 bài TikTok/ngày hôm nay nếu tính luôn bài 12 (kiểm lại trước khi đăng 11). Bài 36 hẹn 19:00 hôm nay — xác nhận đã lên YouTube/FB rồi mới xếp TikTok.
6. Bài 07 (hVjJmQmX5UA): 0 view tuyệt đối >4 ngày — mở Studio kiểm trạng thái (giới hạn phân phối ẩn?).

Mang theo từ vòng trước (chưa đổi):
- Bài 13/14/15: view cao nhưng % ở lại xem YT 4,8-6,6% (bài 13,14) — việc đẩy rộng do thuật toán, không phải hook tốt. Đừng copy khuôn này cho 37-39 trước khi có số liệu bài 35.
- Bài 01: 24,8% ở lại xem (ổn). Bài 04: 8,5% — KHÔNG dựng lại tiêu đề nữa (đã thử, không đủ); nếu làm tiếp bài cùng dạng thì sửa hook/khung đầu ngay từ đầu.
- Instagram @ngochuy13 vẫn 0 bài (lỗi cross-post, mọi bài kể cả đăng ngay) — đã báo nhiều lần, không lặp lại trong send tới khi có thay đổi thật.
- Việc dở: chờ anh trả lời `ask` TikTok bài 05 trùng 2 lần (không tự xoá); video dài tuần 2 (20/12) cân nhắc không đăng FB dạng Reel.
- Theo dõi: lock `tools/agent.py` từng chạy trùng 2 phiên 13/12 sáng — đã báo anh, chờ duyệt sửa.
