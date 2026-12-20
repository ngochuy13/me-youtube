---
title: Lịch viết tay rối → bảng rõ từng ngày — Claude free
description: Lịch tuần viết tay, chữ chen nhau, gạch xoá đổi giờ liên tục? Chụp 1 tấm ảnh, dán vào Claude, xin gõ lại thành bảng rõ theo từng ngày — chỗ nào gạch xoá sửa thì lấy đúng chữ sửa, không bịa thêm việc nào không có trong ảnh.
Câu lệnh: Đây là ảnh chụp 1 trang lịch tuần tôi viết tay. Hãy gõ lại thành 1 bảng rõ ràng theo từng ngày (Thứ 2 đến Chủ nhật), mỗi ngày liệt kê việc + giờ. Nếu có chữ gạch ngang kèm chữ sửa bên cạnh thì lấy theo chữ sửa, bỏ chữ gạch ngang. Không tự bịa thêm việc nào không có trong ảnh.
Xem tiếp loạt CHỤP ẢNH RA BẢNG: https://youtube.com/shorts/bn1IQBpHKa4 (sổ chi tiêu viết tay → bảng theo danh mục)
tags: #Shorts #MeoAI #Claude
tool: Claude (bản miễn phí, đọc ảnh) — dùng được cả ChatGPT, Gemini
theme: rung
CÔNG CỤ: Claude free (claude.ai — tải ảnh lịch viết tay + câu lệnh ở trên)
tested: Claude free, 20/12/2026 — không có lịch viết tay thật trong tay nên dựng 1 trang lịch tuần MẪU (10 dòng, có 2 chỗ gạch ngang kèm chữ sửa: 1 chỗ đổi giờ "sáng" thành "trưa 12h", 1 chỗ dời việc từ Thứ 3 qua Thứ 5) bằng trang HTML riêng (font chữ viết tay) rồi chụp qua Chrome để thử đúng quy trình "ảnh → Claude → bảng theo ngày" như người xem sẽ làm với lịch thật. Kết quả (đã tự đối chiếu từng dòng với ảnh gốc): Claude xếp đúng cả 7 ngày Thứ 2 → Chủ nhật, xử lý đúng cả 2 chỗ gạch xoá (bỏ "Học tiếng Anh" khỏi Thứ 3, giữ đúng ở Thứ 5; đổi "Deadline design" từ sáng sang đúng 12h trưa như chữ sửa), không bịa thêm việc nào ngoài ảnh — riêng dòng Thứ 7 "Dọn nhà" không có giờ trong ảnh gốc, Claude trung thực ghi "Không ghi giờ" thay vì tự đặt giờ. Ảnh thật: content/clips/43-lich-mau.jpg (ảnh lịch viết tay mẫu), content/clips/43-lenh-claude.jpg (đã tải ảnh + dán câu lệnh lên Claude), content/clips/43-ket-qua-bang.jpg (bảng 7 ngày Claude trả về).
quay: Khung chat Claude: tải lên 1 ảnh lịch tuần viết tay thật → dán câu lệnh → Claude trả bảng rõ theo từng ngày, tự xử lý đúng chỗ gạch xoá/sửa mà không bịa thêm việc.
---

## hook
CHỮ:
Lịch viết tay rối tung
Gõ lại rõ từng ngày, 10 giây
CLIP: 43-ket-qua-bang.jpg
ĐỌC: Lịch tuần viết tay rối tung? AI gõ lại rõ từng ngày chỉ trong 10 giây.

## lenh
LỆNH: Đây là ảnh chụp 1 trang lịch tuần tôi viết tay. Hãy gõ lại thành 1 bảng rõ ràng theo từng ngày (Thứ 2 đến Chủ nhật), mỗi ngày liệt kê việc + giờ. Nếu có chữ gạch ngang kèm chữ sửa bên cạnh thì lấy theo chữ sửa, bỏ chữ gạch ngang. Không tự bịa thêm việc nào không có trong ảnh.
CLIP: 43-lenh-claude.jpg
ĐỌC: Chụp ảnh lịch viết tay của bạn, tải lên Claude kèm câu lệnh này.
GIỮ: 9

## ket-qua
CHỮ:
> Đúng cả 7 ngày, đúng cả 2 chỗ sửa
Thiếu giờ thì báo thiếu, không tự bịa
CLIP: 43-ket-qua-bang.jpg
PHÓNG: 53,50,160; 53,64,160
ĐỌC: Claude xếp đúng cả 7 ngày, xử lý đúng cả 2 chỗ gạch xoá sửa giờ — chỗ nào ảnh gốc không ghi giờ thì báo thiếu, không tự đặt bừa.

## tinh-huong
CHỮ:
Lịch viết tay hay gạch xoá, đổi giờ liên tục
Nhìn lại cả tuần muốn hoa mắt
CLIP: 43-lich-mau.jpg
PHÓNG: 45,28,170
ĐỌC: Lịch viết tay hay gạch xoá, đổi giờ liên tục, chữ chen ngang chữ; mở sổ ra nhìn lại cả tuần là muốn hoa mắt.

## cach-dung
CHỮ:
Chỗ gạch xoá cứ gạch, ghi chữ sửa bên cạnh
AI tự lấy theo chữ sửa mới nhất
CLIP: 43-lich-mau.jpg
PHÓNG: 55,50,170
ĐỌC: Cứ viết tay bình thường, gạch xoá thì ghi chữ sửa ngay bên cạnh — AI tự hiểu và lấy theo chữ sửa mới nhất, không cần chép lại sạch sẽ trước khi chụp.

## ket
CHỮ:
Mẹo 43/30 · mẹo tiếp theo mai
! Lưu lại để dùng
Tuần này bạn có lịch nào hay đổi giờ liên tục không?
ĐỌC: Lưu lại để dùng khi cần. Tuần này bạn có lịch nào hay đổi giờ liên tục, phải gạch xoá sửa tới sửa lui không?
