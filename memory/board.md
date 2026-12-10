# Bảng việc của PM

Vòng vừa xong (sự kiện content_optimize + redo_uploads, 12:03):
- **redo_uploads: bỏ qua**, KHÔNG thử API lần này — giới hạn upload là theo ngày/24h từ ~08:17 sáng nay, 12:03 mới ~4h sau, còn quá xa mốc reset. Đã tự đổi timer `redo_uploads` → 11/12 08:20 (gần mốc 24h thật), không còn thử mỗi 2h vô ích. `redo_long31` (timer riêng, 12:33) không đụng tới lần này.
- **content_optimize: bỏ qua** — ứng viên duy nhất trong brief (bài 02, 1 xem) mới đăng 09/12 15:05, tới giờ chỉ ~21h, brief tự ghi rõ cần chờ 24–48h mới đủ dữ liệu kết luận hook yếu. Tối ưu lúc này là vội. Đặt lại timer `content_optimize` → 10/12 15:10 (khi bài 02 qua mốc 24h) để kiểm lại.
- Backlog "video xong" chờ giới hạn upload mở (7 bài): 08, 05, 10, 06, 07, 11 (Shorts) + 31 (video dài). Không đổi gì.

Vòng trước (09:31–10:33): dò lại bài 08 và 31 → vẫn chặn giới hạn upload; làm xong bài 11 (kịch bản+video, chưa đăng); đặt lại timer redo_uploads 12:01, redo_long31 12:33.

Backlog "video xong" chờ giới hạn upload mở (7 bài, theo khung giờ): 08, 05, 10, 06, 07 (Shorts) + 11 (Shorts) + 31 (video dài). Bài sớm nhất còn "ý tưởng" trong lịch: 12 (11/12 12:00) — KHÔNG làm thêm bài mới cho tới khi backlog giảm, để khỏi tăng rủi ro giới hạn upload.

Việc dở (chờ timer/vòng sau):
- Đọc số liệu đầy đủ (bài 01–04 + bài 09, rồi 05/06/07/08/10/11 sau khi đăng lại) khi timer check_stats tới hoặc đủ ~24h từ lúc đăng.
- Kiểm tra lại bài 09 FB (hẹn 12:00) đã lên Reel hay chưa ở vòng sau.
- Bài 31 video dài tuần 1: thử đăng lại YouTube lúc 10/12 10:3x (sự kiện redo_long31, ưu tiên cao hơn 05–07) — **vẫn bị chặn** lỗi "exceeded the number of videos they may upload" (giống 05/06/07/08/10). Không thử bài khác lần này, không đụng FB (đã đăng 10/12, reel 1039510072528835). Đặt lại timer `redo_long31` 10/12 12:31; nếu quá 24h từ lúc chặn (ước ~08:17 sáng nay) vẫn chưa mở thì báo anh.
