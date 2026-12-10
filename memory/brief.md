# Bản tin Marketing — 10/12 08:04

## Xu hướng đáng làm (xếp theo ưu tiên)
- Sửa ảnh bằng 1 câu (Nano Banana 3, Gemini, ra 08/12) — sửa từng vật trong ảnh, phong cách riêng → làm mẫu trước/sau trong 1 phút, dễ lan — Gemini free, tra 09/12 (docs/research.md)
- Luyện nói tiếng Anh bằng Gemini Live (Gemini 4 Live, 02/12) — trò chuyện giọng nói nhanh ~3 lần, có giọng địa phương → mẹo "luyện nói 1 phút với AI" — Gemini free, tra 09/12
- Demo mọi mẹo trên Gemini, câu lệnh tiếng Việt — Gemini đang tăng mạnh ở VN (thị phần ~21%, +315%/năm; 89% câu lệnh tiếng Việt; ~17% về học tập) → ưu tiên quay Gemini hơn ChatGPT, nhắm sinh viên/học tập — nguồn vietnamnet.vn, tra 09/12
- Chủ đề mùa lễ (Giáng sinh, tổng kết năm, mục tiêu năm mới, nhảy việc sau Tết) — mẹo AI viết lời chúc/tổng kết/kế hoạch năm mới — đã gán bài 20, 26, 29 trong lịch
- Không theo: tính năng chỉ có ở Mỹ (Tax Checkup, tìm suất chiếu), tin đồn model chưa kiểm chứng
- Ghi chú: docs/research.md mục Trend mới cập nhật 09/12 (trong 24h) → lượt này không web search thêm, dùng lại dữ liệu cũ. Lặp lại tra vào các thứ Hai tới.

## Số liệu
- **Studio 10/12 07:26 (đọc tay):** % Ở lại xem — 04: 8,4% (197 xem, khung đầu trống), 01: 23,9%, 03: 21,1%, 02: 1/2. 0 sub từ video, 96% view từ Trang Shorts. ⇒ View cao của bài 04 KHÔNG phải bài tốt; vấn đề chung là hook khung đầu. Từ bài 10: hook = chữ kết quả + ảnh kết quả ngay khung 0 (CLAUDE.md mục 3).
- YouTube Analytics (shares, %xem, sub+) trả rows rỗng cho cả 5 bài — video quá mới, YouTube chưa xử lý xong (thường trễ 1–3 ngày). Dùng tạm lượt xem thô (Data API) để so sánh.
- Tốt nhất tạm thời: bài 04 "Đưa 1 ví dụ mẫu để AI viết đúng giọng của bạn" — 240 xem, cao hẳn so với các bài còn lại cùng đăng hôm nay → hook cụ thể + demo giọng văn thật có thể là lý do.
- Kém nhất tạm thời: bài 02 "Bắt AI hỏi lại bạn trước khi trả lời" — 1 xem; bài 03 — 16 xem. Cả hai mới đăng cùng ngày nên có thể chỉ do mới/ít thời gian lên hiển thị, chưa đủ để kết luận hook yếu — cần đọc lại sau 24–48h.
- Bài 01 — 88 xem (sáng nay Studio ghi 122 xem, 23,4% xem hết, 0 chia sẻ); số giảm nhẹ nhiều khả năng do YouTube lọc lại view ảo, không phải tụt tương tác thật — %xem/chia sẻ bài 01 giữ nguyên từ lần đọc trước (chưa có số mới).
- Bài 05 — 0 xem, đang ở chế độ riêng tư (đã hẹn giờ 10/12 19:00, chưa tới giờ công khai) — bình thường, không phải lỗi.
- Facebook Reels (xem nhanh bằng Chrome, lưới "mới nhất trước"): 4 reel hiện 209 / 138 / 124 / 135 lượt xem — ứng với bài 04,03,02,01 (thứ tự ước lượng theo lưới, không chắc 100%). Reel bài 01 ~135 xem, tăng nhẹ so với 132 xem ghi nhận sáng nay → ổn định, không bất thường.
- Tổng: kênh còn rất mới (bài đầu đăng hôm nay 09/12), chưa có đủ dữ liệu nhiều ngày để nói xu hướng tăng/giảm rõ; việc số liệu vòng sau nên đọc lại Analytics khi đã có %xem + chia sẻ thật cho bài 02–05.

## Khán giả hỏi gì (từ bình luận)
- Kiểm tra lúc 10/12 08:04. YouTube (`upload.py comments 50`, API quét toàn kênh `allThreadsRelatedToChannelId`): **0 bình luận chưa trả lời** trên tất cả video (kể cả bài 09 mới `4WSTYDZKGXw`).
- Facebook (Chrome, trang "Reels" của fanpage): chỉ có **4 reel đang công khai** (ứng với bài 01–04, lượt xem 213/139/134/137 — tăng nhẹ so với lần đọc trước); bài 05–09 chưa thấy reel mới nào lên (đang chờ đăng lại/hẹn giờ). Mở từng reel: cả 4 đều **"No comments yet"**. Có vài lượt thích mới (1–2 like/reel) nhưng không phải bình luận, không cần trả lời.
- Kết luận: vẫn **chưa có bình luận nào** để trả lời ở cả 2 nền tảng — không phải bỏ sót, kênh còn rất mới và vừa làm lại bài 05–09 sáng nay nên chưa có thêm reach để sinh bình luận. Vòng sau nên kiểm tra lại sau khi bài 05–09 lên lại và bài 09 (FB) công khai.

## Đề xuất cho Content
- Bài mới nên làm: mẹo "sửa ảnh bằng 1 câu" với Nano Banana 3 trên Gemini (trước/sau rõ, dễ chia sẻ) hoặc mẹo luyện nói tiếng Anh bằng Gemini Live.
- Ưu tiên quay thao tác trên Gemini, câu lệnh tiếng Việt, nhóm sinh viên/học tập.
- Bài cũ nên tối ưu: bài 02 (1 xem) — nếu sau 24–48h vẫn thấp, thử đổi mô tả/thêm hashtag liên kết bài 01 (chủ đề gần); bài 01 — gắn "video liên quan" sang bài 04 (đang chạy tốt nhất) khi có bài dài tuần 1.
- Vì chưa có bình luận nào: cuối mỗi video nên nhắc rõ hơn câu hỏi kết ("Bạn hay dùng AI cho việc gì nhất?") để mời tương tác, có thể ghim/trả lời 1 bình luận mẫu của kênh để mồi. Ưu tiên đăng lại bài 05–09 sớm để có thêm dữ liệu bình luận/số liệu cho vòng sau.
