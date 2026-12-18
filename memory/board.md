# Bảng việc của PM

Vòng 18/12 (~18:1x) — content_optimize (việc 5: Tối ưu), xong.
- Quyết định: KHÔNG sửa tiêu đề/mô tả bài cũ (16/17/18/21/25) — brief ghi rõ "không cần sửa gấp" + token YouTube vẫn chết (API sửa cũng lỗi y hệt upload). Thay bằng viết kịch bản bài kế + sửa 1 chỗ ghi chú sai.
- Content xong bài 42 (sổ chi tiêu viết tay → Gemini bảng danh mục, khuôn thắng bài 22): tự thử thật qua Gemini free, kịch bản `content/scripts/42-so-chi-tieu-viet-tay.md`, video `output/42-so-chi-tieu-viet-tay.mp4` (49,6s), QA sạch. calendar.md dòng 42 → "video xong". CHƯA đăng (chờ token).
- Đã sửa ghi chú sai cũ "thắng: bài 13" ở dòng 37-39 (calendar.md) → thay bằng cảnh báo đúng (bài 35 6,1%, bài 36 12,7% ở lại xem, vẫn kém).

Vòng 18/12 (~17:4x-18:0x) — mkt_comments + mkt_report + content_make (bài 41), xong.
- mkt_comments: 0 bình luận khán giả thật trên cả 4 nền tảng (API vẫn lỗi token) — không có gì cho Content.
- mkt_report: **Bài thắng xác nhận: bài 22** (chụp hoá đơn → bảng Excel, Gemini) = 63,6% ở lại xem, cao nhất kênh; bài 23 (NotebookLM) = 50%. Khuôn: chụp ảnh/tài liệu thật → AI trích đúng cấu trúc, không bịa. Đã thêm bài 41-43 cùng khuôn vào calendar.md.
- content_make: xác nhận `upload.py check` → token YouTube chết thật (RefreshError). Content làm bài 41 (khuôn bài 22) tới "video xong" + QA sạch, dừng trước upload (`content/scripts/41-hoa-don-quan-an-chatgpt.md`, `output/41-hoa-don-quan-an-chatgpt.mp4`).

Việc dở — ƯU TIÊN lượt sau:
1. **`upload.py login` vẫn chưa chạy** (auth_problem lặp nhiều lần) — khi anh đăng nhập xong: `upload.py upload content/scripts/41-hoa-don-quan-an-chatgpt.md` (hẹn FB+IG+TikTok 19:00 19/12), rồi tới bài 42 (hẹn 19:00 20/12).
2. Content: xem lại hook loạt 37-39 trước khi dựng (đừng copy khuôn 13-15/35/36 — % ở lại xem thấp dù view cao; ghi chú lịch đã sửa đúng).
3. Chờ anh trả lời `ask` bài 40 (quyền Gemini Tasks, hỏi 14/12) — thử hướng mới (chỉ bật quyền Gmail hẹp) nếu không trả lời.
4. Hàng đợi TikTok còn lại: bài 16, 22, 23 — xếp nhịp tối đa 2 bài/ngày, cách ≥3h.
5. Bài 07 (hVjJmQmX5UA): 0 view tuyệt đối, hết cách sửa — không làm thêm.
6. Chờ anh trả lời `ask` TikTok bài 05 trùng 2 lần (hỏi 11/12, không tự xoá).
7. Kênh vẫn chưa có bình luận khán giả thật (chỉ người quen/anh) — ưu tiên tăng view thật (mục 2) trước khi làm bài trả lời riêng.
