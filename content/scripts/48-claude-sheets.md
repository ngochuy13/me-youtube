---
title: Gõ 1 câu, Claude ra bảng tính — khỏi mở Excel
description: Không cần mở Excel, không cần chọn mẫu — gõ đúng 1 câu mô tả bảng bạn cần, Claude tự tạo bảng tính ngay trong khung chat bằng Claude Sheets, có cả công thức tính tổng thật.
Câu lệnh: Tạo giúp tôi 1 bảng tính theo dõi chi tiêu tháng 12: cột Ngày, Khoản chi, Số tiền, Ghi chú. Thêm sẵn 6 dòng ví dụ (ăn uống, xăng xe, tiền nhà, mua sắm, cà phê, phát sinh) và 1 dòng Tổng cộng cuối bảng tính tổng Số tiền.
Xem tiếp loạt CLAUDE RA BẢNG: https://youtube.com/shorts/oJ8MW-LgdE0 (lịch viết tay → bảng rõ từng ngày)
tags: #Shorts #MeoAI #Claude
tool: Claude (bản miễn phí, Claude Sheets) — tạo bảng tính ngay trong khung chat, không cần mở Excel
theme: sang
CÔNG CỤ: Claude free (claude.ai — gõ thẳng câu mô tả bảng cần tạo, không cần tải file mẫu nào trước)
tested: Claude free, 21/12/2026 — gõ đúng câu lệnh ở trên (chủ đề chi tiêu tháng 12, 4 cột, 6 dòng ví dụ + 1 dòng Tổng cộng). Claude tự nhận ra cần dùng công cụ Claude Sheets, tạo bảng ngay trong khung chat (không mở tab/app nào khác), đúng đủ 4 cột, đúng 6 dòng ví dụ theo thứ tự yêu cầu, dòng Tổng cộng dùng công thức thật =SUM(C2:C7) (xác nhận qua thanh công thức), ra đúng 7.510.000đ (cộng tay lại đúng khớp). Đã tự sửa thử 1 số tiền (cà phê 60.000 → 90.000) để kiểm công thức có thật hay chỉ là chữ tĩnh: Tổng cộng tự đổi thành 7.540.000đ ngay, đúng số lẽ ra phải cộng thêm 30.000đ — xác nhận công thức chạy thật, không phải Claude gõ chết 1 con số. Ảnh thật: content/clips/48-cau-lenh.png (câu lệnh đã gửi + Claude báo "đã dùng Sheets"), content/clips/48-ket-qua-bang.png (bảng 4 cột, 6 dòng, dòng Tổng cộng), content/clips/48-cong-thuc-tong.png (thanh công thức =SUM(C2:C7), đã sửa số xong), content/clips/48-khung-chat-day-du.jpg (toàn cảnh: câu trả lời chữ bên trái + bảng tính bên phải, cùng 1 cửa sổ).
quay: Khung chat Claude: gõ 1 câu mô tả bảng tính cần tạo → Claude tự tạo bảng ngay trong chat bằng Claude Sheets, có công thức tính tổng thật, sửa 1 số là tổng tự cập nhật — không cần mở Excel, không cần tải mẫu.
---

## hook
CHỮ:
Không mở Excel
Gõ 1 câu, bảng tính hiện ra
CLIP: 48-ket-qua-bang.png
PHÓNG: 58,90,1.8
ĐỌC: Gõ 1 câu, Claude tạo ngay bảng tính đủ cột đủ dòng.

## tinh-huong
CHỮ:
Cần bảng chi tiêu, lịch học gấp
Mở Excel, kẻ cột, gõ từng ô mất cả chục phút
CLIP: 48-khung-chat-day-du.jpg
PHÓNG: 68,58,1.6
ĐỌC: Mỗi lần cần gấp 1 bảng chi tiêu hay lịch học, lại phải mở Excel, kẻ cột, canh định dạng từng ô — mất cả chục phút cho một việc đáng ra chỉ mất vài giây.

## lenh
LỆNH: Tạo giúp tôi 1 bảng tính theo dõi chi tiêu tháng 12: cột Ngày, Khoản chi, Số tiền, Ghi chú. Thêm sẵn 6 dòng ví dụ (ăn uống, xăng xe, tiền nhà, mua sắm, cà phê, phát sinh) và 1 dòng Tổng cộng cuối bảng tính tổng Số tiền.
CLIP: 48-cau-lenh.png
PHÓNG: 50,25,1.4
ĐỌC: Chỉ cần gõ đúng câu lệnh này, đổi lại tên bảng và các cột cho đúng việc bạn cần theo dõi.
GIỮ: 9

## ket-qua
CHỮ:
> Ngay trong khung chat, khỏi mở Excel
Đúng 4 cột, 6 dòng, 1 dòng Tổng cộng
CLIP: 48-khung-chat-day-du.jpg
PHÓNG: 20,45,1.3; 65,25,1.3
ĐỌC: Bảng hiện ngay trong khung chat, không cần mở Excel, không cần tải file mẫu nào trước — đúng đủ 4 cột, đúng 6 dòng ví dụ theo thứ tự mình yêu cầu.

## tu-cap-nhat
CHỮ:
Dòng Tổng cộng là công thức thật
Sửa 1 số, tổng tự cập nhật ngay
CLIP: 48-cong-thuc-tong.png
PHÓNG: 30,10,1.8; 60,85,1.8
ĐỌC: Dòng Tổng cộng dùng công thức thật, không phải chữ Claude gõ chết — mình tự sửa thử 1 số tiền, tổng lập tức cộng lại đúng ngay.

## ket
CHỮ:
Mẹo 48/30 · mẹo tiếp theo mai
! Lưu lại để dùng
Bạn muốn Claude làm bảng gì trước: chi tiêu, lịch học hay việc nhà?
ĐỌC: Lưu lại để dùng khi cần. Bạn muốn Claude làm bảng gì trước — chi tiêu, lịch học hay việc nhà?
