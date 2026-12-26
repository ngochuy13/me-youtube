# Hẹn giờ Reel lên trang Facebook "Dev . AI Dùng Ngay"

Đăng YouTube là đăng cả Facebook **và Instagram** (Reel FB bật "Share to Instagram" → @ngochuy13). **Vừa `upload.py upload` xong bài nào (YouTube hẹn giờ) thì hẹn giờ Reel FB cùng giờ ngay trong lần chạy đó**, để bài nằm sẵn ở Content Library › Scheduled (anh xem được giống YouTube). Không đặt timer `publish_due` để đăng sau nữa.
Bài đăng ngay (`upload ... now`) thì chọn "Publish now" thay vì hẹn giờ. Cột ghi chú trong `content/calendar.md` đã có `FB` = đã hẹn/đã đăng, không làm lại.

Dùng Chrome của anh (Claude in Chrome), 1 tab, đóng tab khi xong.

1. Tệp: `.venv\Scripts\python tools\fb_video.py output\NN-*.mp4` → in ra đường dẫn để tải (tệp ≥ 9,5 MB thì tự nén bản riêng vào `output/fb/`, vì công cụ tải tệp giới hạn 10 MB; video dài > 90 giây tự hạ xuống 720p, khoảng 1 phút). Chạy lệnh này **ngay trước khi tải lên**, không dùng lại bản nén cũ; lệnh báo DỪNG (đang dựng lại, hoặc video cũ hơn kịch bản) thì chờ/dựng lại, không tải tệp khác thay.
2. Mở https://www.facebook.com/reels/create (đang ở hồ sơ cá nhân thì chuyển sang trang trước). `find` ô chọn tệp bị ẩn → `file_upload` tệp ở bước 1.
3. Bấm vào ô mô tả, gõ chú thích:
   - tiêu đề (bỏ `#Shorts`);
   - kịch bản có `GỬI:` → thêm dòng "💬 Bình luận <TỪ> để mình gửi <thứ gửi>";
   - 2–4 dòng ✅ ngắn nêu người xem làm được gì sau bài này, mỗi dòng 1 kết quả cụ thể có số hoặc việc thật lấy từ chính bài (không chép dòng ✅ của bài khác) — dạng danh sách dễ lưu/chia sẻ;
   - "Câu lệnh mẫu:" kèm nguyên văn dòng `LỆNH:`;
   - 1 câu nói đã thử trên công cụ nào: ghi **đúng tên trong dòng `tested:`** của kịch bản (vd. thử bằng Qwen3 8B trên máy thì ghi vậy), không viết đã thử trên ChatGPT/Gemini khi chưa mở nó + 1 câu rủ lưu hoặc gửi cho người cần, viết mới theo nội dung bài (đừng lặp nguyên câu của bài trước);
   - **đợt thử affiliate (chỉ các bài anh duyệt):** bài có trong bảng trạng thái của `docs/affiliate-shopee.md` và cột "Gắn được chưa" ghi ĐƯỢC → thêm phần quảng cáo theo mục "Cách gắn" ở đó, để Share to Instagram tắt; các bài khác thì không;
   - `#MeoAI #ChatGPT #AI ` (có dấu cách cuối), rồi bấm Escape để đóng gợi ý hashtag.
4. Đợi dòng dưới cùng báo "Your reel is safe to publish" (kiểm tra bản quyền, ~20 giây, video dài ~1 phút) rồi mới Next; kẹt "Checking…" quá 3 phút → mở lại trang, tải lại từ đầu.
5. Bật **Add AI label**. Bấm **Share to Instagram** (đang "Off") → bật công tắc cạnh tài khoản **ngochuy13** (anh duyệt 10/12/2026) → đóng hộp; dòng đó phải thành "On". Chỉ bật công tắc, không bấm "Linked accounts" hay đổi liên kết.
   Bấm **Schedule** (cạnh nút Post):
   - "Schedule for later" → ô Date mở lịch, bấm đúng ngày;
   - ô Time mở danh sách → `find` option đúng giờ (vd. "7:00 PM", "9:30 PM", "7:00 AM", "12:00 PM") → `scroll_to` rồi bấm;
   - `zoom` kiểm tra lại ngày + giờ (múi giờ trang là Asia/Saigon) → Done → nút dưới cùng thành "Schedule post" → bấm.
6. Mở https://www.facebook.com/professional_dashboard/content/content_library/?filter=SCHEDULED&post_type=ALL_CONTENT → `get_page_text` thấy bài kèm đúng ngày giờ (có thể chậm ~20 giây, tải lại 1 lần). Có rồi thì ghi `· FB+IG hẹn dd/mm HH:MM` (lỡ quên bật Instagram thì ghi `· FB hẹn …` như cũ, không đăng lại) vào cột ghi chú của lịch, và `agent.py note "bài NN: đã hẹn FB dd/mm HH:MM"`.

Không bấm Boost. Không đổi cài đặt trang. Gặp captcha, cảnh báo bản quyền hoặc bị đăng xuất thì dừng lại và báo anh.
Business Suite (`business.facebook.com/latest/reels_composer`) không mở được với trang này — dùng facebook.com như trên.
