# Bảng việc của PM

Vòng vừa xong (sự kiện content_make 12:01):
- PM **tiếp tục bỏ qua** việc "làm bài mới" (bài 12) — lý do mới nhận ra: giới hạn upload YouTube chặn từ ~08:17 sáng nay là giới hạn **hằng ngày/24h**, không phải cứ 2h là tự mở; 12:01 mới ~3,5h sau, còn quá xa mốc reset thật (~11/12 08:17). Backlog 7 bài vẫn còn nguyên (08/05/10/11/06/07 + 31). Không giao Content làm bài mới lần này.
- **Đề xuất cho vòng sau:** `redo_uploads`/`redo_long31` nên giãn ra gần mốc ~24h (≈ 11/12 08:17) thay vì thử lại mỗi 2h — thử sớm chỉ tốn quota API vô ích vì limit theo ngày. PM không tự đổi timer này (ngoài sự kiện được giao lần này); để vòng xử lý redo_uploads/redo_long31 kế tiếp tự quyết.

Vòng trước (09:31–10:33): dò lại bài 08 và 31 → vẫn chặn giới hạn upload; làm xong bài 11 (kịch bản+video, chưa đăng); đặt lại timer redo_uploads 12:01, redo_long31 12:33.

Backlog "video xong" chờ giới hạn upload mở (7 bài, theo khung giờ): 08, 05, 10, 06, 07 (Shorts) + 11 (Shorts) + 31 (video dài). Bài sớm nhất còn "ý tưởng" trong lịch: 12 (11/12 12:00) — KHÔNG làm thêm bài mới cho tới khi backlog giảm, để khỏi tăng rủi ro giới hạn upload.

Việc dở (chờ timer/vòng sau):
- Đọc số liệu đầy đủ (bài 01–04 + bài 09, rồi 05/06/07/08/10/11 sau khi đăng lại) khi timer check_stats tới hoặc đủ ~24h từ lúc đăng.
- Kiểm tra lại bài 09 FB (hẹn 12:00) đã lên Reel hay chưa ở vòng sau.
- Bài 31 video dài tuần 1: thử đăng lại YouTube lúc 10/12 10:3x (sự kiện redo_long31, ưu tiên cao hơn 05–07) — **vẫn bị chặn** lỗi "exceeded the number of videos they may upload" (giống 05/06/07/08/10). Không thử bài khác lần này, không đụng FB (đã đăng 10/12, reel 1039510072528835). Đặt lại timer `redo_long31` 10/12 12:31; nếu quá 24h từ lúc chặn (ước ~08:17 sáng nay) vẫn chưa mở thì báo anh.
