# Bảng việc của PM

Vòng 26/12 17:4x — sự kiện mkt_trend (calendar chỉ còn 2 dòng "ý tưởng" chưa bị chặn: bài 95, 96 — dưới
mức ≥12 luật CLAUDE.md, nên gate "lịch sắp hết ý" cứ bật lại dù vừa làm sáng nay). Giao team Marketing
ĐÃ CHỈNH TRỌNG TÂM: không lặp WebSearch/Chrome Studio (đã làm đủ sáng 26/12), chỉ mỏ lại brief.md +
docs/scout/trend.md tìm ý chưa dùng + thử 1 tin mới (Windows Paint Generative Erase). Kết quả ĐÃ XÁC
NHẬN THẬT (diff thật, không chỉ lời báo cáo):
- content/calendar.md +4 dòng "ý tưởng": bài 97 (08/01 07:00, Paint Xoá sáng tạo — tự thử app Paint thật
  trên máy, free, không cần tài khoản), 98 (08/01 12:00, Gemini Notebook Flashcards, nối 23), 99 (08/01
  19:00, Nano Banana tách nền ảnh bán hàng, nối 08/20), 100 (08/01 21:30, Gemini Skills mẫu biên bản, nối 47).
- memory/brief.md: đánh dấu 3 ý trend cũ đã dùng (khỏi đề xuất lại); docs/research.md mục Trend cập nhật lượt 2.
- Lịch "ý tưởng" sẵn sàng: 2 → 6 (95, 96, 97, 98, 99, 100) — vẫn DƯỚI 12, cần thêm ở lượt mkt_trend/content kế.

Việc dở — ƯU TIÊN lượt sau:
1. Vẫn cần thêm ~6 dòng "ý tưởng" nữa để đạt ≥12 (gate sẽ tiếp tục nhắc mỗi tick tới khi đủ).
2. Bài 95-100 mới là "ý tưởng" — Content cần viết kịch bản rồi `pipeline.py add` (chưa làm, việc của content_make).
3. Instagram vẫn 0 bài (bug auto-share cũ) — không gấp. TikTok 0 view toàn bộ bài cũ — đã báo anh nhiều lượt.
4. Event #354 (inbox, "failed", 13/12) — chỉ đạo cũ về Sản xuất trễ bài 16-18/21 + TikTok bài 13/14/35/...;
   ĐÃ SUPERSEDED (pipeline giờ ở bài 93-100, TikTok đã resume và cập nhật nhiều lần sau đó) — bỏ qua, không xử lý lại.

SỰ CỐ QUY TRÌNH (ghi nhớ, gộp):
1. SendMessage resume agent cũ mặc định chạy NỀN → báo cáo giả. Luôn dùng Agent mới + run_in_background:false,
   và LUÔN kiểm progress.md/calendar.md/file thật trước khi tin báo cáo của team (không chỉ note hay "xong" —
   câu trả lời cuối có chữ "đang chờ/sẽ tiếp tục" là CHƯA xong, phải giao lại ngay trong cùng lượt).
2. Sửa lỗi RENDERER (không phải kịch bản) mà chỉ `pipeline.py add` suông sẽ KHÔNG re-render (mtime kịch bản
   không đổi) — phải `touch` lại kịch bản hoặc xoá mp4/.json cũ trong output/ trước khi add lại.
3. always-on tick có thể bắt cùng 1 sự kiện trước khi PM kịp giao tay — không phải lỗi, chỉ là 2 lượt Agent
   chạy nối tiếp cùng phiên. Kiểm progress.md xem phiên nào đã thực sự làm trước khi giao lại lần 2.
4. Budget đã nâng 26/12 (anh duyệt): 8→20$/5h, 105→200$/tuần. Ghi chú progress.md cũ nói "$10.1 (mức $8)"
   là TRƯỚC khi nâng mức — đọc tools/agent.py WINDOW_USD/WEEK_USD để biết mức THẬT hiện tại, đừng tin số cũ.
5. Gate "lịch sắp hết ý" (calendar < 12 dòng "ý tưởng" chưa bị chặn) ghi đè mức tối thiểu 168h/tuần của
   mkt_trend — mkt_trend có thể bật lại nhiều lần/ngày khi lịch mỏng, đây là ĐÚNG THIẾT KẾ, không phải lỗi lặp.
