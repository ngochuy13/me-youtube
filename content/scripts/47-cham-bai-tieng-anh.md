---
title: Chấm bài tiếng Anh tự động — Gemini Skills miễn phí
description: Tạo 1 "Kỹ năng" chấm bài tiếng Anh trong Gemini — làm đúng 1 lần, những lần sau chỉ cần gõ @tên-kỹ-năng rồi dán bài vào là có điểm, lỗi sửa đúng và điểm mạnh thật, không phải gõ lại luật chấm mỗi lần.
Câu lệnh tạo kỹ năng (làm 1 lần): Tạo 1 kỹ năng tên "Chấm bài viết tiếng Anh". Khi tôi dán 1 đoạn văn tiếng Anh tôi viết (email, đoạn luận, bài tập), kỹ năng này phải: 1) chấm điểm ngữ pháp trên thang 10; 2) liệt kê từng lỗi sai cụ thể kèm câu đã sửa đúng, không sửa chung chung; 3) chỉ ra 2-3 điểm viết tốt để khuyến khích; 4) không bịa thêm lỗi nếu câu đã đúng. Luôn trả lời bằng tiếng Việt phần nhận xét, giữ nguyên câu tiếng Anh khi trích dẫn.
Câu lệnh dùng lại (mọi lần sau): @cham-bai-viet-tieng-anh + dán đoạn văn tiếng Anh của bạn
Xem tiếp loạt HỌC TẬP: https://youtube.com/shorts/QDcahhtymIg (ảnh ghi chú lộn xộn → đề cương 1 trang)
tags: #Shorts #MeoAI #Gemini
tool: Gemini (bản miễn phí, tính năng Kỹ năng/Skills) — tạo 1 lần, gọi lại bằng @tên-kỹ-năng
theme: chanh
CÔNG CỤ: Gemini free (gemini.google.com/customize/skills — mục "Tuỳ chỉnh" → "Kỹ năng" → "Tạo" → "Tạo cùng Gemini")
tested: Gemini free, trò chuyện tạm thời, 20/12/2026 — tạo kỹ năng "cham-bai-viet-tieng-anh" qua "Tạo cùng Gemini" bằng đúng câu lệnh ở trên, Gemini tự đặt mô tả và lưu kỹ năng ngay (mục Kỹ năng hiện "Đã cài đặt (1)"). Mở cuộc trò chuyện MỚI, trò chuyện tạm thời, gõ "@cham-bai-viet-tieng-anh" + dán đoạn văn mẫu có lỗi thật ("Yesterday, I go to the market with my friend. We was buying some fruits and vegetable. After that, I am cooking dinner for my family, and everyone was very happy about it. I think cooking are a good way to relax after a long day at work."). Kết quả: chấm 5.5/10, liệt kê đúng 4 lỗi có thật (sai thì quá khứ "go"→"went", hoà hợp chủ-vị "We was"→"We were", số nhiều "vegetable"→"vegetables", thì "am cooking"→"cooked", hoà hợp danh động từ "cooking are"→"cooking is") kèm câu sửa đúng cho từng lỗi, không sửa chung chung, không bịa thêm lỗi ở câu "everyone was very happy about it" (vốn đã đúng — kỹ năng tự nhận xét câu này viết chuẩn). Mục "Điểm viết tốt" nêu đúng 3 điểm mạnh thật (mạch lạc trình tự thời gian, câu ghép đúng cấu trúc, cách kết bài có chiều sâu). Thử lại lần 2 với câu lỗi khác ("She don't like go to school yesterday because it rain too much.") để xác nhận gọi lại bằng @ vẫn hoạt động đúng không cần gõ lại luật chấm. Ảnh thật: content/clips/47-ky-nang-da-luu.jpg (kỹ năng đã lưu, đang hoạt động), content/clips/47-goi-ky-nang.jpg (gọi lại bằng @tên-kỹ-năng + dán bài ở cuộc trò chuyện mới), content/clips/47-ket-qua-diem.jpg (điểm 5.5/10 + lỗi sửa đúng), content/clips/47-diem-tot.jpg (điểm viết tốt, không bịa lỗi).
quay: Khung chat Gemini: tạo 1 kỹ năng chấm bài tiếng Anh qua "Tuỳ chỉnh → Kỹ năng" → lần sau chỉ gõ @tên-kỹ-năng + dán đoạn văn là có điểm, lỗi sửa đúng câu, và điểm mạnh thật, không bịa thêm.
---

## hook
CHỮ:
Dán bài tiếng Anh
→ có điểm, lỗi sửa ngay
CLIP: 47-ket-qua-diem.jpg
PHÓNG: 39,43,1.5
ĐỌC: Dán đoạn văn tiếng Anh vào, có ngay điểm số và từng lỗi được sửa đúng câu.

## tinh-huong
CHỮ:
Muốn AI chấm bài, lần nào cũng phải
gõ lại cả đống luật chấm dài dòng
CLIP: 47-goi-ky-nang.jpg
PHÓNG: 49,50,1.6
ĐỌC: Muốn nhờ AI chấm bài tiếng Anh cho kỹ, lần nào cũng phải gõ lại cả đống yêu cầu dài dòng — chấm thang mấy, liệt kê lỗi sao, đừng bịa thêm — mất công hơn cả tự chấm.

## thiet-lap
LỆNH: Tạo 1 kỹ năng tên "Chấm bài viết tiếng Anh". Khi tôi dán 1 đoạn văn tiếng Anh tôi viết (email, đoạn luận, bài tập), kỹ năng này phải: 1) chấm điểm ngữ pháp trên thang 10; 2) liệt kê từng lỗi sai cụ thể kèm câu đã sửa đúng, không sửa chung chung; 3) chỉ ra 2-3 điểm viết tốt để khuyến khích; 4) không bịa thêm lỗi nếu câu đã đúng. Luôn trả lời bằng tiếng Việt phần nhận xét, giữ nguyên câu tiếng Anh khi trích dẫn.
CLIP: 47-ky-nang-da-luu.jpg
PHÓNG: 41,34,1.7
ĐỌC: Làm đúng 1 lần: vào Gemini, mục Tuỳ chỉnh, chọn Kỹ năng, bấm Tạo cùng Gemini, gõ câu lệnh này. Gemini tự lưu thành 1 kỹ năng, dùng lại mãi mãi.
GIỮ: 9

## dung-lai
CHỮ:
Lần sau chỉ cần gõ @ tên kỹ năng
+ dán bài, không gõ lại luật chấm
CLIP: 47-goi-ky-nang.jpg
PHÓNG: 40,49,2.0
ĐỌC: Những lần sau, mở cuộc trò chuyện mới, gõ @ rồi tên kỹ năng, dán đoạn văn vào — không cần gõ lại luật chấm nữa.

## ket-qua
CHỮ:
> Lỗi nào cũng kèm câu sửa đúng
Câu đã đúng thì không bịa thêm lỗi
CLIP: 47-diem-tot.jpg
PHÓNG: 39,43,1.5; 51,67,1.3
ĐỌC: Lỗi thì sai thì, hoà hợp chủ-vị, số ít-số nhiều đều kèm câu sửa đúng hẳn hoi; câu nào gốc đã đúng thì kỹ năng không bịa thêm lỗi, còn chỉ ra 3 điểm viết tốt thật để khuyến khích.

## ket
CHỮ:
Mẹo 47/30 · mẹo tiếp theo mai
! Lưu lại để dùng
Bạn hay viết tiếng Anh cho việc gì: email, CV hay bài luận?
ĐỌC: Lưu lại để tạo kỹ năng này dùng dần. Bạn hay viết tiếng Anh cho việc gì — email công việc, CV hay bài luận?
