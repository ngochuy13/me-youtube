# Đăng YouTube qua Chrome (khi token API hỏng)

> Từ 24/12/2026: `upload.py chrome` chỉ nhận video đã nghiệm thu. Bình thường dây chuyền làm việc này rồi gửi sự kiện `pipe_fix` bảo đăng qua Chrome; bài dựng tay thì tự xem ảnh `output/NN-*-qa.png` rồi `tools\pipeline.py duyet NN`. Ghi `upload.py mark` xong là dây chuyền tự đóng sổ.

Anh duyệt 18/12/2026: "browser tao luôn login hết rồi". Token API hỏng thì **không dừng đăng bài**. Đăng qua YouTube Studio trên Chrome của anh (đã đăng nhập sẵn kênh Dev · AI Dùng Ngay), rồi vẫn báo anh chạy `upload.py login`.

**Chỉ dùng khi** `upload.py check` báo DỪNG/RefreshError. Token còn tốt → luôn dùng `upload.py upload` (rẻ token hơn).

## Không được làm
- **Không nhập mật khẩu, mã 2FA, không bấm cấp quyền OAuth.** Studio đòi đăng nhập, chọn tài khoản hay xác minh → dừng, `send` báo anh.
- Không đổi cài đặt kênh. Chỉ dùng hộp thoại tải video lên.
- Không đăng trùng: trước khi tải, mở `https://studio.youtube.com/channel/UCl5qcTM7EwbdFQOxD5EUB2w/videos/short` và `find` tên bài. Đã có → không tải lại, chỉ `upload.py mark`.

## Các bước
1. `.venv\Scripts\python -X utf8 tools\upload.py chrome content\scripts\NN-*.md` (thêm `now` nếu giờ trong lịch đã qua).
   Lệnh này kiểm QA, ngày thử mẹo, trạng thái lịch giống `upload`; báo DỪNG thì không đăng. Nó in JSON: tệp video, tiêu đề, mô tả, ngày giờ, nhãn AI.
2. Mở tab mới `https://studio.youtube.com/channel/UCl5qcTM7EwbdFQOxD5EUB2w/videos/upload?d=ud`. Kiểm tên kênh trên trang là **Dev · AI Dùng Ngay** (sai kênh → dừng).
3. `file_upload` tệp `tep_video` vào ô chọn tệp.
4. **Chi tiết:** dán `tieu_de` vào Tiêu đề, `mo_ta` vào Mô tả (xoá chữ có sẵn trước). Đối tượng: **Không, nội dung này không dành cho trẻ em**.
   Mở "Hiện thêm": **Nội dung bị thay đổi = `nhan_noi_dung_thay_doi`** (giọng AI → Có), Thẻ = `the`, Danh mục = Giáo dục.
   Bật xong nhãn nội dung bị thay đổi thì `find` kiểm nó đã chọn đúng. Không chọn được → không đăng.
5. Bấm Tiếp qua "Thành phần video" và "Kiểm tra". Bước Kiểm tra báo **bản quyền/vi phạm** → dừng, để video ở Riêng tư, báo anh.
6. **Chế độ hiển thị:** `che_do` = "Lên lịch" → chọn Lên lịch, đặt `ngay` + `gio` (múi giờ Việt Nam). `Công khai ngay` → chọn Công khai.
7. Bấm Lên lịch / Xuất bản. Lấy link video trong hộp thoại xong (dạng `https://youtube.com/shorts/<id>`).
8. `.venv\Scripts\python -X utf8 tools\upload.py mark NN <link>` (thêm `now` nếu đăng ngay) → lịch chuyển "đã hẹn giờ"/"đã đăng".
9. `agent.py note "bài NN: YouTube qua Chrome <link>, hẹn dd/mm HH:MM"`, rồi hẹn FB + TikTok cùng giờ như bình thường.
10. Đóng tab Studio.

Tiết kiệm token: dùng `find`/`get_page_text` (max_chars ≤ 6000), gom thao tác vào `browser_batch`, ảnh chụp chỉ khi `find` không ra, `scale` ≤ 0.5.
