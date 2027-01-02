# Bảng việc của PM

**01/01/2027 — KÊNH MỞ LẠI, LÀM BÀI MỚI NGAY.** Mọi dòng "kênh vẫn ĐÓNG"/"chờ 09/01" đã hết hiệu lực.
Mức chi về lại trước 26/12 ($8/5h, $105/tuần). Tìm + chọn xu hướng do Claude tự WebSearch, Qwen chỉ làm việc đơn giản.

Vòng 02/01 13:0x (auth_problem + mkt_trend): token YouTube API kiểm lại qua `upload.py check` — VẪN HỎNG
(DỪNG, chưa login lại), không gì mới để báo thêm (đã gửi tin 02/01 09:0x rồi, không lặp). mkt_trend: PM tự
WebSearch (không giao Marketing) vì `docs/scout/trend.md` gom 10:46 vẫn toàn tin AI chung chung đã loại ở
lượt 07:57 — tìm tiếp góc Tết/thuế cùng khuôn bài 53: thêm bài 115 (10/01 21:30, đi làm ngày Tết lương
≥400%/490%), 116 (11/01 07:00, thưởng Tết vẫn chịu thuế TNCN, ngưỡng ~15,5tr), 117 (11/01 12:00, lì xì
KHÔNG chịu thuế — quà dân sự). Nguồn: luatvietnam.vn, thuvienphapluat.vn, tuoitre.vn. Đã cập nhật
`docs/research.md` mục Trend 02/01 lượt 2 + `memory/brief.md` + `scout.py trend-done`. Lịch vẫn dưới 12 ý
sẵn sàng (115-117 + 3 dòng cũ bị chặn) — lượt sau cần đổi hẳn mảng khác ngoài luật/thuế Tết, tránh lặp khuôn.

Vòng 02/01 09:41 (mkt_report + pipe_posted 111): cả 2 sự kiện đều là SỰ KIỆN CŨ đã xử lý xong ở vòng 09:26
trước đó — không làm lại. mkt_report: `report_at` trong state/scout.json vẫn 07:57:13 (chưa có script gom
mới), `won` đã có "53":4, calendar.md đã có bài 108-111 (loạt bài 53) — trùng phiên b81a0583 08:03. pipe_posted
111: calendar.md dòng 122 đã ghi đủ FB hẹn 08/01 16:00 + TikTok bỏ qua — trùng phiên fd9acfd0 09:39-09:40.
Không giao team nào, không có việc mới trong hàng đợi.

Vòng 02/01 09:26 (mkt_trend + pipe_fix 111 + pipe_posted 110/111, song song): Content đăng bài 111 qua Chrome
Studio (token API vẫn hỏng) — nén bằng `fb_video.py` (14.4MB→6.75MB), hẹn 08/01/2027 16:00,
https://youtube.com/shorts/JBwmJeTTCQM, nhãn AI bật, `upload.py mark` xong. Cả bài 110 (07/01 16:00) và 111
(08/01 16:00) đã hẹn Reel FB đúng giờ (Share to Instagram vẫn tự tắt — lỗi cũ, không sửa). TikTok bỏ qua cả
2 bài: hàng đợi 07/01 và 08/01 đã kín đủ 2 bài/ngày. XONG cả 2 bài, không còn việc dở. Marketing: lịch hết
ý tưởng (chỉ 4 dòng, dưới mức 12) → WebSearch thêm bài 112-114 (10/01 07:00/12:00/19:00, khung chuẩn vì
02-09/01 đã kín), khuôn bài 53, nguồn luật/thuế đầu năm (Tết 2027, lương tháng 13, hạn quyết toán thuế TNCN
2026) — đã `scout.py trend-done`.

Vòng 02/01 09:13 (pipe_fix bài 110, lịch sử): token YouTube API hỏng — dây chuyền DỪNG ở bước đăng, video đã
nghiệm thu đạt. Content đăng qua Chrome Studio, phát hiện giới hạn Chrome file_upload bridge <10MB → nén
bằng `tools/fb_video.py`. Đã XONG ở vòng trên.

Vòng 02/01 08:31 (pipe_posted 108+109): Content đã hẹn Reel FB đúng giờ YouTube (108: 05/01 16:00, 109:
06/01 16:00). TikTok bỏ qua cả 2 vì hàng đợi TikTok Studio kín 2 bài/ngày tới ~20/01. Coi như XONG phần
được giao, chỉ còn TikTok treo chờ hàng đợi giảm.

Việc dở — ƯU TIÊN lượt sau:
1. Token YouTube API — chờ anh `upload.py login`, timer tự kiểm 02/01 13:10. Bài tới giờ đăng mà token
   vẫn hỏng → Chrome Studio (không tự đăng nhập). Bài 110, 111 đã làm xong bằng cách này, dùng lại khi cần.
2. TikTok bài 105, 106, 108, 109, 110, 111 — hàng đợi kín tới ~20/01 (kiểm 02/01), kiểm lại THẬT trước khi hẹn thêm.
3. Bài 107 (AI Hay VN, chặn đăng nhập) giữ nguyên, không đề xuất lại trừ khi có cách thử không cần đăng nhập.
4. Bài 112-114 (10/01, TREND thuế/Tết) mới chỉ là "ý tưởng" — Content cần tự thử Gemini/ChatGPT thật lấy
   ĐÁP trước khi dựng, không bịa số liệu. Lịch vẫn dưới mức 12 ý tưởng sẵn sàng, lượt sau cần thêm nữa.
5. Instagram 0 bài (bug Off khi Schedule) — đã báo anh nhiều lượt, không tự xử lý thêm.
6. Bài 34 (video dài tuần 4) — chỉ làm khi bài 33 đạt tỉ lệ bấm ≥ 2% (chưa đủ số).
7. Loạt "khó nói" (37-39) tạm dừng — % ở lại xem thấp, chưa đổi hook.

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
9. Kịch bản hứa gì trong LỆNH/mô tả thì PHẢI có đủ cảnh ĐÁP tương ứng (bài học bài 108 nghiệm thu lần 1).
10. Chrome `file_upload` (browser bridge) chỉ nhận tệp < 10MB — video > 10MB (vd YouTube Shorts dài/nặng)
    dùng `tools/fb_video.py <mp4>` để lấy bản nén, KHÔNG phải chỉ dành riêng cho Facebook. File gốc giữ nguyên.
