# Bảng việc của PM

Vòng vừa xong (sự kiện redo_long31, 12:46–12:58) — **giới hạn upload YouTube đã MỞ LẠI**, sớm hơn dự kiến (chặn từ ~08:17 sáng nay, mở lại trước mốc 24h):
- PM tự dò lại: bài 31 (video dài) đăng OK https://youtube.com/watch?v=Y3Btx0SleGE (FB đã có từ 10/12); thử thêm bài 08 (Shorts) để xác nhận → cũng OK https://youtube.com/shorts/Vbn-bhdrN8A.
- Giao team Content đăng hết backlog còn lại (05, 10, 06, 07, 11) — **cả 5 bài đã lên YouTube + Facebook Reel (Publish now, AI label bật)**, không gặp lại giới hạn chặn. calendar.md đã cập nhật "đã đăng" + link cho toàn bộ 7 bài.
- **Backlog "video xong" chờ upload hiện TRỐNG.** Bài sớm nhất còn "ý tưởng": 12 (11/12 12:00) — có thể cho Content làm bài mới ở vòng tới (hết lý do né vì backlog).
- Timer `redo_uploads` (2 cái: 10/12 15:41 và 11/12 08:20) đã **lỗi thời** — backlog rỗng rồi, vòng tới gặp thì bỏ qua ngay (không cần thử API), không cần làm gì thêm.

Việc dở (chờ timer/vòng sau):
- Đọc số liệu: bài 01–04, 09 (check_stats 09:00, 09:30 FB long31, 17:55, 19:26, 22:09, 06:44 — theo đúng giờ hẹn); thêm bài 05/06/07/08/10/11/31 vào vòng check_stats kế tiếp (mới đăng 10/12 12:5x, chưa đủ ~24h, đừng vội tối ưu).
- content_optimize bài 02 (1 xem) — timer 15:10 khi đủ 24h mới xét.

Vòng 13:16 (sự kiện content_make) — đã giao Content 2 việc, ĐANG CHẠY (nền):
1) Làm + đăng bài 12 ("Tóm tắt PDF dài → 5 ý", ý tưởng gần nhất chưa hẹn giờ) — giữ nguyên ý, không đổi theo brief (trend Nano Banana/Gemini Live đã có lịch riêng, không trùng).
2) Đăng TikTok backlog — CHƯA bài nào có "· TT" trong lịch; giao đăng 01,02,03,04,08,09,05,10,06,07,11 (bỏ bài 31 vì là video dài 16:9, không hợp TikTok dọc), tối đa 6 bài/lượt rồi hẹn timer 2h tiếp tục phần còn lại.
Chờ kết quả Content để cập nhật board + calendar.

Vòng 14:31 (sự kiện mkt_report) — giao Marketing đọc số liệu toàn bộ 01-11+31, XONG:
- brief.md mục Số liệu đã cập nhật. Bài 01-03 ổn định. **Bài 04 xác nhận hook yếu thật** (8,4% ở lại xem, không đổi sau 24h). Bài 08/09 (hook đã sửa từ bài 08) đỡ hơn (13,2%/18,8%) nhưng chưa đạt ngưỡng tốt 40% — hook mới có tác dụng 1 phần, cần cải thiện thêm. Bài 05-07,10,11 còn quá mới, đọc lại vòng check_stats sau.
- FB bài 09: view cao (226) nhưng xem trung bình chỉ 2s → view ảo, không phải tín hiệu tốt.
- **Phát hiện cần anh xử lý**: Instagram @ngochuy13 đang 0 bài viết dù 11 Reel FB đã đăng — Share-to-Instagram có thể không chạy. Đã `send` báo anh (ngoài quyền PM/Content, đụng tới liên kết tài khoản — CLAUDE.md cấm agent tự đổi).
- Việc kế: khi content_optimize tới, cân nhắc giao Content cải thiện thêm hook các bài hook còn dưới 40% (không phải bài 04 — hook đã chốt, đăng rồi); vòng check_stats tới đọc số liệu 05-07,10,11,12 khi đủ 24h.

Vòng 14:40 (sự kiện mkt_comments) — giao Marketing trả lời bình luận YouTube/FB/IG/TikTok, XONG:
- Vẫn **0 bình luận mới** ở cả 4 nền tảng (YouTube API sạch, Meta Business Suite to-do list sạch, TikTok chưa có bài đăng nên chưa có bình luận) — không trả lời gì, không bịa. brief.md mục "Khán giả hỏi gì"/"Đề xuất cho Content" đã cập nhật.
- Xác nhận lại việc đã biết: TikTok vẫn chưa có bài nào đăng thật (khớp lịch "Studio: Chưa có bài đăng nào") — việc "đăng TikTok backlog" giao Content ở vòng 13:16 có vẻ chưa chạy xong/chưa tới lượt (vòng 13:16 chỉ thấy tiến độ bài 12, không thấy xác nhận TikTok). Việc kế: khi content_make/content_optimize tới, hỏi Content xác nhận trạng thái TikTok backlog, đừng giao trùng nếu đang chạy.
- Không cần `send` anh — chưa phải bất thường mới, đã nằm trong việc dở đã biết (Instagram cross-post + TikTok backlog).

Vòng 14:44 (sự kiện content_make) — ĐANG CHẠY (nền, agent nội bộ ad948c6a):
- PM tự kiểm tra trước khi giao: render video bài 12 (vòng 13:16) **bị treo** — output/12-tom-tat-pdf/ chỉ có .wav TTS + ảnh pub/, không có .mp4/.json cuối; Get-Process xác nhận không còn process render nào chạy (chết/timeout). KHÔNG phải do giới hạn upload — chưa tới bước upload.
- Giao Content 2 việc: (1) xoá/bỏ thư mục render dở, chạy lại tools/make_video.py cho bài 12 (theme "sang"), kiểm 3 câu hỏi chất lượng + khung 0, hẹn giờ YouTube đúng 11/12 12:00 (chưa tới hẹn, không cần đăng sớm), hẹn FB Reel (+IG) + TikTok cùng giờ. (2) Đăng TikTok backlog cho 01-11 (loại 31) theo playbooks/dang-tiktok.md, ghi "· TT dd/mm" vào lịch mỗi bài xong; dừng nếu gặp giới hạn, không ép hết 11 bài 1 lượt.
- Không giao thêm ý tưởng mới — lịch đã đủ ≥12 dòng "ý tưởng" (13-34), không cần thêm.
- Việc kế: chờ Content báo cáo (link bài 12, số bài TikTok đã đăng/11) → cập nhật calendar.md + board.md + commit. Nếu vòng content_make/content_optimize sau tới trước khi agent này xong, KIỂM TRA output/12-tom-tat-pdf và TikTok Studio thực tế trước, đừng giao trùng việc.

Sự kiện [user] 14:5x — anh yêu cầu trực tiếp đăng bù TikTok, ĐANG CHẠY (nền, agent nội bộ ae125bd7bb64869ec):
- Lịch: bài 01-04 đã có "· TT 10/12" (vòng content_make 14:44 vừa xong). Bài 05,06,07,09,10,11,31 (video dài) đã công khai YouTube+FB nhưng CHƯA có "· TT".
- Giao Content: (1) xác minh thật trên TikTok Studio xem 01-04 đã có bài chưa, thiếu thì đăng bù trước; (2) đăng bù 05,06,07,09,10,11,31 (video dài đăng nguyên bản 16:9 lên TikTok luôn, không làm lại bản dọc); bỏ giới hạn 6 bài/lượt cho lần này (anh cho phép). Ghi "· TT dd/mm" vào calendar.md từng bài xong + note progress.
- Việc kế: chờ Content báo cáo bài nào đăng được/bỏ qua (đã có sẵn)/lỗi → đối chiếu lại TikTok Studio nếu cần, cập nhật board + commit, không giao trùng nếu vòng khác tới trước.
