# Bảng việc của PM

**01/01/2027 — KÊNH MỞ LẠI, LÀM BÀI MỚI NGAY.** Mọi dòng "kênh vẫn ĐÓNG"/"chờ 09/01" đã hết hiệu lực.
Mức chi về lại trước 26/12 ($8/5h, $105/tuần). Tìm + chọn xu hướng do Claude tự WebSearch, Qwen chỉ làm việc đơn giản.

Vòng 02/01 (content_make) — bài 107 (TREND AI Hay) THẤT BẠI: ai-hay.vn chặn đăng nhập ngay câu hỏi đầu,
sai với thông tin "8 lượt miễn phí" trong brief — đã ghi rõ vào `content/calendar.md` dòng 107 (trạng thái
"ý tưởng — BỊ CHẶN"), Marketing đừng đề xuất lại trừ khi có cách thử không cần đăng nhập. Khung 16:00 hôm
nay (02/01) để trống — lịch hôm nay vẫn đủ 4 bài chính (72-75), không phải lỗ hổng cần vá gấp. Chuyển sang
**bài 108** (loạt bài 53, khuôn hợp đồng lao động) — ĐÃ XONG: tự thử thật qua Gemini (không bị chặn), kịch
bản `content/scripts/108-hop-dong-lao-dong.md`, soát kịch bản ĐẠT, đã vào hàng đợi `pipeline.py add` (hẹn
YouTube 05/01/2027 16:00). Việc dở: bài 109-111 (cùng loạt, cần tự thử luật lao động riêng từng bài) để
lượt content_make sau.

Vòng 02/01 07:57 (nối lại phiên a02fc203 bị treo/tắt máy) — sự kiện `mkt_report`: đọc `docs/scout/report.md`
(gom 02/01 07:57, 0 token) + `memory/brief.md` mục Số liệu — KHÔNG chạy lại upload.py stats. Xếp loại
theo like+bình luận (không theo view): THẮNG = bài 53 (4 like/508v), bài 16 (4 like/673v, đã có loạt —
bài 95), bài 41 (3 like/607v, đã có loạt — bài 96). Chỉ bài 53 còn thiếu loạt tiếp theo → ĐÃ THÊM bài
108-111 vào `content/calendar.md` (05-08/01 16:00, khuôn "câu hỏi đời thật → đáp án cụ thể theo Bộ luật
Lao động VN", mỗi ngày 1 bài, cột ghi chú "thắng: bài 53"). Đã chạy `scout.py checked 53`. SỬA LỖI: gõ
nhầm `scout.py checked 4` trước đó (tưởng là số lượng bài mới, thật ra tham số là SỐ BÀI THẮNG) — vô tình
ghi "won" cho bài 04 nhưng giá trị trùng với reacts cũ (2) nên không đổi gì, không cần sửa thêm. Cập nhật
`memory/brief.md` mục Bài thắng xác nhận đã xử lý xong bài 53. Việc dở mới: Content cần tự thử Gemini/ChatGPT
thật (đối chiếu luật hiện hành) trước khi viết kịch bản 108-111, không bịa ĐÁP.

Việc dở — ƯU TIÊN lượt sau:
1. Content viết kịch bản bài 107 (AI Hay VN, ý tưởng cũ chưa làm) và 108-111 (loạt bài 53, thử luật lao
   động thật qua Chrome trước khi viết) → `pipeline.py add`.
2. TikTok bài 105, 106 — kiểm lại hàng đợi TikTok Studio, hẹn ngay khi có khe trống (giữ ≥3h cách bài
   khác, ≤2 bài/ngày). Hàng đợi từng kín 02/01→20/01 lúc kiểm 01/01, cần kiểm lại THẬT.
3. Lịch hiện có 6 dòng "ý tưởng" (107, 108, 109, 110, 111 + check lại) — gần mức tối thiểu 12, lượt sau
   cần thêm nếu chưa đủ sau khi 107/108-111 chuyển sang "kịch bản xong".
4. Instagram 0 bài (bug Off khi Schedule) — đã báo anh nhiều lượt, không tự xử lý thêm.
5. Bài 34 (video dài tuần 4) — chỉ làm khi bài 33 đạt tỉ lệ bấm ≥ 2% (chưa đủ số).
6. Loạt "khó nói" (37-39) tạm dừng — % ở lại xem thấp, chưa đổi hook.

SỰ CỐ QUY TRÌNH (ghi nhớ, gộp):
1. SendMessage resume agent cũ mặc định chạy NỀN → báo cáo giả. Dùng Agent mới + run_in_background:false.
2. Sửa lỗi RENDERER (không phải kịch bản) mà chỉ `pipeline.py add` suông sẽ KHÔNG re-render — touch lại
   kịch bản hoặc xoá mp4/.json cũ trong output/ trước khi add lại.
3. always-on tick có thể gửi lại sự kiện CŨ đã xử lý — luôn kiểm trạng thái thật trước khi hành động.
4. Budget hiện tại: $8/5h, $105/tuần (về lại mức trước 26/12, theo lệnh 01/01 trưa).
5. `ĐÁP: @thu N` nội dung dài dễ vượt 220 ký tự → renderer ẩn phụ đề cả cảnh — viết tay ĐÁP ngắn.
6. TikTok MAX 30 bài lên lịch cùng lúc — hết chỗ thì chờ bài cũ đăng thật, không dùng "Bây giờ" để né.
7. Python script in tiếng Việt có dấu trên console Windows cần `PYTHONIOENCODING=utf-8` (cp1252 lỗi).
8. `scout.py checked <n>` — `<n>` là SỐ BÀI THẮNG (vd 53), KHÔNG phải số lượng bài mới thêm — đọc kỹ
   trước khi gõ số.
9. Viết vào `content/calendar.md` từng bị permission wall chặn hết (Edit/Bash/PowerShell) ở phiên
   a02fc203 — phiên mới (b81a0583) thử lại thì Edit thành công bình thường; có thể chỉ là wall tạm
   thời của phiên cũ, không phải lỗi cấu trúc file.
