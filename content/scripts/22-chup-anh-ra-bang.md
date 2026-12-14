---
title: Chụp hoá đơn, AI ra ngay bảng Excel — Gemini miễn phí
description: Có hoá đơn, bảng viết tay cần nhập lại vào Excel? Chụp 1 tấm ảnh, dán vào Gemini, xin đọc hết số liệu và trả về dạng bảng để dán thẳng vào Excel/Sheets — không cần gõ tay từng dòng.
Câu lệnh: Đây là ảnh chụp hoá đơn/bảng số liệu của tôi. Hãy đọc toàn bộ số liệu trong ảnh và trả về dưới dạng bảng để tôi dán thẳng vào Excel: đặt tên cột rõ ràng theo đúng loại dữ liệu trong ảnh, giữ đúng thứ tự dòng, không bỏ sót dòng nào. Nếu chữ/số nào mờ không chắc đọc đúng thì ghi chú "(không chắc)" ở ô đó thay vì tự đoán bừa.
Bình luận HOÁ ĐƠN để mình gửi thêm 2 mẫu: bảng điểm học sinh và bảng giá viết tay.
tags: #Shorts #MeoAI #Gemini
tool: Gemini (bản miễn phí, đọc ảnh) — dùng được cả ChatGPT, Copilot
theme: dem
CÔNG CỤ: Gemini free (nhập ảnh hoá đơn/bảng viết tay + câu lệnh ở trên)
tested: Gemini free, trò chuyện tạm thời, 14/12/2026 — không có hoá đơn giấy thật trong tay nên dựng 1 ảnh hoá đơn tạp hoá mẫu (5 dòng, có 1 dòng cố ý làm mờ số) bằng trang HTML riêng rồi chụp qua Chrome để thử đúng quy trình "ảnh → Gemini → bảng" như người xem sẽ làm với ảnh thật. Kết quả: Gemini trả đúng bảng 4 cột (Tên hàng/SL/Đơn giá/Thành tiền), giữ đúng thứ tự 5 dòng, không bỏ sót dòng nào, và TỰ đánh dấu đúng dòng số mờ là "(không chắc)" thay vì bịa số — đúng như câu lệnh yêu cầu. Ảnh thật: content/clips/22-lenh-gemini.png (đã tải ảnh + dán lệnh), content/clips/22-ket-qua-bang.png (bảng Gemini trả về).
quay: Khung chat Gemini (trò chuyện tạm thời): tải lên 1 ảnh hoá đơn/bảng viết tay thật → dán câu lệnh → Gemini trả bảng markdown gọn gàng, đúng số liệu trong ảnh.
GỬI: Bộ 2 mẫu thêm — (1) BẢNG ĐIỂM: ảnh bảng điểm viết tay nhiều cột (tên, môn, điểm) ra bảng Excel theo cột; (2) BẢNG GIÁ: ảnh bảng giá/menu viết tay ra bảng 2 cột (tên món, giá). Ai bình luận "HOÁ ĐƠN" thì gửi đủ 2 mẫu.
---

## hook
CHỮ:
! Chụp 1 tấm ảnh hoá đơn
AI trả bảng, dán vào Excel luôn
CLIP: 22-ket-qua-bang.png
ĐỌC: Chụp ảnh hoá đơn, AI trả bảng, dán Excel luôn.

## tinh-huong
CHỮ:
Hoá đơn, bảng viết tay cả chồng
Gõ tay từng dòng vào Excel mất cả buổi
ĐỌC: Hoá đơn giấy, bảng viết tay chất cả chồng, mà gõ tay từng dòng vào Excel thì mất cả buổi, dễ gõ nhầm số.

## lenh
LỆNH: Đây là ảnh chụp hoá đơn/bảng số liệu của tôi. Hãy đọc toàn bộ số liệu trong ảnh và trả về dưới dạng bảng để tôi dán thẳng vào Excel: đặt tên cột rõ ràng theo đúng loại dữ liệu trong ảnh, giữ đúng thứ tự dòng, không bỏ sót dòng nào. Nếu chữ/số nào mờ không chắc đọc đúng thì ghi chú "(không chắc)" ở ô đó thay vì tự đoán bừa.
CLIP: 22-lenh-gemini.png
ĐỌC: Chụp ảnh hoá đơn hoặc bảng của bạn, tải lên Gemini kèm câu lệnh này. Chụp lại nhé.
GIỮ: 9

## cach-dung
CHỮ:
Ảnh mờ, chữ viết tay vẫn đọc được
Có dòng không chắc, AI tự báo
ĐỌC: Kể cả chữ viết tay hơi khó đọc, Gemini vẫn cố đọc được phần lớn — dòng nào không chắc thì AI tự ghi chú lại, không bịa số.

## ket-qua
CHỮ:
> Bảng gọn gàng, đúng cột
Copy dán Excel, không gõ tay
CLIP: 22-ket-qua-bang.png
ĐỌC: Ra ngay một bảng gọn gàng đúng cột, copy dán thẳng vào Excel, không cần gõ tay từng dòng nữa.

## ket
CHỮ:
Mẹo 22/30 · mẹo tiếp theo mai
! Lưu lại để dùng
Bạn hay phải nhập tay loại hoá đơn/bảng nào nhất?
ĐỌC: Lưu lại để dùng khi cần. Bạn hay phải nhập tay loại hoá đơn hay bảng nào nhất?
