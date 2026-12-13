# Bảng việc của PM

Vòng 13/12 09:xx — xong: mkt_trend (Gemini Tasks free/VN tự trả lời email, khớp khuôn KHÓ NÓI) + check_stats/mkt_report (bài 01/04/07 + toàn kênh). Đã cập nhật docs/research.md + brief.md.

**SỬA LẠI kết luận "bài thắng" 12/12 (quan trọng):** bài 13/14/15 (loạt KHÓ NÓI) view cao (81–210 YT, 104–222 FB) nhưng **% ở lại xem YouTube chỉ 4,8–6,6%** — kém hơn cả bài 04 (8,5%). FB cùng chiều: TB xem 2–4 giây, gần 0 tương tác. View cao do thuật toán đẩy rộng để test ("Đề xuất" 90–98% traffic), KHÔNG phải hook giữ chân tốt. Đã `send` báo anh.

**Hành động cho Content — ưu tiên cao:** bài 35 (19:00 hôm nay 13/12) vẫn "ý tưởng", chưa làm. Khi làm: KHÔNG copy khung 2 giây đầu kiểu bài 13-15 (chỉ hiện tin nhắn) — phải có CLIP kết quả rõ ngay khung 0 + hook nêu kết quả cụ thể (mục 3 CLAUDE.md). Làm xong bài 35 thì đo % ở lại xem trước khi làm tiếp 36–39, đừng làm cả loạt luôn.

Bài 07 (hVjJmQmX5UA): vẫn 0 xem/0 thích sau >68h, API xác nhận bình thường (public/processed/embeddable) — không có cờ lỗi lộ qua API, có thể bị hạn chế phân phối chỉ thấy trong Studio UI (đã nhờ anh xem trực tiếp qua `send`). Chưa có cách tự kiểm sâu hơn.

Bài 01: 24,8% ở lại xem (89 xem, tăng nhẹ). Bài 04: 8,5% (202 xem) — đổi tiêu đề 11/12 KHÔNG cứu được retention, vẫn hook yếu nhất kênh.

Instagram @ngochuy13 vẫn 0 bài (không đổi, đã báo nhiều lần, không lặp lại trong `send`).

**SỰ CỐ KỸ THUẬT — lock `tools/agent.py` chạy trùng 2 lần sáng nay** (08:57 mkt_trend; 09:02 check_stats/mkt_report) — cả 2 lần kết quả trùng khớp nên không hỏng dữ liệu, nhưng tốn gấp đôi token/API. Đã `send` báo anh (xác nhận có trong logs/outbox.md). Rủi ro nếu lan tới content_make/upload: đăng trùng video thật. Chưa tự sửa agent.py — chờ anh duyệt.

Việc dở: chờ anh trả lời `ask` TikTok bài 05 trùng 2 lần (không tự xoá); video dài tuần 2 (20/12) cân nhắc không đăng FB dạng Reel (bài 31 cho thấy FB phát video dài như Reel ngắn, ít người ở lại).

Việc kế: content_make bài 35 (ưu tiên cao, xem mục trên) khi tới sự kiện; bài 16 (12/12 21:30, "ý tưởng") làm bù khi có khung; theo dõi bài 07 có lên view không.

mkt_comments 13/12 12:3x: giao Marketing 2 lần (lần 1 agent bị ngắt do máy tắt/treo, chưa làm gì). Lần 2 xác nhận **0 bình luận thật** ở YouTube/FB/TikTok (IG bỏ qua, vẫn 0 bài). Phát hiện bug: `upload.py comments()` đếm cả comment kênh tự đăng (ghim) là "chưa trả lời" → gate báo giả "có việc" mỗi 12h, tốn 1 phiên Marketing vô ích. **Đã sửa** `tools/upload.py` (lọc `authorChannelId == kênh mình`), kiểm lại trả về rỗng đúng như kỳ vọng. brief.md đã cập nhật mục Khán giả hỏi gì.
