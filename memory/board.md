# Bảng việc của PM

**01/01/2027 — KÊNH MỞ LẠI, LÀM BÀI MỚI NGAY.** Mọi dòng "kênh vẫn ĐÓNG"/"chờ 09/01" đã hết hiệu lực.
Mức chi về lại trước 26/12 ($8/5h, $105/tuần). Tìm + chọn xu hướng do Claude tự WebSearch, Qwen chỉ làm việc đơn giản.

Vòng 01/01 11:54 — sự kiện `mkt_trend`: lịch đã kín 4 khung/ngày tới bài 104 (09/01/2027 21:30), hết sạch
"ý tưởng" phía sau. PM tự WebSearch (không giao Marketing — việc tìm trend giờ là của Claude):
24 tiêu đề `docs/scout/trend.md` hầu hết tin AI chung chung. Loại 2 ứng viên: Gemini Ask Maps+Ask Music
(phải chuyền tay 2 app di động, không demo web được — giống lý do loại CarPlay/Mac trước); Gemini
Student Offer (hạn nhận ưu đãi đã qua 31/12/2026). ĐÃ THÊM 3 dòng ý tưởng: bài 105+106 (Gemini Canvas —
infographic & slide thật, free mọi gói, web gemini.google.com) và bài 107 (AI Hay — app Việt, 8 lượt
free chưa đăng nhập), khung 10/01/2027 07:00/12:00/19:00. Cập nhật `docs/research.md` mục Trend
01/01/2027 + `memory/brief.md`. Chạy `scout.py trend-done`. Cả 3 bài CHƯA tự thử qua Chrome — Content
phải tự thử khi viết kịch bản, không bịa ĐÁP.

Vòng 01/01 12:00 — sự kiện `content_make`: giao Content viết kịch bản bài 105, 106 (TREND 01/01, Gemini
Canvas, ưu tiên vì là TREND mới nhất còn giờ đăng tương lai; bỏ qua 37-39 tạm dừng và 34 chờ số liệu).
Content đã tự thử Gemini Canvas THẬT qua Chrome (infographic + xuất file Google Slides thật,
docs.google.com/presentation/d/1A6TQSat2R7yMtU9IsYXKfbITjyh2U-ouq_eYhSqHEt8), viết
`content/scripts/105-bao-cao-thanh-infographic.md` + `106-slide-thuyet-trinh-xuat-file.md`, cả 2
`pipeline.py add` trả mã 0 (ĐẠT) — đã vào hàng chờ dây chuyền (`pipeline.py status` xác nhận: 105 "đang
chạy · thử câu lệnh", 106 "chờ chạy"). Không cần làm gì thêm, chờ dây chuyền tự báo xong/hỏng.

Vòng 01/01 14:xx — sự kiện `pipe_posted` bài 105, 106 (đã lên YouTube, nghiệm thu đạt): giao Content làm
Reel FB (xong cả 2, đúng giờ YouTube 03/01 16:00 và 04/01 16:00, IG Off do bug cũ) + TikTok. TikTok
BỊ CHẶN: hàng đợi TikTok Studio đã kín 2 bài/ngày liên tục 02/01 → ~20/01/2027 (~38 bài đã hẹn), vượt
trần 30 bài đang hẹn cùng lúc (board mục "SỰ CỐ" #7) và vượt cửa sổ hẹn 10 ngày của TikTok — Content
đã đúng khi KHÔNG tự dồn/xoá hàng cũ hay hẹn vượt trần. Quyết định PM: để TikTok bài 105, 106 chờ
hàng đợi tự giảm (bài cũ tới ngày đăng thật, trần tụt xuống) — lượt sau kiểm lại TikTok Studio trước khi
thử hẹn. Không báo anh (đúng luật đã biết, không phải lỗi mới).

Việc dở — ƯU TIÊN lượt sau:
0. TikTok bài 105, 106 — kiểm lại hàng đợi TikTok Studio, hẹn ngay khi có khe trống (giữ ≥3h cách bài
   khác, ≤2 bài/ngày).
1. Bài 107 (AI Hay VN) vẫn "ý tưởng" — Content viết kịch bản + `pipeline.py add` lượt sau, tự thử AI Hay
   thật (quota free 8 lượt chưa đăng nhập).
2. Lịch chỉ còn 1 dòng ý tưởng sẵn sàng (bài 107) sau khi 105/106 vào dây chuyền — cần thêm tiếp để giữ
   ≥12 dòng (luật calendar.md) khi vòng sau có thời gian; ưu tiên bài 53 làm loạt tiếp (câu hỏi đời thật
   → đáp án cụ thể) nếu còn trend hợp.
3. Instagram 0 bài (bug Off khi Schedule) — đã báo anh nhiều lượt, không tự xử lý thêm.
4. Bài 34 (video dài tuần 4) — chỉ làm khi bài 33 đạt tỉ lệ bấm ≥ 2% (chưa đủ số).
5. Loạt "khó nói" (37-39) tạm dừng — % ở lại xem thấp, chưa đổi hook.

SỰ CỐ QUY TRÌNH (ghi nhớ, gộp):
1. SendMessage resume agent cũ mặc định chạy NỀN → báo cáo giả. Dùng Agent mới + run_in_background:false.
2. Sửa lỗi RENDERER (không phải kịch bản) mà chỉ `pipeline.py add` suông sẽ KHÔNG re-render — touch lại
   kịch bản hoặc xoá mp4/.json cũ trong output/ trước khi add lại.
3. always-on tick có thể gửi lại sự kiện CŨ đã xử lý — luôn kiểm trạng thái thật trước khi hành động.
4. Budget hiện tại: $8/5h, $105/tuần (về lại mức trước 26/12, theo lệnh 01/01 trưa).
5. `ĐÁP: @thu N` nội dung dài dễ vượt 220 ký tự → renderer ẩn phụ đề cả cảnh — viết tay ĐÁP ngắn.
6. upload.py mô tả có `< >` → lỗi 400 (đã fix, commit 29ff987).
7. TikTok MAX 30 bài lên lịch cùng lúc — hết chỗ thì chờ bài cũ đăng thật, không dùng "Bây giờ" để né.
8. Python script in tiếng Việt có dấu trên console Windows cần `PYTHONIOENCODING=utf-8` (cp1252 lỗi).
