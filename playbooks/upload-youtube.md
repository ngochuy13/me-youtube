# Playbook: đăng 1 Shorts lên YouTube

> Công cụ: `tools/upload.py`. Agent viết bổ sung tệp này sau lần đăng thành công đầu tiên.

## Chuẩn bị (một lần, ANH tự làm — agent không đăng nhập thay)

1. Vào <https://console.cloud.google.com/> → tạo project (ví dụ `me-youtube`) → **APIs & Services → Library**: bật **YouTube Data API v3** và **YouTube Analytics API**.
2. **OAuth consent screen**: kiểu *External*, điền tên app + email, thêm chính tài khoản kênh vào **Test users**.
3. **Credentials → Create credentials → OAuth client ID → Desktop app** → tải JSON, đổi tên thành `client_secret.json`, đặt ở gốc repo (đã `.gitignore`).
4. Chạy (anh tự đăng nhập, chọn đúng kênh @HuyPham1989, bấm cho phép):
   ```powershell
   $env:PYTHONUTF8=1; .venv\Scripts\python tools\upload.py login
   ```
   → tạo `token.json` (đã `.gitignore`). Kiểm tra: `tools\upload.py check`.

> Lưu ý: app ở chế độ *Testing* thì refresh token hết hạn sau **7 ngày** → cứ mỗi tuần anh chạy lại `login`, hoặc bấm *Publish app* trên màn hình consent (app chỉ anh dùng, không cần Google duyệt cho mục đích này nhưng sẽ hiện cảnh báo "chưa xác minh" khi đăng nhập).
> Video đăng qua project API chưa được Google kiểm định (audit) có thể bị **khoá ở chế độ riêng tư**. Nếu bài đầu tiên bị khoá → báo anh; cách xử lý là gửi form audit của YouTube API hoặc đăng tay bản đã dựng.

## Mỗi bài (agent)

1. Bài trong `content/calendar.md` ở trạng thái "video xong", kịch bản có `tested:` là ngày thử thật.
2. Qua 3 câu hỏi chất lượng (CLAUDE.md mục 2).
3. `tools\upload.py upload content\scripts\NN-ten.md` → tải lên riêng tư + `publishAt` theo lịch (giờ VN), `containsSyntheticMedia: true`, danh mục Giáo dục, câu lệnh mẫu chép vào mô tả. Công cụ tự đổi lịch sang "đã hẹn giờ" + link.
4. Ghi nhật ký.

Công cụ tự chặn: chưa thử mẹo, giờ đăng đã qua, bài đã hẹn giờ rồi.

## Khi gặp lỗi

- `DỪNG: token…` → báo anh chạy lại `login`. Agent không tự đăng nhập, nhưng vẫn đăng tiếp qua Chrome theo `playbooks/dang-youtube-chrome.md`.
- `quotaExceeded` (1 lần đăng ≈ 1.600 / 10.000 đơn vị mỗi ngày) → dừng, để lần chạy sau.
- Cảnh báo bản quyền / vi phạm / video bị khoá → dừng, không đăng lại, báo anh.
