# Playbook: đăng 1 Shorts lên YouTube

> Agent viết lại tệp này sau lần đăng thành công đầu tiên, để các lần sau làm y như vậy.

## Chuẩn bị (một lần, anh tự làm)

1. Tạo project trên Google Cloud, bật **YouTube Data API v3**.
2. Tạo OAuth client (Desktop app), tải về `client_secret.json`, đặt ở gốc repo (đã nằm trong `.gitignore`).
3. Chạy công cụ đăng lần đầu → trình duyệt mở → **anh tự đăng nhập và cấp quyền**. Token lưu vào `token.json` (cũng bị ignore).

## Mỗi bài

1. Kiểm tra bài trong `content/calendar.md` đang ở trạng thái "video xong".
2. Qua 3 câu hỏi chất lượng trong CLAUDE.md.
3. Tải video lên ở chế độ riêng tư, kèm `publishAt` theo lịch, `containsSyntheticMedia: true` nếu có giọng/hình AI.
4. Đổi trạng thái thành "đã hẹn giờ", ghi link vào lịch.
5. Ghi nhật ký.

## Khi gặp lỗi

- Token hết hạn / cần đăng nhập lại → dừng, báo anh.
- Hết hạn mức API (quota) → dừng, để lần chạy sau.
- Cảnh báo bản quyền / vi phạm → dừng, không đăng lại, báo anh.
