# Bảng việc của PM

**01/01/2027 — KÊNH MỞ LẠI, LÀM BÀI MỚI NGAY.** Mức chi $8/5h, $105/tuần (về lại trước 26/12).

Vòng 02/01 16:1x (content_make): 2 kịch bản bài 112 (Tết 2027 nghỉ mấy ngày, 10/01 07:00) và 113 (lương
tháng 13 có thuế không, 10/01 12:00) đã được phiên trước (hết 60 phút) viết sẵn nhưng CHƯA `pipeline.py add`.
Đã kiểm, sửa hook ĐỌC quá 2 giây ở cả 2 bài (haiku soát bắt lỗi), `pipeline.py add` lại — cả 2 ĐẠT, đang
trong dây chuyền (tự thử câu lệnh → dựng → hẹn giờ YouTube). Không tự chờ, không dựng/đăng tay. Bài 114-117
vẫn "ý tưởng", chưa viết kịch bản — làm ở lượt content_make sau.

Việc dở — ƯU TIÊN lượt sau:
1. Token YouTube API vẫn hỏng (kiểm 02/01 13:1x) — chờ anh `upload.py login`. Bài tới giờ đăng mà token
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
