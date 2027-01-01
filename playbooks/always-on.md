# Agent luôn bật

Làm theo bài [Building always-on agents](https://claude.com/fr/resources/articles/building-always-on-agents) (Anthropic, 13/11/2026). Agent **ngủ phần lớn thời gian**. Nó chỉ đánh thức Claude khi có việc thật, nên lúc rảnh không tốn token.

## 5 phần trong bài → ở repo này

| Phần trong bài | Ở đây |
|---|---|
| **Event inbox**: hộp sự kiện bền, chống trùng, 1 worker, gom lô | Bảng `events` trong `state/agent.db`. Sự kiện trùng thì bỏ (cột `src`). Tệp `state/worker.lock` giữ để chỉ 1 worker chạy một lúc. Các sự kiện đã chín được gom thành **1 lần `claude -p`** |
| **Timers**: lịch định kỳ + hẹn tự đặt | Bảng `timers`. Vòng 4 bước (`cycle_*`, cách nhau 1 tiếng). Agent tự hẹn việc bằng `agent.py timer add 2d check_stats "..."` |
| **Memory**: chỉ lưu cái không tra lại được | `CLAUDE.md` là lời dặn của anh. `memory/README.md` là chỉ mục. Ngoài ra có `memory/notes.md`, `memory/tasks.md` (việc dở) và `memory/sent.md` (tin đã báo, để khỏi lặp) |
| **Permissions**: chế độ auto, việc lớn thì hỏi anh | `claude -p --permission-mode auto` + luật ở mục 2 của CLAUDE.md. Việc ngoài quyền thì gọi `agent.py ask`, rồi dừng việc đó cho tới khi anh trả lời |
| **Outbox**: gửi ít, có nhịp | Bảng `outbox`. Tin đến anh qua **thông báo Windows** và được ghi vào `logs/outbox.md`. Tối đa 3 tin/ngày. 23:00–07:00 im lặng, trừ tin khẩn |

## Việc của agent: PM quản 2 team, vòng 5 việc chạy liền, nghỉ 1 tiếng giữa các vòng (anh giao 09/12/2026)

Agent là **PM**. Nó không tự làm, mà giao việc cho 2 team (subagent của dự án trong `.claude/agents/`), kiểm kết quả rồi ghi `memory/board.md`.

| # | Sự kiện | Team | Việc |
|---|---|---|---|
| 1 | `mkt_trend` | Marketing | Claude tự tìm web, tự chọn xu hướng AI mới (có bản free ở VN) → thêm 3–4 ý `TREND` vào lịch |
| 2 | `mkt_report` | Marketing | Đọc số liệu video đã đăng (YouTube + Facebook + Instagram + TikTok): tăng/giảm tương tác, vì sao; **xếp loại bài** (theo like + bình luận của người xem, không theo view; xem `marketing.md`) → ghi brief, bài thắng thì thêm 3–4 ý cùng khuôn vào lịch |
| 3 | `mkt_comments` | Marketing | Trả lời bình luận, gom câu hỏi khán giả, chốt đề xuất |
| 4 | `content_make` | Content | Theo bản tin, chỉnh ý tưởng và làm + đăng video kế tiếp |
| 5 | `content_optimize` | Content | Tối ưu bài cũ liên quan: tiêu đề/mô tả (`upload.py meta`, ≤ 2 video/ngày), nối link bài liên quan |

- **Marketing → Content** qua bản tin `memory/brief.md` (xu hướng, số liệu, câu hỏi khán giả, đề xuất).
- 5 việc **chạy liền nhau** trong một lượt (mỗi việc 1 phiên Claude riêng). Xong việc 5 thì **nghỉ 1 tiếng** rồi bắt đầu vòng mới (`AGENT_GAP_MIN`, mặc định 60). Việc nào lỗi thì vòng dừng ở đó, 30 phút sau thử lại.
- PM được chỉnh trọng tâm hoặc bỏ qua việc vô ích (ghi lý do vào board).
- Mỗi lần Claude chỉ làm 1 việc nên phiên ngắn. Vòng bị mất (DB mới) thì tick tự bắt đầu lại từ việc 1.
- Nội dung việc: `CYCLE` trong `tools/agent.py`. Cách làm của từng team: `.claude/agents/marketing.md`, `.claude/agents/content.md`.

Lịch 21:30 của app Claude: anh tự tắt. Agent không cần nó.

## Vòng chạy

Windows Task Scheduler có task **`AI-Dung-Ngay-Agent`**, chạy khi anh đăng nhập máy và cứ 15 phút gọi `pythonw toolsgent.py tick` một lần, chạy ngầm, không mở cửa sổ. Mỗi tick:

1. Đảm bảo vòng 4 bước luôn có 1 bước đang chờ; hẹn giờ nào đến hạn thì thành sự kiện.
2. Kiểm tra token YouTube (hỏng thì báo anh).
3. Có sự kiện đã chín thì chạy 1 phiên Claude (Sonnet, Chrome bật, tối đa 60 phút mỗi việc; task Windows cho phép 6 tiếng). Nếu lỗi thì 30 phút sau thử lại. Lỗi 3 lần thì bỏ bước đó, báo anh, rồi vẫn đi tiếp bước kế.
4. Gửi tin trong hộp thư đi.

## Phần canh: lỗi thì tự sửa và báo anh (anh giao 20/12/2026)

Task Windows **`AI-Dung-Ngay-Canh`** chạy `tools\watchdog.py check` mỗi 5 phút, không tốn token. Nó kiểm: agent có im không, phiên có treo không, trang theo dõi, bản dựng video chết giữa chừng, Ollama, phiên lỗi liên tiếp, token YouTube.

- Lỗi chạy lại được (agent im, web, dựng video, Ollama): tự chạy lại, tối đa 3 lần, rồi báo anh.
- Lỗi phải xem mã: báo cho phiên Claude của anh đang chạy `watchdog.py wait`. Không có phiên nào nghe thì tự mở 1 phiên sửa (tối đa 3 lần/ngày, tính vào ngân sách tuần, không commit).
- Đăng nhập, tiền, CAPTCHA: chỉ báo anh.
- Xem: `watchdog.py status`. Thử đường báo tin: `watchdog.py test`.

**Làm liên tục**: `agent.py sprint 45 32 …` bỏ giờ nghỉ và mức ngày/5 giờ cho tới khi xong các bài đó, vẫn giữ mức tuần. Tắt: `agent.py sprint off`.

**Ngưng làm bài mới**: `agent.py make-off 2027-01-09` (anh duyệt 27/12/2026) — tới ngày đó `content_make` bị bỏ qua, `pipeline.py add` không nhận bài mới (trừ `--anh-giao`), `content_optimize` đổi thành việc sửa mở đầu (`HOOK_BODY` trong `tools/agent.py`). Bài đã hẹn giờ, FB/TikTok, bình luận, số liệu vẫn chạy. Hết hạn tự làm lại; bật sớm: `agent.py make-off off`.

**Anh vừa bấm đặt lại hạn mức gói giữa tuần**: `agent.py plan-reset [giờ ISO]` (trống = bây giờ) để tiền tuần đếm lại từ lúc đó; tự hết hiệu lực khi sang tuần mới (04:00 thứ Năm). Bỏ: `agent.py plan-reset off`.
**Dây chuyền làm video** (`tools/pipeline.py`, 24/12/2026): Claude chỉ viết kịch bản rồi `add`. Code chạy tách phiên: thử câu lệnh → dựng → kiểm tra → nghiệm thu (1 phiên Sonnet chỉ đọc ảnh, ~$0.1–0.3) → hẹn giờ YouTube.
- Lỗi máy/mạng: tự thử lại 3 lần, cách 10 phút. Lỗi nội dung: gửi agent sự kiện `pipe_fix`; quá 3 lần thì báo anh. Đăng xong: sự kiện `pipe_posted` để hẹn FB/TikTok.
- Đang có bài trong dây chuyền thì vòng agent bỏ qua bước Sản xuất (0 token). Tắt máy giữa chừng: tick sau nối tiếp; bước đăng tìm trên kênh trước để không đăng trùng.
- Xem `pipeline.py status`, sổ `state/pipeline.json`, nhật ký `state/pipeline.log`. Sửa kịch bản hoặc dựng lại sau nghiệm thu → phải nghiệm thu lại, `upload.py` từ chối bản chưa nghiệm thu.
- Dựng tay (sửa bộ dựng): `tools/render.py start|wait`.

## Trang theo dõi trên máy

`agent.py web` mở trang **http://127.0.0.1:8765** (chỉ máy này xem được). Trang tự làm mới 15 giây một lần.
3 trang (thanh trên cùng):
- **Agent** (`#agent`, trang chính): vòng đang chạy mở sẵn; vòng cũ thu gọn thành 1 dòng (5 chấm ✓ ⟳ ✖ ⚠ ○), bấm để mở. Chỉ tải 5 vòng gần nhất + 10 lần chạy ngoài vòng, nút **Xem thêm** tải thêm (`/api/state?r=&l=`). Mỗi việc: các bước đã làm, kết quả, đầu ra (commit, tệp đổi), lượt, chi phí.
- **Lịch sắp tới** (`#lich`): việc agent đã hẹn (giờ, còn bao lâu) + lịch đăng bài đọc từ `content/calendar.md`, lọc **Chưa đăng / Tất cả**.
- **Tài liệu** (`#tailieu`): bản tin Marketing, bảng việc PM, việc dở, lịch đăng, nghiên cứu — hiện dạng markdown.

Nút trên trang (chỉ đụng hàng đợi của agent, rồi chạy 1 tick ngay — không chờ 15 phút):
- **Chạy việc tiếp ngay** (khi đang nghỉ giữa vòng): bỏ thời gian nghỉ, chạy việc kế tiếp luôn.
- **Dừng agent / Bật lại agent** (anh thêm 12/12/2026): Dừng → ghi `paused` vào bảng `kv`; mọi lần `tick` (Task Scheduler 15 phút) thoát ngay, không mở Claude; việc đang chạy dở được làm cho xong rồi đứng yên (không giết giữa chừng để khỏi đăng dở). Các nút khác bị khoá khi đang dừng. Bật lại → xoá cờ và chạy 1 tick ngay.
- Việc **✖ lỗi / ⚠ bị ngắt**: trang ghi agent sẽ tự làm gì (tự thử lại lúc mấy giờ, tự nối lại), kèm nút **Chạy lại ngay** và **Bỏ qua, đi tiếp** (vòng sang việc kế).
- Mỗi lần bấm được ghi vào sổ tiến độ (`👆 Anh bấm …`). Trang chặn lệnh từ trang web khác (cần header riêng + đúng Host/Origin).

Trang tự đồng bộ từ `memory/progress.md` mỗi lần mở, nên lần chạy chết giữa chừng vẫn hiện đúng kết quả.
Dữ liệu nằm trong `state/agent.db` (bảng `rounds`, `runs`, `notes`). Mã: `serve()` trong `tools/agent.py` + `tools/dashboard.html`.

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

## Tiết kiệm token (09/12/2026)

- **Ngân sách token (10/12/2026, anh: hạn mức tuần đặt lại 04:00 thứ Năm, khung phiên 5 giờ dùng chung với anh):** agent cộng `cost` các phiên từ 04:00 thứ Năm gần nhất. Vượt `AGENT_WEEK_USD` (mặc định 105, trả về mức trước 26/12 ngày 01/01/2027) thì dừng mọi bước của vòng tới lần đặt lại. 5 giờ gần nhất đã tiêu ≥ `AGENT_5H_USD` (mặc định 8, trả về mức trước 26/12 ngày 01/01/2027) thì tạm dừng, chừa khung cho anh. Mức ngày = phần tuần còn lại chia đều số ngày còn lại: vượt mức ngày thì chỉ còn làm bài (`content_make`), vượt gấp đôi thì dừng tới hôm sau. Mỗi ngày nhắn anh 1 lần khi bắt đầu tiết kiệm. Việc anh giao (`say`) và hẹn giờ không bị chặn. Số liệu và bình luận chạy cách nhau 12 giờ.

Đo vòng 2: 5 việc tốn ≈ $4 (giá API), mỗi phiên mở ra đã nặng sẵn ~57K token (khung hệ thống + toàn bộ tool), mà phần lớn việc trong vòng không có gì làm (0 bình luận, lịch đủ bài, xu hướng vừa xem 1 tiếng trước).
- **Cửa chặn 0 token** (`gate()` trong `tools/agent.py`): trước khi mở Claude, Python tự kiểm. Không có việc thật → ghi `⏭ Bỏ qua … (0 token)` và vòng đi tiếp.
  - **Marketing đi qua `tools/scout.py` trước (21/12/2026, anh: tiết kiệm token tối đa để dựng video):** script gom số liệu YouTube (API, 6 giờ/lần), tiêu đề tin AI 7 ngày (Google News, không dùng model; Claude tự chọn; 12 giờ/lần), bình luận YouTube → ghi `docs/scout/*.md` + brief. Claude chỉ mở khi script báo `CLAUDE:` (ứng viên thắng cần số Studio, bình luận cần trả lời), khi lịch < 12 ý, hoặc theo nhịp: Xu hướng + Số liệu 1 lần/tuần (168 giờ: đọc tab Nghiên cứu Studio, FB/IG/TikTok), Bình luận 72 giờ (FB/IG/TikTok). Script lỗi → để Claude làm như cũ.
  - Tối ưu: 1 lần/20 giờ.
  - **Model theo việc (21/12/2026, anh duyệt, học sơ đồ AI SDLC):** Bình luận + Số liệu chạy **Haiku** (`LIGHT_KINDS`, team Marketing `model: inherit` theo PM); Haiku hỏng thì lần thử lại tự về Sonnet. Xu hướng, dựng, tối ưu giữ Sonnet.
  - **Soát kịch bản trước khi dựng:** `render.py start` gọi `tools/review_script.py` — phiên Claude MỚI, Haiku, không tool, cwd ngoài repo, chỉ đọc kịch bản + luật rồi BÁO lỗi (không sửa), ~$0.04/bài, kết quả nhớ theo nội dung tệp. Lần đầu có lỗi → chặn (mã 3) để sửa; lần sau chỉ cảnh báo; soát lỗi/hết lượt → không chặn.
  - Sản xuất (4 bài/ngày): bài chưa hẹn giờ sớm nhất còn xa hơn 36 giờ (`MAKE_AHEAD_H`) và đã có kịch bản → bỏ qua.
  - Xu hướng chạy sớm (cách lần trước ≥ 24 giờ, `TREND_LOW_H`) khi lịch còn < 12 ý tưởng phía trước (`IDEAS_MIN`).
  - Anh bấm **Chạy lại ngay / Chạy việc tiếp ngay** trên trang theo dõi → không chặn lần đó.
- **Phiên gọn** (`LEAN`): `--tools` chỉ những tool agent dùng, `--strict-mcp-config`, `--disable-slash-commands` → ngữ cảnh nền ~57K → ~37K (có Chrome).
- Sửa ngưỡng: `STAGE_MIN_H` trong `tools/agent.py`.

## Xem trên điện thoại (cùng Wi-Fi nhà)

Trang theo dõi nghe ở mọi card mạng, nhưng máy khác phải có mã bí mật: mở 1 lần `http://<IP máy>:8765/?k=<mã>` (mã ở `state/web_key`, không commit; `agent.py web` in sẵn link) → điện thoại lưu cookie 1 năm. Tường lửa Windows chỉ mở cổng 8765 cho mạng nội bộ (luật "AI Dung Ngay - trang theo doi (LAN)"). Đổi mã: xoá `state/web_key` rồi khởi động lại task AI-Dung-Ngay-Web.
