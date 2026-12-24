---
title: Nhờ Gemini lọc mail chưa đọc, soạn sẵn nháp trả lời
description: Gemini ở chế độ "Nhiệm vụ" đọc mail chưa đọc trong Gmail, mail nào cần trả lời thì soạn nháp để bạn duyệt. Lần đầu dùng, Gemini sẽ hỏi quyền xem dữ liệu, bạn đọc kỹ rồi hẵng đồng ý. Luôn mở nháp ra đọc lại trước khi gửi.
Câu lệnh: Chỉ làm 1 lần ngay bây giờ, không đặt lịch lặp lại: đọc tối đa 3 email CHƯA ĐỌC mới nhất trong hộp thư đến Gmail của tôi. Với mỗi email cần trả lời, soạn sẵn 1 email trả lời ngắn gọn, đúng giọng công việc, và LƯU NHÁP. Tuyệt đối KHÔNG gửi, không xoá, không bấm liên kết nào. Xong thì liệt kê các nháp đã lưu.
tags: #Shorts #MeoAI #Gemini
tool: Gemini, chế độ "Nhiệm vụ" (gemini.google.com), cần nối Gmail
theme: rung
style: anim
tested: Gemini chế độ Nhiệm vụ (model Heli), 24/12/2026, thử tay trên hộp mail thật — lần 1 đọc 3 mail chưa đọc, đều là mail tự động nên lưu 0 nháp; lần 2 chỉ đích danh 1 mail thì lưu đúng 1 nháp. Kiểm lại trong Gmail: có 1 nháp mới, không mail nào bị gửi. Chưa thử đặt lịch chạy mỗi sáng nên không nói trong video.
---

## hook
CHỮ:
> AI đọc mail, soạn nháp
HÌNH: 📬 → 📝
ĐỌC: AI đọc mail, soạn sẵn nháp.

## van-de
HÌNH: 😩 📧
ĐỌC: Mail chưa đọc cả đống, mà mở từng cái ra mới biết cái nào cần trả lời.

## lenh
LỆNH: Chỉ làm 1 lần ngay bây giờ, không đặt lịch lặp lại: đọc tối đa 3 email CHƯA ĐỌC mới nhất trong hộp thư đến Gmail của tôi. Với mỗi email cần trả lời, soạn sẵn 1 email trả lời ngắn gọn, đúng giọng công việc, và LƯU NHÁP. Tuyệt đối KHÔNG gửi, không xoá, không bấm liên kết nào. Xong thì liệt kê các nháp đã lưu.
ĐỌC: Mở Gemini, chuyển sang chế độ Nhiệm vụ rồi dán câu lệnh này. Nhớ giữ nguyên đoạn chỉ lưu nháp, tuyệt đối không gửi.
GIỮ: 10

## ket-qua
HỎI: (3 mail mới nhất)
ĐÁP:
Không có email nào cần trả lời,
nên 0 nháp đã được lưu.
ĐỌC: Mình thử thật: ba mail mới nhất đều là mail tự động, nên nó bỏ qua hết, không soạn bừa.

## nhap
HÌNH: 📝 ✅
CHỮ:
1 nháp, chưa gửi gì
ĐỌC: Mình chỉ đích danh một mail, nó lưu đúng một nháp trong Gmail, không tự gửi gì cả.

## luu-y
HÌNH: 🔐 👀
ĐỌC: Lần đầu, Gemini sẽ hỏi quyền xem dữ liệu của bạn. Đọc kỹ rồi hẵng đồng ý, và luôn xem lại nháp trước khi gửi.

## ket
CHỮ:
! Mấy mail chưa đọc?
Đếm thử xem
ĐỌC: Lưu lại để dùng. Hộp thư của bạn đang còn bao nhiêu mail chưa đọc? Mai có mẹo nữa.
