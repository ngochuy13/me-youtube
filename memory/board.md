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

Việc dở — ƯU TIÊN lượt sau:
1. Bài 105-107 mới chỉ "ý tưởng" — Content viết kịch bản + `pipeline.py add`, tự thử Canvas/AI Hay thật.
2. Lịch chỉ còn 3 dòng ý tưởng sau bài 104 — cần thêm tiếp để giữ ≥12 dòng (luật calendar.md) khi vòng
   sau có thời gian; ưu tiên bài 53 làm loạt tiếp (câu hỏi đời thật → đáp án cụ thể) nếu còn trend hợp.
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
