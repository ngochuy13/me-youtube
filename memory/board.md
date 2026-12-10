# Bảng việc của PM

Vòng vừa xong (sự kiện content_make 09:31):
- Content thử đăng lại bài 08 để dò giới hạn upload YouTube: **vẫn bị chặn** (lỗi "exceeded the number of videos they may upload", giống cũ) → không đụng 05/06/07/10/31 (tiết kiệm quota), calendar.md giữ "video xong" cho cả 6 bài backlog.
- Content chuyển sang làm **bài 11** (biên bản họp): tự thử thật trên Gemini free 10/12 (OK), kịch bản `content/scripts/11-bien-ban-hop.md`, dựng xong `output/11-bien-ban-hop.mp4` (Remotion, theme "rung", 53.1s, khung 0 đủ chữ+ảnh). Giữ "video xong", **chưa đăng** (đúng chỉ đạo, tránh dồn thêm backlog). Đã commit `1fb6cc7`.
- Sự kiện `redo_uploads` đến sớm (ngay sau lần dò 09:33 cùng vòng) → PM bỏ qua, không thử lại ngay (tránh tốn quota vô ích). Đặt lại `timer redo_uploads` 10/12 12:01 — tới giờ thì dò lại bài 08; mở giới hạn thì đăng lần lượt 08→05→06→07→10→31→11 (Shorts trước, video dài 31 sau) kèm FB mỗi bài, theo hạn mức API (~1600đv/upload, dừng giữa chừng nếu gần hết 10000/ngày).

Backlog "video xong" chờ giới hạn upload mở (7 bài, theo khung giờ): 08, 05, 10, 06, 07 (Shorts) + 11 (Shorts) + 31 (video dài). Bài sớm nhất còn "ý tưởng" trong lịch: 12 (11/12 12:00) — KHÔNG làm thêm bài mới cho tới khi backlog giảm, để khỏi tăng rủi ro giới hạn upload.

Việc dở (chờ timer/vòng sau):
- Đọc số liệu đầy đủ (bài 01–04 + bài 09, rồi 05/06/07/08/10/11 sau khi đăng lại) khi timer check_stats tới hoặc đủ ~24h từ lúc đăng.
- Kiểm tra lại bài 09 FB (hẹn 12:00) đã lên Reel hay chưa ở vòng sau.
- Bài 31 video dài tuần 1: thử đăng lại YouTube lúc 10/12 10:3x (sự kiện redo_long31, ưu tiên cao hơn 05–07) — **vẫn bị chặn** lỗi "exceeded the number of videos they may upload" (giống 05/06/07/08/10). Không thử bài khác lần này, không đụng FB (đã đăng 10/12, reel 1039510072528835). Đặt lại timer `redo_long31` 10/12 12:31; nếu quá 24h từ lúc chặn (ước ~08:17 sáng nay) vẫn chưa mở thì báo anh.
