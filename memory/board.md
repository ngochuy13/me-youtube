# Bảng việc của PM

Vòng 24/12 10:23 — content_make CHẾ ĐỘ LÀM LIÊN TỤC bài 55, 26: Content đã soạn xong cả 2 kịch bản và
`pipeline.py add` thành công (soát kịch bản ĐẠT), đang chạy NỀN, không cần chờ:
- Bài 55 "1 bài tập mẫu → 5 bài luyện khó dần + đáp án" (25/12 12:00): content/scripts/55-ra-bai-tap-tuong-tu.md,
  theme neon (khác "sang" của 54). Content tự giải lại 5 đáp án AI, phát hiện AI tính sai câu 5 (x=4, đúng x=3)
  — đã sửa lời đọc nêu rõ thay vì sửa đề mẫu. pipeline status: "dựng video".
- Bài 26 "Cuối năm: tổng kết 2026 + 3 mục tiêu 2027" (31/12 12:00, mùa lễ): content/scripts/26-tong-ket-nam-muc-tieu.md,
  theme dem. pipeline status: "chờ chạy · thử câu lệnh".
Đã kiểm file thật + calendar.md (dòng 55, 26 → "kịch bản xong") khớp báo cáo. Chưa hẹn FB/TikTok (chờ dây
chuyền báo pipe_posted khi lên YouTube).

Việc dở — ƯU TIÊN lượt sau:
1. Theo dõi `pipeline.py status 55` / `status 26` tới khi XONG (hẹn giờ YouTube) hoặc lỗi (pipe_fix) —
   KHÔNG tự dựng/đăng tay, để dây chuyền tự chạy.
2. Khi dây chuyền báo pipe_posted cho 55/26 → giao Content hẹn Reel FB + TikTok cùng giờ (nhịp TikTok tối đa
   2 bài/ngày, cách ≥3 tiếng — kiểm nhịp trước khi hẹn).
3. Lịch vẫn có thể thiếu ý tưởng sau 55/26: 37/38/39 loạt khó nói tạm dừng, 40/50 chờ anh duyệt
   OAuth/đăng nhập, 34 chờ số liệu bài 33, khung 25/12 19:00 còn trống.
4. TikTok bài 54 (28/12 12:00) còn CHỜ ANH quyết xoá/đăng lại bản lỗi — đừng tự xử lý (xem logs/journal + progress 24/12 08:50).

--- lịch sử ---
Vòng 24/12 08:08 — content_make bài 54 XONG (YouTube 25/12 07:00, FB 25/12 07:00, TikTok 28/12 12:00).
Vòng 24/12 07:59 — mkt_trend: chọn "Nhập bộ nhớ vào Gemini", thêm bài 54+55 vào calendar.md (55 sau đổi ý).
Vòng 22/12 trở về trước: xem lịch sử git (memory/board.md các commit cũ) nếu cần.
SỰ CỐ QUY TRÌNH (ghi nhớ): SendMessage resume agent cũ mặc định chạy NỀN — nếu PM kết thúc lượt ngay thì
nhận báo cáo giả. Luôn dùng Agent mới + run_in_background:false, và LUÔN kiểm progress.md/calendar.md/file
thật trước khi tin báo cáo của team.
