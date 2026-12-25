# Bảng việc của PM

Vòng 25/12 15:5x-16:0x — dọn sự kiện pipe_posted 83 (stale, đã xong từ trước), pipe_posted 77 (FB+TikTok),
pipe_fix 82 (theo dõi tới khi XONG) + content_make (lịch hết ý tưởng → giao Marketing). ĐÃ XÁC NHẬN QUA
calendar.md/`pipeline.py status` THẬT:
- Bài 83: calendar.md đã có đủ FB+TT từ vòng trước — sự kiện trong hộp thư là bản cũ, không làm lại.
- Bài 77: Content đăng xong FB Reel (hẹn 03/01 12:00, IG Off bug cũ) + TikTok (hẹn 13/01 07:00, nhãn AI
  kiểm bật thật). calendar.md dòng 77 đã cập nhật.
- Bài 82: `pipeline.py status 82` → XONG · đăng YouTube (link .../M4BTD0LNMpM) — lỗi dấu "*" lượt trước đã
  sửa ĐÚNG, không tái phát. Content đăng tiếp FB Reel (hẹn 04/01 19:00, IG Off bug cũ) + TikTok (hẹn 13/01
  12:00, nhãn AI kiểm bật thật). calendar.md dòng 82 đã cập nhật đủ 3 nền tảng.
- Hàng đợi TikTok hiện kín tới 13/01/2027 12:00 (bài 82, bài cuối cùng trong hàng chờ).
- Marketing thêm 8 ý tưởng mới bài 84–89, 91, 92 (bỏ số 90 vì đã dùng cho bài thử hoạt hình), xếp
  07:00/12:00/19:00/21:30 từ 05/01/2027 07:00 đến 06/01/2027 21:30, nhân rộng khuôn thắng bài 41 (ảnh→bảng)
  và bài 16/52 (tài liệu→câu hỏi tự kiểm) + vài góc mới (lỗi code, nấu ăn, mâm ngũ quả, dàn slide, CSKH,
  brainstorm viết tay). Ghi vào `memory/brief.md` mục 00 + calendar.md.

Việc dở — ƯU TIÊN lượt sau:
1. Content tiếp tục viết kịch bản bài 84 trở đi (chế độ làm liên tục), dùng ý tưởng Marketing vừa thêm.
2. Theo dõi lỗi Instagram auto-share (toggle "On"/bật lúc soạn nhưng tự tắt khi Schedule) — vẫn chưa rõ
   nguyên nhân, gần như mọi bài đều dính, cần Marketing/PM kiểm cách nối tài khoản trong Meta Business
   Suite khi rảnh (không gấp, không chặn đăng bài).
3. Lịch ý tưởng chỉ đủ tới bài 92 (~2 ngày) — lượt sau nếu Content tiêu hết, tra thêm ý mới.

--- lịch sử ---
Vòng 25/12 15:0x-15:1x — dọn pipe_posted 75,76,78,79,80,81,83 (FB+TikTok) xong cả 7 bài; pipe_fix 82 tìm
ra 2 lỗi code thật (regex ăn dấu *, cache render không re-run) — sửa + touch kịch bản + add lại lần 2.
Vòng 25/12 14:2x-15:0x — Content làm trọn 75-83 (9 kịch bản mới), phát hiện lỗi dựng bài 77 (dấu "ỉ").
Vòng 25/12 13:2x-14:2x — Marketing thêm 12 ý 72-83; Content làm trọn 70/71 (3 nền tảng) + viết mới 72-74.
Vòng 25/12 09:0x-09:3x — dọn pipe_posted 63-66 + content_make 68-69 + 2 pipe_fix (AI cộng sai, hook sai số).
Vòng 25/12 08:2x-09:0x — dọn hàng đợi tồn 24/12 + bài 63 giảm cân bị chặn → thay ý + content_make 63-67.
Vòng 24/12 21:2x — pipe_posted 57+59 xong 3 nền tảng; dây chuyền tự chạy 58,60-71 qua nhiều pipe_fix.
SỰ CỐ QUY TRÌNH (ghi nhớ): SendMessage resume agent cũ mặc định chạy NỀN — nếu PM kết thúc lượt ngay thì
nhận báo cáo giả. Luôn dùng Agent mới + run_in_background:false, và LUÔN kiểm progress.md/calendar.md/file
thật trước khi tin báo cáo của team.
SỰ CỐ QUY TRÌNH 2 (ghi nhớ, 25/12): sửa lỗi RENDERER (không phải kịch bản) mà chỉ `pipeline.py add` suông
sẽ KHÔNG re-render — `render.py` coi mp4 cũ "đã dựng xong" vì mtime kịch bản không đổi. Luôn `touch` lại
kịch bản (hoặc xoá mp4/.json cũ trong output/) trước khi add lại khi vừa sửa code dựng.
