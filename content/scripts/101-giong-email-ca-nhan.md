---
title: Email đúng giọng bạn — Gemini Skills tạo 1 lần, dùng mãi
description: Tạo 1 "Kỹ năng" trong Gemini học đúng giọng văn của bạn qua vài email mẫu — từ nay mỗi lần dán nội dung thô (xin nghỉ, báo việc trễ), kỹ năng tự viết thành email hoàn chỉnh đúng giọng bạn, không cần gõ lại cách viết mỗi lần.
Xem tiếp loạt Gemini Skills (góc mẫu biên bản công ty): https://youtube.com/shorts/VsyiMd5WGV4
tags: #Shorts #MeoAI #Gemini
tool: Gemini (bản miễn phí, tính năng Kỹ năng/Skills, mở miễn phí cho mọi người từ 26/12/2026) — tạo 1 lần, gọi lại bằng @tên-kỹ-năng
theme: rung
style: anim
tested: Qwen3 8B chạy trên máy (tools/try_prompt.py), 27/12/2026 — câu trả lời thật ở content/tested/101-giong-email-ca-nhan.md
---

## hook
CHỮ:
> Email: đúng giọng bạn
HÌNH: ✍️ → 📧
ĐỌC: Email xin nghỉ, đúng y giọng bạn.

## van-de
HÌNH: 😓 ⌨️
ĐỌC: Nhờ AI viết email xin nghỉ hay báo việc, câu chữ nghe cứng, không giống cách mình hay viết, lần nào cũng phải sửa lại.

## nap
CHỮ:
Gemini Skills · miễn phí
HÌNH: 💬 → ⚙️
ĐỌC: Gemini vừa mở miễn phí tính năng Kỹ năng cho mọi người — dạy nó đúng giọng văn của mình, dùng lại mãi.

## lenh
HÌNH: ✍️ → 💾
LỆNH: Tạo một kỹ năng tên "Giọng email của tôi". Trước tiên học giọng văn qua 2 email mẫu dưới đây: câu ngắn, xưng "mình", mở đầu nêu thẳng lý do, kết thúc bằng lời cảm ơn ngắn gọn. Từ nay mỗi khi tôi dán nội dung thô (lý do xin nghỉ hoặc việc cần báo), luôn viết lại thành 1 email hoàn chỉnh đúng giọng văn đó. Không bịa thêm chi tiết tôi không nói.
MẪU:
Email mẫu 1 (giọng của tôi): "Chào chị Hương, mình xin phép nghỉ chiều thứ Sáu này vì phải đưa con đi khám. Việc của mình đã bàn giao cho Lan rồi ạ. Cảm ơn chị!"
Email mẫu 2 (giọng của tôi): "Chào anh Tùng, mình báo là file báo cáo quý sẽ gửi trễ qua thứ Hai vì số liệu bên kế toán chưa chốt kịp. Mình sẽ cố gắng xong sớm nhất. Cảm ơn anh thông cảm!"
Nội dung thô cần viết thành email mới (gửi chị Hương): xin nghỉ nguyên ngày thứ Ba tuần sau vì nhà có việc gấp, công việc đã nhờ Minh trông giúp.
GIỮ: 10
ĐỌC: Làm đúng 1 lần: dán vài email cũ của mình kèm câu lệnh này vào Gemini, nó tự học cách mình hay viết.

## dung-lai
CHỮ:
Lần sau chỉ gõ @ tên kỹ năng
+ dán nội dung thô
HÌNH: 🔁 📩
ĐỌC: Những lần sau, mở cuộc trò chuyện mới, gõ @ rồi tên kỹ năng, dán nội dung thô vào — khỏi cần gõ lại giọng văn nữa.

## ket-qua
HỎI: Nội dung thô → email đúng giọng mình
ĐÁP: @thu 6
ĐỌC: AI viết lại đúng giọng văn đã học, giữ đúng lý do và người được nhờ như mình đưa, không thêm chi tiết lạ.

## ket
CHỮ:
Mẹo 101/30 · mẹo tiếp theo mai
! Email bạn hay ngại viết nhất là email gì?
ĐỌC: Lưu lại để dạy Gemini đúng giọng văn của mình. Email bạn hay ngại viết nhất là loại nào — xin nghỉ, từ chối việc, hay báo tin trễ?
