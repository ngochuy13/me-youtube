# Bảng việc của PM

Vòng 25/12 08:2x-09:0x [dd60ee80] — dọn hàng đợi tồn từ đêm 24/12 + tiếp "làm liên tục" 63-71.
- pipe_fix bài 58/60 (lần 1-3/3) trong hàng đợi đã STALE — phiên trước (cfef2cd5) tự sửa và dây chuyền đã
  đăng xong trước khi phiên này bắt đầu (xác nhận qua pipeline.py status + progress.md). Không làm lại.
- PM tự sửa calendar.md dòng 62: mô tả cũ "phục chế ảnh cũ" sai, đổi đúng thành "3 concept chụp ảnh Tết"
  khớp video thật đã đăng (youtube.com/shorts/DTaNu9awnig).
- [user] Bài 63 "giảm cân/calo" bị chặn (tư vấn sức khoẻ, trái CLAUDE.md mục 2) → giao Content bỏ hẳn,
  thay ý mới. Từ nay cấm hẳn đề tài giảm cân/calo/sức khoẻ/đầu tư, không chỉ riêng bài 63.
- Giao Content (2 vòng song song, không đụng Chrome cùng lúc):
  1) pipe_posted bài 58/60/61/62: FB Reel hẹn cùng giờ YouTube (29/12) + TikTok (tự kiểm Studio thật,
     xếp 1-3/1/2027 vì 25/12-1/1 đã kín 2 bài/ngày) — XONG cả 4 bài, đã kiểm thật calendar.md khớp.
  2) content_make: bài 63 (ý mới "agenda họp chia phút", pC81BGv4PLo) + 64 "dọn nhà Tết" (5X0p-Ql-UC0) +
     65 "caption bán hàng 3 giọng" (HhztXDelg4w) — cả 3 đã hẹn YouTube 30/12. Sau đó thêm vòng 66
     "flashcard ôn cách quãng" (l59Ezxe0XVI, đã hẹn 31/12 07:00) + 67 "nguyên liệu còn lại → món ăn"
     (đổi từ "ảnh tủ lạnh" vì không có ảnh thật để thử, theo tiền lệ bài 62; đang dựng, chưa có link).
- Đã kiểm THẬT mọi báo cáo team qua pipeline.py status + progress.md trước khi tin (không có sai lệch).

Việc dở — ƯU TIÊN lượt sau:
1. Bài 67: chờ dây chuyền xong (status lúc kết thúc vòng: "đang chạy · dựng video"). Xong thì tự sinh
   pipe_posted — giao Content làm FB+TikTok như các bài trước.
2. pipe_posted sẽ đến cho bài 63, 64, 65, 66 (và 67) khi dây chuyền đăng YouTube xong — nhớ giao Content
   làm FB+TikTok, TikTok tiếp tục xếp từ 3-4/1/2027 trở đi (nhịp 2 bài/ngày, ≥3 tiếng, không dồn).
3. Bài 68, 69, 70, 71 vẫn "ý tưởng", chưa viết kịch bản — Content làm tiếp theo chế độ làm liên tục,
   mỗi vòng 2-3 bài, kiểm pipeline.py status trước để tránh trùng việc.
4. Lịch vẫn đủ ≥12 dòng ý tưởng phía trước (68-71 + sau đó); chưa cần Marketing thêm ý mới ngay.

--- lịch sử ---
Vòng 24/12 21:2x — pipe_posted bài 57 + 59 xong cả 3 nền tảng; dây chuyền tự chạy liên tục 58, 60-71 bắt
đầu từ 21:08, nhiều pipe_fix (bài 58, 60) + pipe_posted (bài 56-62) được PM/Content xử lý trước khi hết
lượt Claude 21:59-22:16 (tự nối lại 23:52).
SỰ CỐ QUY TRÌNH (ghi nhớ): SendMessage resume agent cũ mặc định chạy NỀN — nếu PM kết thúc lượt ngay thì
nhận báo cáo giả. Luôn dùng Agent mới + run_in_background:false, và LUÔN kiểm progress.md/calendar.md/file
thật trước khi tin báo cáo của team.
