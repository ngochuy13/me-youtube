# Đăng video lên TikTok "dev.aidungngay"

Mỗi bài đã lên YouTube cũng đăng lên TikTok (anh tạo tài khoản và đã đăng nhập sẵn trong Chrome, 10/12/2026). Cột ghi chú trong `content/calendar.md` đã có `TT` nghĩa là đã đăng, không đăng lại.

**Hẹn giờ cùng YouTube** (anh cho phép lưu video để đăng theo lịch, 10/12/2026): vừa `upload.py upload` xong bài nào (YouTube hẹn giờ) thì **hẹn giờ TikTok cùng giờ** ngay trong lần chạy đó, như Reel FB. Bài đã công khai trên YouTube mà chưa có `TT` (đăng bù) → đăng **"Bây giờ"**. TikTok chỉ cho hẹn từ 15 phút tới 10 ngày tới.

Dùng Chrome của anh (Claude in Chrome), 1 tab, đóng tab khi xong.

1. Tệp: `.venv\Scripts\python tools\fb_video.py output\NN-*.mp4` → in ra đường dẫn để tải (dùng chung với FB vì công cụ tải tệp chỉ nhận dưới 10 MB). Chạy lại **ngay trước khi tải lên**; báo DỪNG thì chờ/dựng lại. Bài đã lên lịch trên TikTok không sửa được nữa, sai là phải xoá đăng lại.
2. Mở https://www.tiktok.com/tiktokstudio/upload?lang=vi-VN. Thấy trang đăng nhập thì dừng lại và báo anh. `find` "file-input (hidden)" → `file_upload` tệp ở bước 1 → đợi ~8 giây. Trang hỏi "Video bạn đang chỉnh sửa chưa được lưu. Tiếp tục chỉnh sửa?" → bấm **Hủy bỏ** trước (bản nháp cũ dở dang), rồi mới tải tệp.
3. Hiện hộp "Bật kiểm tra nội dung tự động?" thì bấm **Hủy**, vì đó là cài đặt tài khoản.
4. Ô **Mô tả**: bấm vào, `ctrl+a`, rồi gõ chú thích:
   - tiêu đề (bỏ `#Shorts`);
   - "Câu lệnh mẫu:" kèm nguyên văn dòng `LỆNH:`;
   - 1 câu nói đã thử trên công cụ nào: ghi **đúng tên trong dòng `tested:`** của kịch bản (vd. thử bằng Qwen3 8B trên máy thì ghi vậy), không viết đã thử trên ChatGPT/Gemini khi chưa mở nó + 1 câu rủ lưu hoặc gửi cho người cần, viết mới theo nội dung bài (đừng lặp nguyên câu của bài trước);
   - `#MeoAI #ChatGPT #AI #hoccungtiktok ` (có dấu cách cuối), rồi bấm Escape để đóng gợi ý.
5. Bấm **Hiển thị thêm** → bật công tắc **"Nội dung do AI tạo"** (bắt buộc, vì video dùng giọng AI và ảnh do AI tạo/sửa). Để nguyên "Mọi người" và "Bình luận".
   - **Kiểm lại trước khi đăng:** `find` "Nội dung do AI tạo" → công tắc phải ở trạng thái bật (checked / aria-checked=true). Chưa bật → bấm lại rồi kiểm lần nữa. Vẫn không bật được → KHÔNG đăng, dừng lại và báo anh.
   - Lý do (13/12/2026): bài "Xoá 1 người khỏi ảnh" đăng 10/12 12:46 bị TikTok **tự gắn nhãn "Do AI tạo"** = lúc đăng công tắc chưa bật. Để TikTok tự phát hiện nhiều lần là bị coi là cố tình không khai báo (có thể bị gỡ bài, giảm phân phối). Bị TikTok gắn nhãn đúng thì **không khiếu nại**.
6. Bật công tắc **Kiểm tra bản quyền nhạc** trong mục "Kiểm tra" (chỉ áp dụng cho bài này) → đợi báo không có vấn đề. Báo vi phạm thì KHÔNG đăng, dừng lại và báo anh.
7. Thời điểm đăng:
   - Bài YouTube còn đang hẹn giờ → chọn **Lên lịch** → chọn ngày và giờ trùng giờ YouTube (múi GMT+7) → bấm nút **Lên lịch** cuối trang.
   - Bài YouTube đã công khai → **Bây giờ** → bấm **Đăng**.
   - Không bấm quảng bá hay Promote.
8. Mở https://www.tiktok.com/tiktokstudio/content → `get_page_text` (max 3000) thấy bài mới. Có rồi thì ghi vào cột ghi chú của lịch `· TT dd/mm` (đăng ngay) hoặc `· TT hẹn dd/mm HH:MM` (hẹn giờ), và `agent.py note "bài NN: TikTok …"`.

Không đổi cài đặt tài khoản, không bấm "Kiếm tiền" hay quảng cáo. Gặp captcha, xác minh, cảnh báo vi phạm hoặc bị đăng xuất thì dừng lại và báo anh.
