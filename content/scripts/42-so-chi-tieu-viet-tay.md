---
title: Sổ chi tiêu viết tay ra bảng danh mục — Gemini free
description: Sổ tay chi tiêu viết tay, chữ nguệch ngoạc, cộng tay dễ sai? Chụp 1 tấm ảnh, dán vào Gemini, xin gộp theo danh mục (ăn uống, đi lại, sinh hoạt...) kèm tổng từng khoản — không cần cộng tay, không bỏ sót dòng nào.
Câu lệnh: Đây là ảnh chụp 1 trang sổ tay chi tiêu tôi viết tay. Hãy đọc toàn bộ các dòng chi tiêu và số tiền, bỏ qua dòng nào bị gạch ngang (đã trả lại/huỷ), rồi gộp theo danh mục (ví dụ: Ăn uống, Đi lại, Hoá đơn/Sinh hoạt, Khác) và trả về bảng gồm: Danh mục, Các khoản trong danh mục, Tổng tiền danh mục, cuối cùng là 1 dòng Tổng cộng. Không tự bịa thêm khoản không có trong ảnh.
Xem tiếp loạt CHỤP ẢNH RA BẢNG: https://youtube.com/shorts/6MLgRVagGU0 (hoá đơn/bảng số liệu bất kỳ → Gemini)
Bình luận SỔ để mình gửi thêm 2 mẫu: gộp chi tiêu theo tháng (nhiều tuần), và so sánh chi tiêu tuần này với tuần trước.
tags: #Shorts #MeoAI #Gemini
tool: Gemini (bản miễn phí, đọc ảnh) — dùng được cả ChatGPT, Copilot
theme: chanh
CÔNG CỤ: Gemini free (gemini.google.com, trò chuyện tạm thời — tải ảnh sổ tay + câu lệnh ở trên)
tested: Gemini free, trò chuyện tạm thời, thu gọn thanh bên, 18/12/2026 — không có sổ tay thật trong tay nên dựng 1 trang sổ chi tiêu viết tay MẪU (12 dòng, có 1 dòng gạch ngang "đã trả lại") bằng trang HTML riêng (font chữ viết tay) rồi chụp qua Chrome để thử đúng quy trình "ảnh → Gemini → bảng danh mục" như người xem sẽ làm với sổ thật. Kết quả: Gemini đọc đúng toàn bộ 11 dòng còn tính (bỏ đúng dòng gạch ngang "áo thun sale 129k"), gộp đúng 4 danh mục (Ăn uống 159k, Đi lại 182k, Hoá đơn/Sinh hoạt 139k, Khác 160k), tự cộng đúng Tổng cộng 640k, không bịa thêm khoản nào. Ảnh thật: content/clips/42-lenh-gemini.png (đã tải ảnh + dán lệnh), content/clips/42-ket-qua-danh-muc.png (bảng Gemini trả về).
quay: Khung chat Gemini (trò chuyện tạm thời): tải lên 1 ảnh sổ tay chi tiêu thật → dán câu lệnh → Gemini trả bảng gộp theo danh mục kèm tổng từng khoản.
GỬI: Bộ 2 mẫu thêm — (1) GỘP THEO THÁNG: câu lệnh gộp nhiều trang sổ tay của cả tháng thành 1 bảng theo danh mục + theo tuần; (2) SO SÁNH TUẦN: câu lệnh so sánh chi tiêu tuần này với tuần trước, chỉ ra danh mục nào tăng. Ai bình luận "SỔ" thì gửi đủ 2 mẫu.
---

## hook
CHỮ:
Sổ chi tiêu viết tay lộn xộn
Gemini gộp theo danh mục 10 giây
CLIP: 42-ket-qua-danh-muc.png
ĐỌC: Sổ chi tiêu viết tay lộn xộn, Gemini gộp gọn danh mục.

## tinh-huong
CHỮ:
Ghi tay từng dòng rồi để đó
Cuối tuần cộng tay, dễ sai, dễ quên
ĐỌC: Ghi tay từng dòng chi tiêu rồi để đó, tới cuối tuần ngồi cộng tay lại vừa mất công vừa dễ sai, dễ quên.

## lenh
LỆNH: Đây là ảnh chụp 1 trang sổ tay chi tiêu tôi viết tay. Hãy đọc toàn bộ các dòng chi tiêu và số tiền, bỏ qua dòng nào bị gạch ngang (đã trả lại/huỷ), rồi gộp theo danh mục (ví dụ: Ăn uống, Đi lại, Hoá đơn/Sinh hoạt, Khác) và trả về bảng gồm: Danh mục, Các khoản trong danh mục, Tổng tiền danh mục, cuối cùng là 1 dòng Tổng cộng. Không tự bịa thêm khoản không có trong ảnh.
CLIP: 42-lenh-gemini.png
ĐỌC: Chụp ảnh trang sổ tay chi tiêu của bạn, tải lên Gemini kèm câu lệnh này. Chụp lại nhé.
GIỮ: 9

## ket-qua
CHỮ:
> Đúng 4 danh mục, không bỏ sót dòng
Tổng khớp 640 nghìn — không bịa thêm
CLIP: 42-ket-qua-danh-muc.png
ĐỌC: Gemini gộp đúng 4 danh mục, bỏ đúng dòng đã gạch ngang, tổng cộng khớp y hệt — không bịa thêm khoản nào ngoài sổ tay.

## cach-dung
CHỮ:
Chữ hơi khó đọc vẫn cứ thử
Muốn thêm danh mục riêng, ghi thẳng vào câu lệnh
ĐỌC: Chữ viết tay hơi khó đọc cũng cứ thử, Gemini sẽ đọc hết mức có thể và báo chỗ không chắc; muốn thêm danh mục riêng như "con cái" hay "tiết kiệm" thì chỉ cần ghi thẳng vào câu lệnh.

## ket
CHỮ:
Mẹo 42/30 · mẹo tiếp theo mai
! Lưu lại để dùng
Sổ chi tiêu của bạn đang ghi tay hay ghi app?
ĐỌC: Lưu lại để dùng khi cần. Sổ chi tiêu của bạn đang ghi tay hay ghi trên app?
