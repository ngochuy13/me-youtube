---
title: Ghi chú họp thô → đúng mẫu biên bản công ty — Gemini Skills free
description: Tạo 1 "Kỹ năng" trong Gemini đúng theo mẫu biên bản công ty bạn (tên mục, thứ tự có sẵn) — làm đúng 1 lần, lần sau chỉ gõ @tên-kỹ-năng rồi dán ghi chú họp thô vào là ra đúng mẫu đó, không cần gõ lại cấu trúc mỗi lần.
Câu lệnh tạo kỹ năng (làm 1 lần): Tạo một kỹ năng tên "Biên bản họp công ty tôi". Mỗi khi tôi dán ghi chú họp thô, kỹ năng này luôn xuất đúng 5 mục theo thứ tự: 1) Thời gian – Địa điểm; 2) Thành phần tham dự; 3) Nội dung chính (gạch đầu dòng theo từng chủ đề đã bàn); 4) Việc cần làm – Người phụ trách – Hạn chót (liệt kê từng dòng); 5) Kết luận cuộc họp. Giữ nguyên tên mục và đúng thứ tự này mọi lần. Chỗ ghi chú không nói rõ thì ghi "CHƯA RÕ", không tự bịa thêm.
Câu lệnh dùng lại (mọi lần sau): @bien-ban-hop-cong-ty-toi + dán ghi chú họp thô của bạn
Xem tiếp loạt Gemini Skills: https://youtube.com/shorts/QDcahhtymIg (chấm bài tiếng Anh tự động)
tags: #Shorts #MeoAI #Gemini
tool: Gemini (bản miễn phí, tính năng Kỹ năng/Skills) — tạo 1 lần, gọi lại bằng @tên-kỹ-năng
theme: neon
style: anim
tested: Qwen3 8B chạy trên máy (tools/try_prompt.py), 26/12/2026 — câu trả lời thật ở content/tested/100-mau-bien-ban-cong-ty.md
---

## hook
CHỮ:
> Biên bản: tạo 1 lần
HÌNH: 📝 → 📋
ĐỌC: Đúng mẫu biên bản công ty, dán ghi chú là xong.

## van-de
HÌNH: 🗒️ 😩
ĐỌC: Họp xong, gõ lại từ đầu đúng tên mục với đúng thứ tự của công ty mình lần nào cũng mất cả buổi.

## nap
CHỮ:
Gemini Skills · miễn phí
HÌNH: 💬 → ⚙️
ĐỌC: Gemini có tính năng Kỹ năng, lưu lại đúng mẫu biên bản để dùng mãi.

## lenh
HÌNH: ✍️ → 💾
LỆNH: Tạo một kỹ năng tên "Biên bản họp công ty tôi". Mỗi khi tôi dán ghi chú họp thô, kỹ năng này luôn xuất đúng 5 mục theo thứ tự: 1) Thời gian – Địa điểm; 2) Thành phần tham dự; 3) Nội dung chính (gạch đầu dòng theo từng chủ đề đã bàn); 4) Việc cần làm – Người phụ trách – Hạn chót (liệt kê từng dòng); 5) Kết luận cuộc họp. Giữ nguyên tên mục và đúng thứ tự này mọi lần. Chỗ ghi chú không nói rõ thì ghi "CHƯA RÕ", không tự bịa thêm.
MẪU:
Ghi chú họp phòng Kinh doanh, 9h sáng, phòng họp tầng 3: có Lan, Minh, chị Hương (trưởng phòng), anh Tùng vào trễ. Bàn doanh số tháng 12 giảm 8% do mùa thấp điểm. Lan nhận chạy thêm quảng cáo Facebook, xong trước thứ Sáu. Minh gọi lại 20 khách cũ, xong trước thứ Sáu. Việc làm lại bảng giá mới thì chưa ai nhận, chưa biết khi nào xong. Chị Hương chốt tháng sau phải tăng doanh số ít nhất 10%.
GIỮ: 10
ĐỌC: Làm đúng 1 lần: vào mục Kỹ năng trong Gemini, gõ câu lệnh này đúng tên mục biên bản của công ty mình, Gemini tự lưu thành 1 kỹ năng dùng lại mãi.

## dung-lai
CHỮ:
Lần sau chỉ gõ @ tên kỹ năng
+ dán ghi chú, không gõ lại mẫu
HÌNH: 🔁 📩
ĐỌC: Những lần họp sau, mở cuộc trò chuyện mới, gõ @ rồi tên kỹ năng, dán ghi chú họp thô vào — không cần gõ lại mẫu nữa.

## ket-qua
HỎI: Ghi chú họp thô → biên bản đúng 5 mục
ĐÁP: @thu 6
ĐỌC: AI xếp đúng 5 mục theo thứ tự công ty mình, giữ nguyên tên người và việc như ghi chú, không bịa thêm chi tiết nào khác.

## ket
CHỮ:
Mẹo 100/30 · mẹo tiếp theo mai
! Mẫu biên bản công ty bạn có mấy mục?
ĐỌC: Lưu lại để tạo kỹ năng này dùng cho công ty mình. Mẫu biên bản chỗ bạn đang dùng có mấy mục, tên gì?
