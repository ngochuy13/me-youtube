---
title: Dọn nhà đón Tết theo phòng — AI chia lịch theo số ngày còn lại
description: Một câu lệnh cho ChatGPT/Gemini/Claude → lịch dọn nhà chia theo từng ngày và từng phòng, đúng số ngày bạn còn tới 29 Tết. Lần thử AI chia đủ số ngày nhưng vài ngày giữa chỉ lặp "dọn thêm" — gộp bớt nếu muốn. Đổi số ngày và danh sách phòng theo nhà bạn.
Câu lệnh: Còn 7 ngày nữa tới 29 Tết, mình cần dọn dẹp nhà có 4 phòng: phòng khách, phòng bếp, phòng ngủ, ban công. Chia lịch dọn theo từng ngày, mỗi ngày 1-2 phòng, ghi rõ việc cần làm ở mỗi phòng.
tags: #Shorts #MeoAI #DonTet
tool: Câu lệnh dùng được trên mọi AI chat (ChatGPT, Gemini, Claude…)
theme: neon
style: anim
tested: Qwen3 8B chạy trên máy (tools/try_prompt.py), 25/12/2026 — câu trả lời thật ở content/tested/64-don-nha-tet-theo-phong.md
---

## hook
CHỮ:
> Nhà bừa, gọn theo phòng
HÌNH: 🏠😵 → 🧹✅
ĐỌC: Chia lịch dọn gọn theo từng phòng.

## van-de
HÌNH: 📦🧺 😩
ĐỌC: Tết sắp tới mà nhà còn bề bộn, không biết dọn phòng nào trước.

## lenh
LỆNH: Còn 7 ngày nữa tới 29 Tết, mình cần dọn dẹp nhà có 4 phòng: phòng khách, phòng bếp, phòng ngủ, ban công. Chia lịch dọn theo từng ngày, mỗi ngày 1-2 phòng, ghi rõ việc cần làm ở mỗi phòng.
MẪU:
Nhà có 2 người lớn, cuối tuần rảnh nhiều hơn ngày thường.
ĐỌC: Dán câu lệnh này vào ChatGPT, Gemini hay Claude, đổi số ngày và tên phòng theo nhà bạn.
GIỮ: 7

## ket-qua
HỎI: 7 ngày, 4 phòng
ĐÁP: @thu 2
ĐỌC: Thử với đoạn mẫu, AI chia đủ bảy ngày, ngày nào làm phòng nào rõ ràng — vài ngày giữa chỉ lặp dọn thêm, bạn gộp bớt cũng được.

## ket
CHỮ:
Mẹo 64 · mai có mẹo mới
! Nhà bạn còn mấy ngày?
ĐỌC: Lưu lại để dùng. Nhà bạn còn mấy ngày nữa là dọn xong — bình luận số ngày cho mình biết.
