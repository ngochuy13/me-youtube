# Đăng video lên TikTok "dev.aidungngay"

Mỗi bài đã lên YouTube cũng đăng lên TikTok (anh tạo tài khoản và đã đăng nhập sẵn trong Chrome, 10/12/2026). Cột ghi chú trong `content/calendar.md` đã có `TT` nghĩa là đã đăng, không đăng lại.

**Chưa hẹn giờ được:** lần đầu bấm "Lên lịch", TikTok hỏi "Cho phép lưu video… để đăng theo lịch?". Đây là đồng ý điều khoản, phải chờ anh tự bấm "Cho phép" hoặc bảo em bấm. Tới lúc đó thì chỉ đăng **"Bây giờ"**, và chỉ đăng bài đã công khai trên YouTube ("đã đăng", hoặc "đã hẹn giờ" mà giờ đã qua). Bài còn đang hẹn giờ thì để lần chạy sau.

Dùng Chrome của anh (Claude in Chrome), 1 tab, đóng tab khi xong.

1. Tệp: `.venv\Scripts\python tools\fb_video.py output\NN-*.mp4` → in ra đường dẫn để tải (dùng chung với FB vì công cụ tải tệp chỉ nhận dưới 10 MB).
2. Mở https://www.tiktok.com/tiktokstudio/upload?lang=vi-VN. Thấy trang đăng nhập thì dừng lại và báo anh. `find` "file-input (hidden)" → `file_upload` tệp ở bước 1 → đợi ~8 giây.
3. Hiện hộp "Bật kiểm tra nội dung tự động?" thì bấm **Hủy**, vì đó là cài đặt tài khoản.
4. Ô **Mô tả**: bấm vào, `ctrl+a`, rồi gõ chú thích:
   - tiêu đề (bỏ `#Shorts`);
   - "Câu lệnh mẫu:" kèm nguyên văn dòng `LỆNH:`;
   - "Đã thử trên <công cụ> bản miễn phí. Lưu lại để dùng nhé!";
   - `#MeoAI #ChatGPT #AI #hoccungtiktok ` (có dấu cách cuối), rồi bấm Escape để đóng gợi ý.
5. Bấm **Hiển thị thêm** → bật công tắc **"Nội dung do AI tạo"** (bắt buộc, vì video dùng giọng AI). Để nguyên "Mọi người" và "Bình luận".
6. Bật công tắc **Kiểm tra bản quyền nhạc** trong mục "Kiểm tra" (chỉ áp dụng cho bài này) → đợi báo không có vấn đề. Báo vi phạm thì KHÔNG đăng, dừng lại và báo anh.
7. Thời điểm đăng: **Bây giờ** → bấm **Đăng**. Không bấm quảng bá hay Promote.
8. Mở https://www.tiktok.com/tiktokstudio/content → `get_page_text` (max 3000) thấy bài mới. Có rồi thì ghi `· TT dd/mm` vào cột ghi chú của lịch, và `agent.py note "bài NN: đã đăng TikTok dd/mm"`.

Không đổi cài đặt tài khoản, không bấm "Kiếm tiền" hay quảng cáo. Gặp captcha, xác minh, cảnh báo vi phạm hoặc bị đăng xuất thì dừng lại và báo anh.
