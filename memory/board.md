# Bảng việc của PM

Vòng 14/12 (~08:2x, tiếp theo) — mkt_comments: GIAO XONG. Marketing kiểm YouTube qua API (`upload.py comments 50`, quét toàn kênh gồm cả bài mới 16,17,18,21,35,36) → 0 bình luận thật chưa trả lời. Facebook/Instagram/TikTok: BỎ QUA đúng chỉ đạo (Chrome vẫn mất kết nối — PM tự kiểm `tabs_context_mcp` xác nhận lại lần 3 trong ngày, không thử lại nhiều lần). Đã chốt "Đề xuất cho Content" trong brief.md theo thứ tự ưu tiên: (1) kiểm kỹ thuật bài 07, (2) sửa hook loạt 36-39 trước khi dựng tiếp, (3) bài "Gemini đọc hộp mail" ưu tiên 1, (4) làm lại hook bài 04, (5) bài trend mới (Gemini Skills/nhớ hội thoại/NotebookLM/Nano Banana 3), (6) IG cross-post không gấp. KHÔNG `send` lại — chưa có gì mới ngoài xác nhận Chrome vẫn chặn (đã báo 08:0x).

Vòng 14/12 (~08:2x) — mkt_report: GIAO XONG nhưng BỊ CHẶN. Marketing thử 2 lần mở Chrome, extension vẫn mất kết nối (cùng lỗi đã chặn TikTok bài 15 lúc 08:08) — không vào được YouTube Studio (%ở lại xem), Facebook Content Library, TikTok Studio, Instagram. Chỉ lấy được số thô qua `upload.py stats` (API, không cần Chrome): 13 (210 xem), 04 (200), 15 (122) cao nhất view nhưng KHÔNG dùng để kết luận bài thắng (thiếu % ở lại xem thật — đúng luật tránh lặp lỗi 12/12). Bài 07 vẫn 0 toàn bộ (>4 ngày). Bài 16/17/18/21/35/36 chưa có số liệu (quá mới + Chrome chặn). Marketing ĐÚNG khi không tự kết luận "bài thắng" và không thêm ý tưởng calendar — thiếu bằng chứng. Đã cập nhật brief.md mục Số liệu/Bài thắng. KHÔNG `send` lại — đã báo lỗi Chrome 08:08 sáng nay, chưa có gì mới ngoài xác nhận lỗi vẫn còn.

Việc dở — ƯU TIÊN khi Chrome nối lại (giao content hoặc marketing tuỳ việc):
1. Đọc % ở lại xem bài 35 (Acnbwm-qPs8, YouTube Shorts) — QUAN TRỌNG NHẤT: quyết có làm tiếp bài 37-39 (loạt KHÓ NÓI, hook đã sửa) hay không.
2. Đọc số liệu bài 16, 17, 18, 21 (YouTube %ở lại xem + Facebook) — chưa đọc lần nào.
3. Đăng TikTok bài 15 (video+QA sẵn: output/15-giai-thich-3-muc.mp4) — hàng đợi: 15 → 12 → 11 → 10 → 31 (mỗi bài cách ≥3h, ≤2 bài/ngày, đổi caption).
4. Bài 36 (aPfUJANl-PA) hẹn 14/12 19:00 — xác nhận đã lên chưa, đăng TikTok theo nhịp nếu còn hạn.

Mang theo từ vòng trước (chưa đổi):
- Bài 13/14/15: view cao (81-210) nhưng % ở lại xem YT 4,8-6,6% — view do thuật toán đẩy rộng, KHÔNG phải hook tốt. Đừng copy khuôn này cho 37-39 trước khi có số liệu bài 35.
- Bài 07 (hVjJmQmX5UA): 0 view tuyệt đối >70h (giờ >4 ngày), Studio xác nhận không vi phạm/không hạn chế — nghi thuật toán không phân phối, hết cách sửa đã biết, đã báo anh nhiều lần.
- Bài 01: 24,8% ở lại xem (ổn). Bài 04: 8,5% — đổi tiêu đề không cứu được, KHÔNG dựng lại (anh+Content đã quyết 13/12).
- Instagram @ngochuy13 vẫn 0 bài (lỗi cross-post cũ, cả khi đăng ngay/hẹn giờ) — đã báo nhiều lần, không lặp lại trong send tới khi có thay đổi thật.
- Gemini Tasks (đọc mail, soạn trả lời hộ) vẫn ưu tiên 1 theo Marketing nhưng CHƯA có dòng ý tưởng riêng trong calendar.md — Content thêm khi tới lượt content_make.
- Việc dở: chờ anh trả lời `ask` TikTok bài 05 trùng 2 lần (không tự xoá); video dài tuần 2 (20/12) cân nhắc không đăng FB dạng Reel.
- Theo dõi: lock `tools/agent.py` từng chạy trùng 2 phiên 13/12 sáng — đã báo anh, chờ duyệt sửa.
