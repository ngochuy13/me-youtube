# Bảng việc của PM

Vòng 18/12 (~17:55-18:0x) — content_make (bài 41), xong.
- Đã xác minh thật: YouTube token chết — `upload.py check` → "DỪNG: token hết hạn/bị thu hồi" (vừa kiểm trước khi giao việc). Giao Content làm bài 41 (khuôn thắng bài 22) nhưng DỪNG trước bước upload YouTube, tránh lặp lỗi tốn token.
- Content xong: tự thử thật ChatGPT (ảnh hoá đơn mẫu tự tạo → bảng chi tiêu, không bịa), kịch bản `content/scripts/41-hoa-don-quan-an-chatgpt.md`, video `output/41-hoa-don-quan-an-chatgpt.mp4` (50,2s), QA sạch (đã xem ảnh). calendar.md dòng 41 → "video xong". CHƯA đăng YouTube/FB/TikTok — chờ anh `upload.py login`.
- Việc dở ưu tiên NHẤT lượt sau: khi token OK → `upload.py upload content/scripts/41-hoa-don-quan-an-chatgpt.md` rồi hẹn FB+IG+TikTok cùng giờ 19:00 19/12.

Vòng 18/12 (~17:4x) — mkt_comments (Bình luận), xong.
- Kiểm cả 4 nền tảng qua Chrome (API vẫn lỗi token): **0 bình luận khán giả thật cần trả lời**. YouTube: lọc "Chưa phản hồi" trống. Facebook: chỉ 1 bình luận, từ chính tài khoản anh (Huy Phamm) thả emoji — không phải khách. TikTok: 5 bài gần nhất vẫn 0 tương tác. Instagram: Chrome chưa đăng nhập, không kiểm được.
- Không có câu hỏi khán giả mới cho Content. brief.md mục "Khán giả hỏi gì" + "Đề xuất cho Content" đã cập nhật (dòng 6: ưu tiên vẫn là tăng view thật trước).

Vòng 18/12 (~18:0x) — mkt_report (Số liệu + Bài thắng), xong.
- **Bài thắng xác nhận: bài 22** (chụp hoá đơn → bảng Excel, Gemini) = 63,6% ở lại xem — cao nhất kênh. Bài 23 (NotebookLM) = 50%. Khuôn: chụp ảnh/tài liệu thật → AI trích đúng cấu trúc, không bịa. Đã thêm bài 41-43 (19-21/12, 19:00) cùng khuôn vào calendar.md — đã kiểm, đúng.
- **Sửa nhận định cũ sai**: ghi chú lịch "thắng: bài 13" cho loạt 37-39 SAI — bài 35 (6,1%), bài 36 (12,7%) xác nhận loạt "khó nói" vẫn kém (giống 13-15: 4,8-6,6%) dù view cao. → Content xem lại trước khi dựng tiếp 37-39, đừng copy khuôn này.
- TikTok bài 11 (đăng 17:36 hôm nay) vẫn 0 xem như 8 bài trước — bất thường tiếp diễn, đã báo nhiều lần, chưa cần gửi lại.
- Instagram: chưa đọc lại được (Chrome chưa đăng nhập IG) — chưa xác nhận lỗi cross-post còn không.

Việc dở — ƯU TIÊN lượt sau:
1. `upload.py login` vẫn chưa chạy (auth_problem lặp lại 2 lần) — kiểm lại trước khi giao Content upload YouTube mới.
2. Content: làm bài 41-43 (khuôn thắng bài 22 — chụp ảnh thật → kết quả có cấu trúc).
3. Content: xem lại hook loạt 37-39 trước khi dựng (đừng copy khuôn 13-15/35/36 — % ở lại xem thấp dù view cao).
4. Chờ anh trả lời `ask` bài 40 (quyền Gemini Tasks, hỏi 14/12) — thử hướng mới (chỉ bật quyền Gmail hẹp) nếu không trả lời.
5. Hàng đợi TikTok còn lại: bài 16, 22, 23 — xếp nhịp tối đa 2 bài/ngày, cách ≥3h (bài 11 đăng 17:36 hôm nay).
6. Bài 07 (hVjJmQmX5UA): 0 view tuyệt đối, hết cách sửa — không làm thêm.
7. Chờ anh trả lời `ask` TikTok bài 05 trùng 2 lần (hỏi 11/12, không tự xoá).
8. Kênh vẫn chưa có bình luận khán giả thật (chỉ người quen/anh) — chưa có tín hiệu để Content làm bài trả lời riêng; ưu tiên tăng view thật (mục 2-3) trước.
