---
title: Mail chưa đọc, Gemini soạn sẵn nháp trả lời chờ duyệt
description: Tạo 1 "tác vụ" (Gemini Tasks) chạy mỗi sáng — tự đọc email chưa đọc trong Gmail, soạn sẵn email trả lời phù hợp, LƯU NHÁP để bạn duyệt trước khi gửi, không tự gửi khi chưa đồng ý. Gemini Tasks bản miễn phí, mở thêm Việt Nam từ 02/12/2026.

Câu lệnh: Tạo tác vụ: Mỗi sáng 7 giờ, đọc các email CHƯA ĐỌC trong hộp thư đến Gmail của tôi. Với mỗi email cần trả lời, soạn sẵn 1 email trả lời phù hợp, ngắn gọn, đúng giọng công việc, và LƯU NHÁP (không gửi). Gửi tôi danh sách các nháp đã soạn để tôi duyệt trước khi gửi đi.

Bình luận TASK để mình gửi 2 biến thể tác vụ: nhắc lịch họp ngày mai + tóm tắt email quan trọng cuối ngày.
tags: #Shorts #MeoAI #Gemini
tool: Gemini Tasks (bản miễn phí, mở thêm Việt Nam từ 02/12/2026) — cần nối Gmail khi tạo tác vụ lần đầu
theme: neon
CÔNG CỤ: Gemini Tasks (gemini.google.com, mục "Tasks"/biểu tượng lịch bên trái) — cần tài khoản Gmail cá nhân, tự bật quyền truy cập Gmail khi tạo tác vụ đầu tiên
CẦN THỬ LẠI: có, CHƯA thử thật được — ĐÃ TỰ THỬ 14/12/2026 bằng Chrome (Gemini đăng nhập sẵn, chuyển mode "Nhiệm vụ", dán đúng câu LỆNH, chụp content/clips/40-lenh-gemini-tasks.png) nhưng BỊ CHẶN ở bước bắt buộc trước khi tạo bất kỳ tác vụ nào: hộp thoại "Giao nhiệm vụ cho Gemini" xin CẤP QUYỀN RỘNG (Gemini dùng dữ liệu từ "các ứng dụng có kết nối", Trí thông minh cá nhân, các trang web đã đăng nhập, vị trí…; và có thể CHIA SẺ cho bên thứ 3 tên, thông tin liên hệ, tệp, mức ưu tiên, thông tin nhạy cảm) — áp dụng cho MỌI tác vụ Gemini Tasks, không riêng việc đọc Gmail. Đây là cấp quyền kiểu OAuth/kết nối tài khoản thật, cần anh duyệt trước khi bấm "Tiếp tục", nên đã dừng và bấm "Không, cảm ơn" — KHÔNG tạo tác vụ thật, KHÔNG xác nhận được Gemini có đọc đúng mail/soạn đúng nháp như tin tức mô tả hay không. CHƯA ĐƯỢC DỰNG VIDEO cho tới khi anh duyệt bước cấp quyền này và agent thử lại xác nhận đúng hành vi (chỉ lưu nháp, không tự gửi).
quay: Khung Gemini Tasks: tạo tác vụ mới → dán câu lệnh LỆNH → bật chạy mỗi sáng 7h → (sau khi chạy) mở danh sách nháp email đã soạn sẵn, mở 1 nháp xem nội dung thật.
GỬI: Bộ 2 biến thể tác vụ Gemini — (1) NHẮC LỊCH HỌP: mỗi sáng 7h nhắc các cuộc họp trong ngày kèm link/tài liệu liên quan; (2) TÓM TẮT CUỐI NGÀY: 17h tổng hợp các email quan trọng chưa trả lời trong ngày, xếp theo mức khẩn. Ai bình luận "TASK" thì gửi đủ 2 bản.
---

## hook
CHỮ:
! Mail chưa đọc, nháp đã soạn sẵn
Gemini làm trước, bạn chỉ duyệt
CLIP: [CẦN CHỤP khi có Chrome] 40-ket-qua-nhap-mail.png — ảnh danh sách nháp email Gemini Tasks soạn sẵn (chụp khi tự thử thật)
ĐỌC: Mail chưa đọc đã có sẵn nháp trả lời — Gemini làm trước, bạn chỉ việc duyệt.

## tinh-huong
CHỮ:
Sáng mở hộp mail, việc nào cũng phải trả lời
Ngồi gõ từng cái, mất cả giờ mới xong
ĐỌC: Sáng mở hộp mail là thấy việc nào cũng phải trả lời, ngồi gõ từng cái thì mất cả giờ mới xong.

## lenh
LỆNH: Tạo tác vụ: Mỗi sáng 7 giờ, đọc các email CHƯA ĐỌC trong hộp thư đến Gmail của tôi. Với mỗi email cần trả lời, soạn sẵn 1 email trả lời phù hợp, ngắn gọn, đúng giọng công việc, và LƯU NHÁP (không gửi). Gửi tôi danh sách các nháp đã soạn để tôi duyệt trước khi gửi đi.
CLIP: 40-lenh-gemini-tasks.png
ĐỌC: Dán câu lệnh này khi tạo tác vụ mới trong Gemini Tasks, đổi giờ chạy theo thói quen của bạn. Chụp lại nhé.
GIỮ: 9

## cach-dung
CHỮ:
Nối Gmail khi Gemini hỏi quyền lần đầu
Nháp luôn chờ bạn duyệt, không tự gửi
ĐỌC: Lần đầu tạo tác vụ, Gemini sẽ hỏi quyền nối với Gmail — đồng ý xong là tác vụ tự chạy mỗi sáng. Nháp luôn chờ bạn duyệt, Gemini không tự gửi email.

## ket-qua
CHỮ:
> Danh sách nháp email đã soạn sẵn
Bạn chỉ đọc, sửa 1 câu rồi gửi
CLIP: [CẦN CHỤP khi có Chrome] 40-ket-qua-nhap-mail.png — danh sách nháp email Gemini Tasks soạn, mở 1 nháp xem nội dung thật
ĐỌC: Mỗi sáng mở ra là có sẵn danh sách nháp trả lời — bạn chỉ cần đọc, sửa lại một câu nếu cần rồi gửi.

## ket
CHỮ:
Mẹo 40/30 · mẹo tiếp theo mai
! Lưu lại để dùng
Bạn muốn Gemini Tasks lo việc gì mỗi sáng?
ĐỌC: Lưu lại để dùng khi cần. Bạn muốn Gemini Tasks lo việc gì mỗi sáng cho bạn?
