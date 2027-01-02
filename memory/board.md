# Bảng việc của PM

**01/01/2027 — KÊNH MỞ LẠI, LÀM BÀI MỚI NGAY.** Mức chi $8/5h, $105/tuần (về lại trước 26/12).

Vòng 02/01 16:3x (pipe_fix x2): bài 112 + 113 kẹt đăng YouTube vì token API vẫn hỏng — Content đã đăng
qua Chrome Studio thành công, hẹn giờ đúng lịch: 112 → 10/01 07:00 (https://youtube.com/shorts/DeQP6jxBLyw),
113 → 10/01 12:00 (https://youtube.com/shorts/OK6uZa1rGTs). FB Reel hẹn cùng giờ cả 2. TikTok bỏ qua (hàng
đợi kín tới ~20/01). Instagram vẫn lỗi cũ (toggle Share-to-Instagram tự tắt khi chọn Lên lịch) — không tự
xử lý thêm, đã báo anh nhiều lượt. Bài 114-117 vẫn "ý tưởng", chưa viết kịch bản.

Vòng 02/01 ~16:5x: nhận 2 sự kiện `pipe_posted` (bài 112, 113) nhưng là sự kiện CŨ gửi lại (khớp sự cố
quy trình #3) — calendar.md đã ghi đủ YT+FB+TT cho cả 2 từ vòng 16:48. Không giao team, không làm lại.

Việc dở — ƯU TIÊN lượt sau:
1. Token YouTube API vẫn hỏng (kiểm 02/01 16:2x) — chờ anh `upload.py login`. Bài tới giờ đăng mà token
   vẫn hỏng → Chrome Studio (không tự đăng nhập), xem `playbooks/dang-youtube-chrome.md`.
2. Bài 114, 115, 116, 117 (khuôn bài 53, TREND thuế/Tết) còn là "ý tưởng" — viết kịch bản lượt content_make
   kế tiếp, nhớ tự thử câu lệnh thật trước khi ghi ĐÁP, không bịa số liệu.
3. TikTok — hàng đợi kín tới ~20/01 (kiểm 02/01), kiểm lại THẬT trước khi hẹn thêm bài mới.
4. Bài 107 (AI Hay, chặn đăng nhập) và bài 34 (chờ bài 33 ≥2% CTR) giữ nguyên, không đề xuất lại.
5. Instagram 0 bài (bug Off khi Schedule) — đã báo anh nhiều lượt, không tự xử lý thêm.
6. Sau bài 117 (11/01 12:00) lịch hết ý tưởng TREND thuế/Tết — lượt mkt_trend sau nên đổi hẳn mảng khác.

SỰ CỐ QUY TRÌNH (ghi nhớ, gộp):
1. SendMessage resume agent cũ mặc định chạy NỀN → báo cáo giả. Dùng Agent mới + run_in_background:false.
2. Sửa lỗi RENDERER (không phải kịch bản) mà chỉ `pipeline.py add` suông sẽ KHÔNG re-render — touch lại
   kịch bản hoặc xoá mp4/.json cũ trong output/ trước khi add lại.
3. always-on tick có thể gửi lại sự kiện CŨ đã xử lý — luôn kiểm trạng thái thật trước khi hành động.
4. `ĐÁP: @thu N` dài dễ vượt 220 ký tự → renderer ẩn phụ đề cả cảnh — viết tay ĐÁP ngắn.
5. TikTok MAX 30 bài lên lịch cùng lúc — hết chỗ thì chờ bài cũ đăng thật.
6. Chrome `file_upload` chỉ nhận tệp < 10MB — video lớn dùng `tools/fb_video.py <mp4>` để nén.
7. Phiên content_make có thể hết 60 phút giữa chừng — luôn kiểm `pipeline.py status` + xem
   `content/scripts/` có file đã viết dở trước khi viết lại từ đầu (tránh trùng việc).
