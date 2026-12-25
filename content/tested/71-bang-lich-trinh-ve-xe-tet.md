---
model: Gemini (gemini.google.com/app, tài khoản thường, chế độ Tự động)
date: 25/12/2026
ảnh: content/sample_img/ve1-minh.png, ve2-lan.png, ve3-minh2.png (3 ảnh vé xe MẪU tự tạo bằng PIL — dữ liệu giả: Minh, Lan — không phải vé thật của ai)
---
## Hỏi
Đây là 3 vé xe về quê ăn Tết của cả nhà (chụp riêng từng vé). Gộp lại thành 1 bảng lịch trình, sắp theo ngày và giờ xuất bến tăng dần, ghi rõ tên người/tuyến/giờ/số ghế. Nếu có chuyến nào trùng giờ hoặc gần sát giờ nhau (cách dưới 1 tiếng) thì cảnh báo rõ.
(kèm 3 ảnh vé xe đính kèm: vé 1 - Minh, Hà Nội-Nam Định, 28/01/2027 14:00; vé 2 - Lan, Hà Nội-Thái Bình, 28/01/2027 14:45; vé 3 - Minh, Hà Nội-Hải Phòng, 29/01/2027 08:00)

## Đáp
Dưới đây là bảng lịch trình tổng hợp từ 3 vé xe, được sắp xếp theo ngày và giờ xuất bến tăng dần:

| Ngày | Giờ xuất bến | Họ tên | Tuyến | Nhà xe | Số ghế |
|---|---|---|---|---|---|
| 28/01/2027 | 14:00 | Minh | Hà Nội - Nam Định | Hoàng Long | A12 |
| 28/01/2027 | 14:45 | Lan | Hà Nội - Thái Bình | Đức Phúc | B07 |
| 29/01/2027 | 08:00 | Minh | Hà Nội - Hải Phòng | Hoàng Long | C03 |

Cảnh báo giờ sát nhau (cách dưới 1 tiếng): Ngày 28/01/2027, hai chuyến của Minh (xuất bến lúc 14:00) và Lan (xuất bến lúc 14:45) chỉ cách nhau 45 phút. Nếu cả nhà đi chung ra bến hoặc tiễn nhau, mọi người nên chủ động sắp xếp thời gian di chuyển sớm để tránh cập rập.

## Ghi chú
Thử thật qua giao diện web gemini.google.com (không phải API, vì cần tính năng vision đọc nhiều ảnh cùng lúc). Gemini đọc đúng toàn bộ chữ trên cả 3 ảnh (tên, tuyến, giờ, số ghế, tên nhà xe), gộp đúng thứ tự thời gian và PHÁT HIỆN ĐÚNG cảnh báo 45 phút giữa 2 chuyến — xác nhận tính năng vision + suy luận hoạt động thật, không bịa. Ảnh là vé MẪU tự tạo (PIL, dữ liệu giả Minh/Lan), không phải vé thật của gia đình anh; lời đọc trong kịch bản phải nói rõ "vé mẫu" / "thử với 3 vé mẫu", không nói đây là vé thật của gia đình. Lưu ý: lần thử đầu (giờ cách nhau 1g30, không có cảnh báo) cho kết quả đúng là "không trùng giờ" — đã đổi giờ vé 2 gần hơn (14:45) để minh hoạ rõ tính năng cảnh báo cho video.
