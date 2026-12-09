# Agent luôn bật

Làm theo bài [Building always-on agents](https://claude.com/fr/resources/articles/building-always-on-agents) (Anthropic, 13/11/2026). Agent **ngủ phần lớn thời gian**. Nó chỉ đánh thức Claude khi có việc thật, nên lúc rảnh không tốn token.

## 5 phần trong bài → ở repo này

| Phần trong bài | Ở đây |
|---|---|
| **Event inbox**: hộp sự kiện bền, chống trùng, 1 worker, gom lô | Bảng `events` trong `state/agent.db`. Sự kiện trùng thì bỏ (cột `src`). Tệp `state/worker.lock` giữ để chỉ 1 worker chạy một lúc. Các sự kiện đã chín được gom thành **1 lần `claude -p`** |
| **Timers**: lịch định kỳ + hẹn tự đặt | Bảng `timers`. Có `trend_monday` (Thứ Hai 09:00). Agent tự hẹn việc bằng `agent.py timer add 2d check_stats "..."` |
| **Memory**: chỉ lưu cái không tra lại được | `CLAUDE.md` là lời dặn của anh. `memory/README.md` là chỉ mục. Ngoài ra có `memory/notes.md`, `memory/tasks.md` (việc dở) và `memory/sent.md` (tin đã báo, để khỏi lặp) |
| **Permissions**: chế độ auto, việc lớn thì hỏi anh | `claude -p --permission-mode auto` + luật ở mục 2 của CLAUDE.md. Việc ngoài quyền thì gọi `agent.py ask`, rồi dừng việc đó cho tới khi anh trả lời |
| **Outbox**: gửi ít, có nhịp | Bảng `outbox`. Tin đến anh qua **thông báo Windows** và được ghi vào `logs/outbox.md`. Tối đa 3 tin/ngày. 23:00–07:00 im lặng, trừ tin khẩn |

## Vòng chạy

Windows Task Scheduler có task **`AI-Dung-Ngay-Agent`**, chạy khi anh đăng nhập máy và cứ 15 phút gọi `pythonw tools\agent.py tick` một lần, chạy ngầm, không mở cửa sổ. Mỗi tick làm 4 bước:

1. Hẹn giờ nào đến hạn thì thành sự kiện.
2. Quét các nguồn, không tốn token:
   - bình luận YouTube mới (gom 2 tiếng một lần);
   - bài trong `content/calendar.md` lên lịch trong 26 giờ tới mà chưa "đã hẹn giờ";
   - token hỏng (báo anh).
3. Có sự kiện đã chín thì chạy 1 phiên Claude (Sonnet, Chrome bật, tối đa 60 phút). Nếu lỗi thì 30 phút sau thử lại. Lỗi 3 lần thì bỏ và báo anh.
4. Gửi tin trong hộp thư đi.

Lịch **21:30** "youtube-ai-dung-ngay-hang-ngay" của app Claude **không tự làm việc nữa**: khối ```text``` của `playbooks/daily-run.md` chỉ bảo nó chạy `agent.py enqueue daily_run` rồi thôi. Agent nhận sự kiện đó và làm các bước trong khối ```steps```. Vì cùng đi qua 1 hộp sự kiện và 1 khoá worker, hai lịch **không bao giờ chạy chồng nhau** (không đăng trùng, không trả lời bình luận 2 lần). Thả nhiều lần trong ngày cũng chỉ tính 1 lần. Cách đăng Facebook: `playbooks/dang-facebook.md`.

## Tắt máy / mở máy lại — làm tiếp từ chỗ dừng

- **Sổ tiến độ `memory/progress.md`**: worker tự ghi `▶ bắt đầu` / `■ xong` / `✖ lỗi`; trong lúc chạy, agent ghi **mỗi bước xong** bằng `agent.py note "..."` (bài NN, bước gì, tệp/ID, bước tiếp). Tệp nằm trên đĩa nên tắt máy không mất.
- **Mở máy**: task chạy lại 2 phút sau khi đăng nhập (và tick 15 phút bù lượt lỡ). `recover()` thấy khoá của tiến trình đã chết → trả sự kiện về hàng đợi, ghi `⚠ bị ngắt` vào sổ.
- **Nối lại đúng phiên**: mỗi lần chạy có `--session-id` riêng. Bị ngắt thì lần sau chạy `claude -p --resume <phiên cũ> --fork-session` → Claude còn nguyên ngữ cảnh lần trước + đọc 15 dòng cuối sổ tiến độ, **không làm lại bước đã ghi xong** và kiểm tra kênh trước khi đăng để không đăng trùng.
- `agent.py status` cho anh xem 8 dòng tiến độ gần nhất.

## Anh dùng

```powershell
cd E:\WorkSpace\GroupMe\me-youtube
.venv\Scripts\python tools\agent.py say "làm video về Gemini Live trước"
.venv\Scripts\python tools\agent.py answer 7 "ok đăng đi"
.venv\Scripts\python tools\agent.py status
.venv\Scripts\python tools\agent.py run-now
```

Nhật ký các lần chạy nằm ở `state/runs.log`. Tin agent gửi anh nằm ở `logs/outbox.md`. Muốn tắt agent thì chạy `Disable-ScheduledTask AI-Dung-Ngay-Agent`.
