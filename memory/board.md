# Bảng việc của PM

Vòng 13/12 19:3x — ĐANG CHẠY: 3 sự kiện gộp (content_make, tiktok_post, mkt_trend).
- **content_make**: đã giao Content làm bài #21 "Học từ video dài: dán transcript → tóm tắt + flashcard" (slot 21:30 hôm nay, sớm nhất còn "ý tưởng" trong lịch). Yêu cầu: thử mẹo thật, kịch bản (theme khác 17/18), dựng, QA, hẹn YouTube+FB(+IG) 21:30, KHÔNG đăng TikTok bài này (giữ nhịp). LƯU Ý LỖI: agent lỡ gọi ở chế độ background (phạm luật "luôn chờ trong lượt") — đang chờ thông báo kết quả thật, CHƯA xác nhận xong, chưa commit.
- **tiktok_post (bài 15)**: BỎ QUA lúc 19:3x — bài 35 mới hẹn TikTok 19:00 hôm nay (chỉ 35 phút trước), chưa đủ 3 tiếng theo luật (CLAUDE.md 13/12). Đã tự hẹn lại `timer add 2026-12-13T22:00 tiktok_post` để đăng bài 15 lúc 22:00 tối nay (đủ 3h từ bài 35).
- **mkt_trend**: BỎ QUA lúc 19:3x — bản tin brief.md đã cập nhật mục Xu hướng hôm nay 13/12 09:05, tự ghi "tra lại thứ Hai tới hoặc khi PM yêu cầu"; chưa quá vài giờ nên không giao lại Marketing, tránh tốn token trùng việc. Vòng lặp 5-việc sẽ tự đưa lại mkt_trend ở vòng sau nếu cần.

Mang theo từ vòng trước (chưa đổi):
- TikTok hàng đợi bù theo thứ tự anh duyệt: 13,14 (đã có sẵn), 35 (đã đăng 19:00 hôm nay), tiếp theo 15 (hẹn 22:00 tối nay), rồi 12, 11, 10, 31. Luật: tối đa 2 bài/ngày, cách nhau ≥3 tiếng, đổi caption, không đăng dồn.
- Bài 16/17/18: xong toàn bộ YouTube+FB, TikTok cố tình chưa đăng (giữ nhịp, PM xếp riêng).
- Bài 13/14/15: view cao (81-210 YT) nhưng % ở lại xem chỉ 4,8-6,6% — view do thuật toán đẩy rộng, không phải hook tốt. Loạt KHÓ NÓI 35-39: đã sửa hook bài 35 theo hướng kết quả, cần đo % ở lại xem bài 35 sau 19:00 hôm nay trước khi dựng tiếp 37-39.
- Bài 07 (hVjJmQmX5UA): phạm vi tiếp cận 0 tuyệt đối >70h, không phải lỗi kỹ thuật rõ ràng, nghi thuật toán không phân phối — đã báo anh, chờ anh xem Studio.
- Bài 01: 24,8% ở lại xem. Bài 04: 8,5% — đổi tiêu đề không cứu được, KHÔNG dựng lại.
- Instagram @ngochuy13 vẫn 0 bài (đã báo nhiều lần, không lặp lại trong send).
- Việc dở: chờ anh trả lời `ask` TikTok bài 05 trùng 2 lần (không tự xoá); video dài tuần 2 (20/12) cân nhắc không đăng FB dạng Reel.
