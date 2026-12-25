---
model: qwen3:8b
date: 25/12/2026
---
## Hỏi
Đây là lỗi mình gặp khi chạy code. Giải thích bằng tiếng Việt dễ hiểu: lỗi này là gì, vì sao xảy ra, và chỉ đúng dòng/chỗ cần sửa. Không cần sửa hộ cả file, chỉ cần chỉ đúng chỗ sai. Trả lời ngắn gọn, không dùng khối code markdown.

Traceback (most recent call last):
  File "app.py", line 12, in <module>
    print(danh_sach[5])
IndexError: list index out of range
(danh_sach chỉ có 3 phần tử: ["Lan", "Minh", "Hoa"])

## Đáp
Lỗi này là **IndexError: list index out of range**.  
Nguyên nhân: bạn đang truy cập phần tử thứ 6 (index 5) của danh sách, nhưng danh sách chỉ có 3 phần tử (index 0, 1, 2).  
Chỗ cần sửa: dòng `print(danh_sach[5])` → thay bằng index hợp lệ (ví dụ: 0, 1, 2).
