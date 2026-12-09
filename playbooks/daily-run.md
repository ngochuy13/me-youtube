# Việc hằng ngày (prompt cho lịch chạy tự động, 21:30)

Dán nguyên khối dưới đây làm prompt của tác vụ hẹn giờ. Thư mục làm việc: gốc repo `me-youtube`. Nên chạy bằng model nhẹ (Sonnet).

```text
Em là agent vận hành kênh YouTube theo CLAUDE.md của repo này. Đọc CLAUDE.md mục 2, 3, 5, 6 (không đọc cả repo). Tiết kiệm token: không chụp màn hình, không mở trình duyệt nếu API làm được.

Lệnh python: `$env:PYTHONUTF8=1; .venv\Scripts\python`

1. `tools\upload.py check`. Báo "DỪNG" → ghi 1 dòng vào logs/journal.md, kết thúc, báo anh. KHÔNG chạy `login`.
2. Mở content/calendar.md. Bài hôm nay có trạng thái "đã hẹn giờ" và giờ đăng đã qua → đổi thành "đã đăng".
3. Bài NGÀY MAI (và ngày kia nếu còn hạn mức) chưa "đã hẹn giờ":
   - chưa có kịch bản → viết content/scripts/NN-ten-ngan.md theo công thức mục 3 và mẫu 01-prompt-4-phan.md;
   - mẹo phải kiểm chứng được: nếu chưa tự thử được trên công cụ thật thì để `tested: CHƯA`, ghi nhật ký, báo anh — KHÔNG bịa ngày thử;
   - `tools\make_video.py <kịch bản>` → kiểm tra độ dài 30–45s;
   - qua 3 câu hỏi chất lượng → `tools\upload.py upload <kịch bản>` (tự hẹn giờ + cập nhật lịch).
3b. Nếu hôm nay là THỨ NĂM: viết kịch bản video dài Chủ nhật này (bài 31–34, `format: long`, có `CHƯƠNG:`, mỗi mục 1 `CLIP:`), ghi vào nhật ký "chờ anh thu giọng + quay clip". Thứ Bảy: có bản thu thì dựng + đăng.
4. `tools\upload.py comments 20` → trả lời tối đa 20 bình luận đúng chủ đề bằng `tools\upload.py reply <id> <nội dung>`; bỏ qua spam/khiêu khích.
5. `tools\upload.py stats` → chép bảng vào nhật ký.
6. Ghi logs/journal.md ≤ 8 dòng theo mẫu. Commit + push (không commit output/, token, client_secret).
Gặp captcha, cảnh báo bản quyền, lỗi quota, lỗi lạ → dừng ngay, ghi nhật ký, báo anh. Không sửa quá 3 mục lịch mỗi lần chạy.
Báo cáo cuối ≤ 10 dòng.
```
