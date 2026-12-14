# Bản tin Marketing — 14/12 08:2x (số liệu: Chrome bị chặn, chỉ có API; xem mục Số liệu/Bài thắng)

## Xu hướng đáng làm (xếp theo ưu tiên, cập nhật 14/12)
- **Gemini Tasks mở miễn phí 190 nước từ 02/12 (có VN)** — tự đọc hộp mail, soạn sẵn trả lời — bài "Gemini đọc hộp mail, viết trả lời hộ trong X giây" vẫn ƯU TIÊN 1, chưa thấy dòng ý tưởng trong content/calendar.md → Content cần thêm. Nguồn 200lab.io, cafef.vn, tra 13/12
- **MỚI: Gemini Skills thay Gems, miễn phí cho mọi tài khoản cá nhân** (web app, không cần Workspace) — đóng gói 1 bộ hướng dẫn dùng lại nhiều lần — bài "tạo 1 Skill Gemini dùng mãi cho việc lặp lại" (chấm bài, viết email theo văn phong…). Nguồn htt.com.vn, neowin.net, tra 14/12
- **MỚI: Gemini free mở khoá nhớ hội thoại trước đây** (bật ở "Hướng dẫn cho Gemini") — mẹo "bật Gemini nhớ việc của bạn, khỏi gõ lại ngữ cảnh". Nguồn tiin.vn, vnreview.vn, tra 14/12
- Sửa ảnh bằng 1 câu (Nano Banana 3, Gemini) — chọn đúng vật thể, tách lớp, nền trong suốt → bài "tách người/vật lấy nền trong suốt" ngoài bài 08/20, chưa có tin mới hơn. Gemini free, tra 13/12 (digiagent.vn)
- **MỚI: NotebookLM free tự tạo thẻ học (flashcard) + video tóm tắt từ tài liệu** — hợp sinh viên, nối được với bài 23 (14/12, "hỏi đáp trên tài liệu"). Nguồn cloudaz.io, tra 14/12
- ChatGPT free bỏ giới hạn chat + nút "Think" (ưu tiên thấp hơn, tra 13/12) · Luyện tiếng Anh Gemini Live (tra 09/12) · Mùa lễ — đã gán bài 20, 26, 29
- Tín hiệu: Claude hạng 4, ChatGPT hạng 8 trong top tìm kiếm Google VN 2026 (Year in Search) → nên xen thêm cảnh demo Claude. Nguồn doanhnghiephoinhap.vn, tra 14/12
- docs/research.md mục Trend cập nhật 14/12. Tra lại khi PM yêu cầu.

## Bài thắng — 14/12: CHƯA XÁC NHẬN ĐƯỢC (Chrome bị chặn, không đọc được chỉ số chính)
- **Chặn kỹ thuật:** Chrome extension mất kết nối (đúng lỗi đã báo PM sáng 14/12 khi đăng TikTok bài 15) → KHÔNG vào được YouTube Studio (% Ở lại xem từng bài), Facebook Content Library, TikTok Studio, Instagram trong lượt đọc này. Đây là **chỉ số bắt buộc** để xác định bài thắng thật (CLAUDE.md mục 5), nên **KHÔNG kết luận bài 35 (hook sửa lại theo hướng "kết quả") tốt hơn hay kém hơn loạt 13-15** — tránh lặp đúng lỗi đã sửa ngày 13/12 (suy diễn từ view thô). Giữ nguyên nhận định 13/12: loạt 13-15 view cao (81-210) nhưng % ở lại xem rất thấp (4,8-6,6%) do thuật toán đẩy rộng, KHÔNG phải bài thắng thật; khuôn thua xác nhận: câu lệnh chung chung (02,03,06,07).
- **Chưa thêm ý tưởng mới vào calendar** lượt này — chưa có bằng chứng xác nhận khuôn thắng (bài 37-39 đã có sẵn trong lịch từ 12/12, đủ, không cần thêm).
- **Việc ưu tiên cao nhất lượt sau:** khi Chrome kết nối lại, đọc % ở lại xem bài 35 (Acnbwm-qPs8, hẹn 13/12 19:00) TRƯỚC — quyết định có làm tiếp 37-39 theo đúng khuôn này không.

## Số liệu
- **Nguồn:** `upload.py stats` (YouTube Analytics API, 01-14/12/2026) — cột "%xem" là `averageViewPercentage` của API, **KHÔNG PHẢI** "% Ở lại xem" (Trang Shorts), vì Chrome bị chặn nên không đọc được chỉ số đó lượt này; để tham khảo xu hướng view/like/sub thô thôi, không dùng để kết luận bài thắng.
- 01: 89 xem · 02: 3 · 03: 17 · 04: 200 · 05: 3 · 06: 0 (đều 0 share, 0-2 like, 1 bình luận/video — là comment kênh tự ghim, không phải người xem).
- 08: 76 · 09: 34 · 10: 2 · 11: 5 · 12: 17.
- 13: 210 xem · 14: 79 · 15: 122 (0 share, 0-1 like) — view cao nhưng lần đọc trước (13/12, qua Chrome) đã xác nhận % ở lại xem chỉ 4,8-6,6%, rất kém; giữ nguyên kết luận đó.
- **07 (hVjJmQmX5UA): KHÔNG xuất hiện trong kết quả API** (API chỉ trả về bài có ≥1 chỉ số khác 0) → toàn bộ chỉ số vẫn = 0 sau >4 ngày (đăng 10/12 12:56) — **xác nhận bất thường vẫn tiếp diễn**, không tự hết.
- **16, 17, 18, 21 (đăng 13/12 15:36-21:12) và 35, 36: CHƯA có số liệu API** — quá mới (<48h, Analytics còn xử lý) và chưa đọc được qua Chrome (bị chặn) → **đây là việc cần làm ưu tiên cao nhất lượt đọc sau**, nhất là bài 35.
- Tổng sub kênh (`upload.py check`): **2 sub — không đổi** so với các lần đọc trước (09-13/12), chưa có bài nào kéo được sub mới.
- Facebook/Instagram/TikTok: **không đọc được lượt này** (cùng lỗi Chrome). Giữ nguyên số liệu cũ trong lịch sử: Instagram @ngochuy13 0 bài viết (lỗi cross-post); TikTok 13/14/15 từng 0 xem/0 thích.

## Khán giả hỏi gì (từ bình luận)
- Kiểm tra lại lần 2, 13/12 ~12:5x (gate báo output khác rỗng lúc 12:35 nên tra lại từ đầu, không tin kết luận 09:05). YouTube (`upload.py comments 50` + kiểm trực tiếp API `commentThreads` kèm `replies`): 6 dòng trả về đều là **chính kênh @HuyPham1989 tự đăng** (comment pin "Xem đủ 6 câu lệnh…" trên 6 video khác nhau), **0 reply từ người xem** trên cả 6 — đây là lý do output "khác rỗng" (comment tự đăng luôn tồn tại trong danh sách chưa-có-reply, không phải bình luận mới của người xem). Xác nhận: **0 bình luận thật của người xem chưa trả lời**.
- Facebook (Meta Business Suite, to-do list): **"You're up to date on your to-do list"** = 0 bình luận/tin mới. Instagram: vẫn 0 bài viết (theo brief trước) nên bỏ qua. TikTok Studio (xem cả 8 bài gần nhất): tất cả **0 lượt xem / 0 thích / 0 bình luận** — không có gì để trả lời.
- Kết luận: **vẫn 0 bình luận cần trả lời** ở các nền tảng đã kiểm, không khác kết luận 09:05 — gate chỉ là báo động giả do logic script đếm cả comment tự đăng của kênh.

## Đề xuất cho Content
- Bài mới nên làm: "Gemini đọc hộp mail, viết trả lời hộ trong X giây" (Gemini Tasks mới), hoặc "tách nền trong suốt bằng 1 câu" (Nano Banana 3).
- Bài cũ nên tối ưu: **bài 04 — đổi tiêu đề không cứu được % ở lại xem (vẫn 8,5%), cần làm lại hook/khung đầu**, không chỉ đổi tiêu đề nữa. **Bài 07 — việc kỹ thuật ưu tiên cao**: 0 view thật sau 68h, cần Content/PM kiểm tra trạng thái video trên Studio (giới hạn phân phối/vi phạm ẩn) trước khi làm thêm bài theo khuôn đó.
- **Cảnh báo khuôn loạt KHÓ NÓI (35-39):** đừng copy y nguyên khung đầu của bài 13-15 — view cao nhưng % ở lại xem (4,8-6,6%) là loại kém nhất kênh, view chỉ do thuật toán đẩy rộng. Content cần làm khung 2 giây đầu mạnh hơn (hiện ngay kết quả cụ thể) cho các bài còn lại của loạt, đo lại % ở lại xem bài 35 trước khi làm tiếp 36-39.
- Instagram vẫn lỗi cross-post (0 bài viết, không đổi) — cần Content/PM kiểm tra lại cài đặt nối tài khoản trong Meta Business Suite.
