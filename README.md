# me-youtube

Agent AI (Claude Code) **tự vận hành một kênh YouTube Shorts trong 30 ngày**: nghiên cứu, viết kịch bản, dựng video có lồng tiếng, hẹn giờ đăng, trả lời bình luận và ghi nhật ký — theo một "bản giao việc" rõ ràng trong [`CLAUDE.md`](CLAUDE.md).

> An AI agent that runs a YouTube Shorts channel for 30 days, guided by a job description in `CLAUDE.md`.

## Cách hoạt động

```
CLAUDE.md          ← bản giao việc: quyền hạn, giới hạn, công thức, lịch, việc hằng ngày
docs/prompts.md    ← các câu lệnh mẫu để giao việc theo từng bước
docs/research.md   ← phân tích Shorts top cùng chủ đề
content/           ← lịch 30 ngày + kịch bản
tools/             ← công cụ dựng video & đăng bài (agent tự viết)
playbooks/         ← các bước đăng bài agent tự ghi lại
logs/journal.md    ← nhật ký mỗi ngày
```

## Bắt đầu

1. Clone repo, mở thư mục bằng [Claude Code](https://claude.com/claude-code).
2. Làm theo [`docs/prompts.md`](docs/prompts.md) từ bước ① đến ④.
3. Hẹn agent chạy "Việc hằng ngày" mỗi tối.

## An toàn

- Agent **không** nhập mật khẩu, không tiêu tiền, không đổi cài đặt bảo mật — đăng nhập/cấp quyền OAuth do người dùng tự làm.
- Đăng qua **YouTube Data API** thay vì bấm giao diện; mỗi lần chạy chỉ làm việc cần thiết, không sửa hàng loạt.
- Video có giọng/hình AI được đánh dấu là nội dung tổng hợp.
- Bí mật (`client_secret*.json`, `token*.json`, `.env`) nằm trong `.gitignore`.

## Giấy phép

MIT
