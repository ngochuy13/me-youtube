# Bảng việc của PM

Vòng 25/12 16:1x — dọn pipe_posted 82 (stale, đã xong cả 3 nền tảng từ vòng trước — xác nhận qua
calendar.md dòng 82: YouTube+FB 04/01 19:00+TikTok 13/01 12:00) + content_optimize (brief.md mục 1-3 chỉ
nói đổi hook cho bài SAU, không có bài cũ nào cần sửa tiêu đề/mô tả → theo đúng nhánh "không có gì đáng
sửa thì viết kịch bản bài kế"). Giao Content viết trọn 8 bài 84–92 theo ý Marketing. ĐÃ XÁC NHẬN THẬT qua
calendar.md: cả 8 bài (84,85,86,87,88,89,91,92) đều "đã hẹn giờ" YouTube, có link video, giờ đăng
05/01 07:00 → 06/01 21:30. Link: 84 xpqerfmGRWk, 85 IYX8keiv3Zs, 86 c0Yv8vbFFUA, 87 tZttb0c_iYM,
88 P6hy_e4RS7I, 89 ia6h1XuxxJk, 91 i6bv7XOgalU, 92 Zr2E1VDrn4M.
Content tự sửa 3 chỗ lỗi phát hiện khi làm: bài 84 (câu lệnh thử thiếu 1 khoản → tổng sai, đã sửa gọn lại
đúng; mô tả lỡ ghi "Gemini" trong khi thử bằng Qwen local → sửa lại đúng model), bài 86 (câu trả lời AI
dính markdown code che bong bóng @thu → thêm "không dùng khối code" vào câu lệnh), bài 88 (Qwen 8B trả lời
sai khi hỏi rộng phong tục vùng miền — nhầm mãng cầu/đu đủ → thu hẹp câu hỏi, chỉ giữ 1 kết luận chắc chắn
đã kiểm, lời đọc nhắc tự kiểm thêm).

Việc dở — ƯU TIÊN lượt sau:
1. 8 bài 84-92 còn thiếu FB Reel + TikTok — dây chuyền sẽ tự gửi `pipe_posted` từng bài, Content hẹn tiếp
   theo đúng nhịp (TikTok ≤2 bài/ngày cách ≥3h, không đăng dồn).
2. Theo dõi lỗi Instagram auto-share (toggle "On"/bật lúc soạn nhưng tự tắt khi Schedule) — vẫn chưa rõ
   nguyên nhân, gần như mọi bài đều dính, cần Marketing/PM kiểm cách nối tài khoản trong Meta Business
   Suite khi rảnh (không gấp, không chặn đăng bài).
3. Lịch ý tưởng vừa tiêu hết tới bài 92 — lượt sau Marketing cần tra thêm ý mới nếu Content lại hết hàng.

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
