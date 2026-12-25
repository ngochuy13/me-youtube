# Bảng việc của PM

Vòng 25/12 13:2x-14:xx — anh giao "chạy hết tốc lực": (1) Marketing thêm 12 ý 72-83 vào calendar cho
02-04/01/2027 — ĐÃ XONG, kiểm thật trong calendar.md (không trùng ý, không y tế/giảm cân/tài chính, ưu
tiên câu lệnh chữ thử ngay). (2) Content viết kịch bản + `pipeline.py add` theo PHẦN A trước, FB/TikTok
PHẦN B sau — ĐÃ XÁC NHẬN QUA `pipeline.py status` THẬT (không phải báo cáo giả):
  - Bài 70, 71: XONG đăng YouTube + FB hẹn cùng giờ + TikTok hẹn (70: 07/01 07:00, 71: 07/01 12:00, nhãn
    AI đã kiểm ON). Cả 2 đủ 3 nền tảng.
  - Bài 72, 73, 74: kịch bản mới + XONG đăng YouTube (pipeline tự dựng/nghiệm thu/hẹn giờ) — CÒN THIẾU
    FB Reel + TikTok (TikTok phải xếp từ 08/01/2027 07:00 trở đi vì 07/01 đã kín 2 bài do 70/71).
  - Bài 75 (NotebookLM gộp email dự án): còn "ý tưởng", cần kiểm bằng Chrome thật (không test được bằng
    try_prompt.py) — chưa viết kịch bản.

Việc dở — ƯU TIÊN lượt sau:
1. pipe_posted bài 72, 73, 74 → giao Content làm FB Reel (hẹn cùng giờ YouTube) + TikTok (bắt đầu từ
   08/01/2027 07:00, giữ nhịp ≤2 bài/ngày cách ≥3 tiếng, kiểm hàng đợi thật qua TikTok Studio trước khi xếp).
2. content_make tiếp: bài 75 (cần Chrome thật) rồi 76-83 theo đúng thứ tự, viết kịch bản + pipeline.py add,
   gối đầu nhiều bài trong khi dây chuyền chạy nền; FB/TikTok của các bài này dồn làm sau như lượt này.
3. Theo dõi pipe_fix nếu dây chuyền trả bài 75-83 về — tự sửa đúng chỗ nêu, add lại.

--- lịch sử ---
Vòng 25/12 09:0x-09:3x [dd60ee80] — dọn pipe_posted 63-66 + tiếp "làm liên tục" 68-69, xử lý pipe_fix mới.
- Giao Content (2 vòng song song, không đụng Chrome cùng lúc), đã KIỂM THẬT qua calendar.md/progress.md:
  1) pipe_posted bài 63/64/65/66: FB Reel hẹn cùng giờ YouTube (30/12 12:00·19:00·21:30, 31/12 07:00),
     nhãn AI bật, Share to Instagram Off do bug cũ (biết trước). TikTok kiểm lại hàng đợi thật trong Studio
     rồi xếp 03/01 12:00 · 04/01 07:00 · 04/01 12:00 · 05/01 07:00 (đúng nhịp 2/ngày ≥3 tiếng, không dồn).
     XONG cả 4 bài, calendar.md dòng 63-66 đã khớp.
  2) content_make: viết kịch bản + try_prompt.py + pipeline.py add cho bài 68 "ngân sách sắm Tết" và 69
     "việc dồn đầu năm ưu tiên theo hạn" — cả 2 ĐẠT lần đầu ở bước soát kịch bản.
- Trong lúc đó dây chuyền tự chạy xong bài 67 (YouTube hẹn 31/12 19:00, ybiFB3yofHc) — CHƯA có FB/TikTok,
  để lượt sau giao Content (như 63-66).
- PM tự xử lý 2 pipe_fix (không giao team, đúng luật "tự sửa chỗ nêu"):
  - Bài 68: nghiệm thu bắt lỗi AI cộng sai (4 khoản thực = 4,5tr, AI/lời đọc nói 5tr) → sửa lời đọc +
    mô tả nói rõ AI lệch nửa triệu, không sửa số tiền (giữ đúng câu trả lời AI thật đã lưu ở content/tested).
  - Bài 69: nghiệm thu bắt hook nói "mười việc" nhưng mẫu chỉ 5 việc → sửa hook + câu ĐỌC thành "5 việc
    dồn" / "Một câu lệnh, xếp xong việc dồn" (rút ngắn cho ≤2s theo lỗi soát kịch bản lần 1).
  - Cả 2 `pipeline.py add` lại ĐẠT, đang chờ dây chuyền dựng/nghiệm thu/hẹn giờ YouTube.

Việc dở — ƯU TIÊN lượt sau:
1. Bài 67: giao Content làm FB Reel (hẹn 31/12 19:00, cùng giờ YouTube) + TikTok (tiếp nhịp sau bài 66,
   tức từ 05/01/2027 12:00 trở đi — kiểm lại Studio thật trước khi xếp).
2. pipe_posted sẽ đến cho bài 68, 69 khi dây chuyền đăng YouTube xong — nhớ giao Content làm FB+TikTok.
3. Bài 70, 71 vẫn "ý tưởng", chưa viết kịch bản — Content làm tiếp theo chế độ làm liên tục (2-3 bài/vòng,
   kiểm pipeline.py status trước để tránh trùng việc). Sau 70-71, lịch dưới 12 dòng ý tưởng → báo Marketing
   thêm ý mới vòng tới.
4. Theo dõi nghiệm thu có xu hướng bắt lỗi "AI tính/đếm sai nhưng kịch bản khẳng định đúng" ở bài mới dùng
   số liệu cụ thể (68, 69) — Content nên tự đối chiếu kỹ số liệu thật trong content/tested/ trước khi viết
   ĐỌC/mô tả, đỡ tốn vòng pipe_fix.

--- lịch sử ---
Vòng 25/12 08:2x-09:0x — dọn hàng đợi tồn từ đêm 24/12 (pipe_fix 58/60 đã stale, không làm lại) + bài 63
giảm cân/calo bị chặn → thay ý mới + content_make 63-67, giao Content FB+TikTok bài 58/60/61/62.
Vòng 24/12 21:2x — pipe_posted bài 57 + 59 xong cả 3 nền tảng; dây chuyền tự chạy liên tục 58, 60-71 bắt
đầu từ 21:08, nhiều pipe_fix (bài 58, 60) + pipe_posted (bài 56-62) được PM/Content xử lý trước khi hết
lượt Claude 21:59-22:16 (tự nối lại 23:52).
SỰ CỐ QUY TRÌNH (ghi nhớ): SendMessage resume agent cũ mặc định chạy NỀN — nếu PM kết thúc lượt ngay thì
nhận báo cáo giả. Luôn dùng Agent mới + run_in_background:false, và LUÔN kiểm progress.md/calendar.md/file
thật trước khi tin báo cáo của team.
