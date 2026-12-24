# Bảng việc của PM

Vòng 24/12 20:2x — anh giao chạy tiếp (vượt mức ngày tối nay): Marketing thêm 4 ý tưởng MỚI vào
calendar.md dòng 56-59 (27-30/12 07:00, mỗi ngày 1 bài không dồn): 56 NotebookLM Bản đồ tư duy (PDF→mind
map, đã thử Chrome), 57 NotebookLM Truyện tranh (ghi chú→comic, tính năng mới, đã thử Chrome), 58 ảnh
menu nước ngoài→Gemini dịch món, 59 câu lệnh từ vựng tiếng Anh theo nghề (đã thử Qwen local). ĐÃ KIỂM THẬT
calendar.md khớp báo cáo.
Content viết đủ 4 kịch bản style:anim (56-59), mỗi bài add lần 1 bị mã 3 (thiếu chi tiết nhỏ), sửa đúng
chỗ rồi add lại ĐẠT cả 4. ĐÃ KIỂM THẬT `pipeline.py status`: bài 56 XONG, đã hẹn YouTube 27/12 07:00
(https://youtube.com/shorts/waL6E19FN-4, nhãn AI bật, $0.12); bài 57 đang nghiệm thu; bài 58, 59 đang chờ
dây chuyền tự thử câu lệnh (tested: CHƯA lúc add, dây chuyền tự chạy try_prompt). Dừng đúng ở 4 bài theo
anh giao, không làm thêm. Việc dở lượt sau: theo dõi `pipeline.py status 57/58/59` tới khi XONG/hẹn
YouTube xong thì mới sinh pipe_posted để Content hẹn FB/TikTok; nếu bài nào trả lỗi (pipe_fix) thì sửa
đúng chỗ nêu rồi add lại, không viết lại cả bài.

Vòng 24/12 17:01 — pipe_posted bài 30: giao Content hẹn Reel FB (24/12 21:30, IG Off — bug cũ) + TikTok
(30/12 12:00, 24-29/12 đã kín nhịp 2 bài/ngày). ĐÃ KIỂM THẬT calendar.md dòng 30 khớp báo cáo, commit
10e6140. XONG cả 3 nền tảng.

Vòng 24/12 ~16:4x — content_make bài 30 (ý tưởng dùng được cuối cùng sau khi 26/55 đã xong; 37-39/34 vẫn
chờ, không tự mở lại): PM viết kịch bản content/scripts/30-tro-ly-ca-nhan.md (gộp mẹo 30 ngày thành 1
câu lệnh "trợ lý cá nhân", style anim, theme neon — không trùng theme bài 52/20/27 lân cận), dời
calendar.md dòng 30 từ 15/12 (quá hạn) sang 24/12 21:30 (khung Shorts trống gần nhất). Content kiểm +
sửa 3 chỗ (GIỮ thời lượng câu lệnh dài, bớt khẳng định ĐỌC vì tested: CHƯA, thêm "Mẹo 30/30" + hứa mẹo
tiếp) rồi `pipeline.py add` ĐẠT lần 2 (lần 1 bị trả vì thiếu "Mẹo X/30" ở cảnh ket) — dây chuyền đang tự
thử câu lệnh/dựng/kiểm tra/nghiệm thu/hẹn giờ YouTube. Theo dõi: `pipeline.py status 30` ở lượt sau, nếu
KẸT thì bỏ qua làm bài khác (không giao team lại ngay).
Ứng viên kế tiếp khi có content_make mới: HẾT ý tưởng dùng được (30 vừa dùng) — lượt sau cần Marketing
tra xu hướng thêm hoặc mở lại 37-39/34 nếu có bằng chứng mới; chưa có thì để trống khung thay vì ép bài.

Vòng 24/12 ~11:2x — sự kiện pipe_posted bài 40 lặp lại (đã xử lý xong ở vòng trước): đối chiếu
calendar.md dòng 40 khớp đủ 3 nền tảng (YT 26/12 12:00, FB 26/12 12:00, TT 29/12 19:00) → BỎ QUA, không
giao team, không có việc mới trong vòng này.

Vòng 24/12 11:1x — xử lý sự kiện pipe_posted (bài 50) + phát hiện việc dở sót lại (bài 40, cũng đã lên
YouTube 26/12 12:00 nhưng chưa có FB/TT từ phiên trước):
- Bài 50 (YouTube hẹn 28/12 19:00, https://youtube.com/shorts/nhbk7hrdGbI) → giao Content: Reel FB hẹn
  28/12 19:00 (IG Off — bug cũ), TikTok hẹn 29/12 12:00 (28/12 đã kín: bài 54@12:00 + bài 55@19:00).
  ĐÃ KIỂM THẬT calendar.md dòng 50 khớp báo cáo. XONG cả 3 nền tảng.
- Bài 40 (YouTube hẹn 26/12 12:00, https://youtube.com/shorts/rIAv7qbI_Gk) → giao Content: Reel FB hẹn
  26/12 12:00 (IG Off — bug cũ), TikTok hẹn 29/12 19:00 (26/12 đã kín: bài 22+23; 29/12 12:00 vừa bị bài
  50 chiếm; cách bài 50 7 tiếng, đủ luật ≥3h). ĐÃ KIỂM THẬT calendar.md dòng 40 khớp báo cáo. XONG cả 3
  nền tảng.

Nhịp TikTok hiện tại (để lượt sau tránh trùng): 24/12 kín (bài20+29), 25/12 kín (bài16+51), 26/12 kín
(bài22+23), 27/12 kín (bài19+28), 28/12 kín (bài54+55), 29/12 kín (bài50@12:00 + bài40@19:00). TikTok
30/12 trở đi còn trống hoàn toàn.

Việc dở — ƯU TIÊN lượt sau:
1. Lịch vẫn có thể thiếu ý tưởng: 37/38/39 loạt "khó nói" tạm dừng (hook yếu, xem ghi chú dòng 37-39
   trong calendar.md), 34 chờ số liệu bài 33 (video dài, tỉ lệ bấm ≥2% mới làm), khung 25/12 19:00 còn
   trống trên lịch gốc (đã có bài 27 lấp).
2. TikTok bài 54 (28/12 12:00) còn CHỜ ANH quyết xoá/đăng lại bản lỗi cũ — đừng tự xử lý.
3. Rà lại các bài "đã hẹn giờ"/"đã đăng" khác xem có sót FB/TT như bài 40 vừa phát hiện không (việc dở
   từ phiên bị ngắt giữa chừng không phải lúc nào cũng tự sinh lại sự kiện pipe_posted).

--- lịch sử ---
Vòng 24/12 10:46 — pipe_fix (bài 55) + pipe_posted (bài 26): bài 55 sửa lỗi nghiệm thu (phụ đề trống +
hook dài), add lại SOÁT ĐẠT, hẹn YouTube 25/12 12:00; bài 26 hẹn Reel FB + TikTok 31/12 12:00. Cả 2 đã
kiểm thật khớp calendar.md.
Vòng 24/12 10:23 — content_make bài 55, 26: 2 kịch bản soạn xong, pipeline.py add thành công.
Vòng 24/12 08:08 — content_make bài 54 XONG (YouTube 25/12 07:00, FB 25/12 07:00, TikTok 28/12 12:00).
Vòng 24/12 07:59 — mkt_trend: chọn "Nhập bộ nhớ vào Gemini", thêm bài 54+55 vào calendar.md.
Vòng 22/12 trở về trước: xem lịch sử git (memory/board.md các commit cũ) nếu cần.
SỰ CỐ QUY TRÌNH (ghi nhớ): SendMessage resume agent cũ mặc định chạy NỀN — nếu PM kết thúc lượt ngay thì
nhận báo cáo giả. Luôn dùng Agent mới + run_in_background:false, và LUÔN kiểm progress.md/calendar.md/file
thật trước khi tin báo cáo của team.
