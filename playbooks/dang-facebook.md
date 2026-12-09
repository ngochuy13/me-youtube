# Đăng Reel lên trang Facebook "Dev . AI Dùng Ngay"

Đăng YouTube là đăng cả Facebook. Mỗi bài đã lên YouTube mà cột ghi chú trong `content/calendar.md` chưa có `FB` thì đăng Reel bằng Chrome của anh (Claude in Chrome).

1. Mở https://www.facebook.com/profile.php?id=100093430483860. Nếu đang ở hồ sơ cá nhân thì bấm "Switch" để chuyển sang trang.
2. Mở https://www.facebook.com/reels/create. Dùng `find` tìm ô chọn tệp bị ẩn, rồi `file_upload` tệp `output/NN-*.mp4`.
3. Gõ chú thích gồm:
   - tiêu đề;
   - "Câu lệnh mẫu:" kèm nguyên văn dòng `LỆNH:`;
   - câu "Đã thử trên <công cụ> bản miễn phí. Lưu lại để dùng nhé!";
   - hashtag `#MeoAI #ChatGPT #AI`.
4. Đợi Facebook kiểm tra bản quyền xong rồi bấm Next. Bật "Add AI label", rồi bấm Post.
5. Chờ khoảng 30 giây, mở tab Reels của trang và xem bài mới đã hiện chưa. Có rồi thì ghi `· FB dd/mm` vào cột ghi chú của lịch, và ghi `agent.py note "bài NN: đã lên FB"`.

Không bấm Boost. Không đổi cài đặt trang. Gặp captcha, cảnh báo bản quyền hoặc bị đăng xuất thì dừng lại và báo anh.
