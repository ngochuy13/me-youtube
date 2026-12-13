# Bảng việc của PM

Trạng thái 12/12 08:xx (vòng check_stats 07/08/09 + đăng bù FB bài 08 — xong):
- **check_stats 07/08/09**: bài 09 tốt nhất kênh (30,0% ở lại xem, tăng đều 3 lần đọc 18,8%→27,8%→30,0%, hook "hết lỗi #VALUE! Excel" nên lặp lại); bài 08 giảm đều (13,2%→12,3%→10,6%); **bài 07 bất thường — 0 xem/0 like sau ~48h dù xác nhận qua API: public, processed, không bị từ chối** — khác hẳn 08/09 đăng cùng khung giờ. Đã `send` báo anh. Theo dõi tiếp ở timer 13/12 09:00 (gộp cùng bài 01+04).
- **Bài 08 thiếu Reel Facebook** (phát hiện qua check_stats) → đã đăng bù ngay 12/12 08:31: https://www.facebook.com/share/r/1D9sH54qFY/ (nén qua fb_video.py, bật nhãn AI). calendar.md dòng 08 đã cập nhật.
- **PHÁT HIỆN MỚI quan trọng — sửa lại giả thuyết cũ:** Instagram @ngochuy13 vẫn 0 bài dù toggle "Share to Instagram" hiện "On" **ngay cả khi đăng Reel NGAY (không hẹn giờ)** — bài 08 vừa test. Giả thuyết cũ "chỉ lỗi khi hẹn giờ" (ghi 10–11/12) **không còn đúng hoàn toàn**: lỗi xảy ra cả khi đăng ngay. Đây là lỗi kỹ thuật rộng hơn đã nghĩ, cần Marketing/PM điều tra lại cách nối tài khoản trong Meta Business Suite, chưa báo anh lần này (đã dùng hết 1 tin/lượt) — ưu tiên báo ở vòng mkt_report kế tiếp.
- An toàn: lúc thao tác Content phát hiện clipboard trình duyệt có đoạn text lạ không liên quan ("Build app CallReal...") — không phải lệnh của PM, agent đã bỏ qua đúng, chỉ ghi lại. Không phải sự cố, không cần hành động thêm.

Việc dở (không đổi nhiều vòng): chờ anh trả lời `ask` về TikTok bài 05 đăng trùng 2 lần — không tự xoá; video dài tuần 2 (20/12 CN) cân nhắc không đăng FB dạng Reel.

Việc kế (vòng sau): mkt_report tới thì ưu tiên báo anh phát hiện Instagram lỗi cả khi đăng ngay (mục trên); theo dõi bài 14 lên đúng giờ 12/12 07:00.

Xong (12/12 ~09:0x): bài 15 "Giải thích khái niệm 3 mức" (ví dụ lãi suất kép, Gemini) — đã hẹn giờ cả 3 nền tảng lúc 12/12 12:00: YouTube youtube.com/shorts/yDb2g-UocGk, FB Reel (Content Library xác nhận Scheduled), TikTok. Instagram không bật được khi hẹn giờ — đúng quy luật cũ (không phải phát hiện mới). calendar.md đã cập nhật. Ghi chú kỹ thuật cho lần sau: gõ caption TikTok nên Backspace rồi gõ lại 1 lần, ctrl+a+gõ ngay có lúc mất dấu tiếng Việt.

An toàn: 2 agent Content cùng làm bài 15 song song (do 2 sự kiện content_make trùng gộp chưa đủ chặt) — đã tự kiểm tra lại trực tiếp qua YouTube API/FB Scheduled/TikTok Scheduled, xác nhận **không có bản trùng** (mỗi nền tảng đúng 1 bài). May vì agent 2 kiểm tra trước khi đăng. Rút kinh nghiệm: lần sau nếu thấy 2 sự kiện content_make trùng, chờ agent đầu báo xong hẳn rồi mới giao tiếp, tránh chạy song song.

Việc kế: theo dõi bài 15 lên đúng giờ 12:00; bài 16 (12/12 21:30) làm khi tới lượt.

Vòng 13/12 09:xx (mkt_trend, anh bấm chạy ngay): Marketing đã tra xu hướng mới, cập nhật docs/research.md + brief.md.
- **Phát hiện đáng chú ý nhất:** Gemini Tasks mở free 190 nước từ 02/12 (có VN) — tự đọc hộp mail, soạn sẵn trả lời email/tin nhắn chưa trả lời → khớp đúng khuôn đang thắng (bài 13 "khó nói... 10 giây"). Nên giao Content làm bài mẫu "Gemini đọc hộp mail, viết trả lời hộ" sớm (ưu tiên cao nhất trong lịch sắp tới, cùng hướng loạt KHÓ NÓI 35–39).
- Khác: Nano Banana 3 thêm tách nền trong suốt (bài mới ngoài 08/20); ChatGPT free bỏ giới hạn chat + nút Think (ưu tiên thấp, không phải Gemini).
- Chưa giao Content làm video — việc này chờ sự kiện content_make tới hoặc PM chủ động giao khi có khung lịch trống phù hợp.

**SỰ CỐ KỸ THUẬT cần báo anh — 2 vòng tick chạy song song trong `tools/agent.py`:** lúc 08:57 hôm nay, sự kiện mkt_trend bị **2 phiên PM Claude xử lý trùng cùng lúc** — phiên qua Task Scheduler (pid 2140) và phiên qua tick riêng của trang web dashboard (pid 9808, do bấm "chạy ngay"). Cả 2 đều không thấy lock của nhau lúc bắt đầu (lock chỉ ghi 1 pid tại 1 thời điểm), nên cả 2 cùng giao việc cho Marketing — may là kết quả 2 bên giống nhau (cùng tìm ra Gemini Tasks) nên không có nội dung trái ngược, nhưng đây là **lỗi khoá (lock) thật**, không phải do PM dọn sự kiện trùng (khác với sự cố content_make 12/12). Rủi ro nếu xảy ra ở content_make/upload: có thể đăng trùng video thật (tốn API, tốn token gấp đôi). Đề xuất: anh hoặc agent xem lại 2 vòng lặp tick (`tools/agent.py tick`, dòng ~40 LOCK, ~608-650 run_actions) — có vẻ tick của tiến trình `agent.py web` (dashboard) chạy độc lập song song với tick của Task Scheduler, không dùng chung kiểm tra lock trước khi spawn Claude. Chưa tự sửa code vì ngoài phạm vi việc được giao hôm nay (mkt_trend) — cần anh duyệt trước khi sửa `agent.py`.
