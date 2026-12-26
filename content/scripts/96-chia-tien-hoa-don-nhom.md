---
title: Ảnh hoá đơn ăn nhóm → AI chia đúng tiền từng người free
description: Chụp ảnh hoá đơn ăn uống của nhóm bạn, dán vào ChatGPT hoặc Gemini kèm câu lệnh dưới đây → AI cộng đúng phần món từng người gọi riêng, chia đều phần món ăn chung, ra số tiền chính xác mỗi người phải trả.
Câu lệnh: Đây là chi tiết hoá đơn ăn uống của nhóm. Với mỗi người, hãy cộng phần món họ gọi riêng với phần chia đều của món ăn chung, rồi in ra đúng 1 số tiền tổng duy nhất cho mỗi người theo dạng "Tên: số tiền"; cộng lại các số đó phải đúng bằng tổng hoá đơn.
Xem tiếp loạt ảnh hoá đơn → bảng: https://youtube.com/shorts/hERisu10mOQ (bài gốc: hoá đơn quán ăn → bảng chi tiêu Excel)
tags: #Shorts #MeoAI #ChiaTien
tool: ChatGPT hoặc Gemini (bản miễn phí, đọc ảnh) — dán ảnh hoá đơn + 1 câu lệnh
theme: sang
style: anim
tested: Qwen3 8B chạy trên máy (tools/try_prompt.py), 26/12/2026 — câu trả lời thật ở content/tested/96-chia-tien-hoa-don-nhom.md (đã kiểm tổng 2 người cộng lại đúng bằng tổng hoá đơn mẫu 180.000đ)
---

## hook
CHỮ:
> Ăn chung, AI chia đúng
HÌNH: 🧾 → 💰
ĐỌC: Ăn chung cả nhóm, AI chia đúng từng người phải trả bao nhiêu.

## van-de
HÌNH: 🍲 🤔
ĐỌC: Ăn nhóm xong, tính ai nợ ai bao nhiêu toàn phải ngồi nhẩm tay, dễ sai mà mất công.

## nap
CHỮ:
ChatGPT hoặc Gemini · miễn phí
HÌNH: 📸 → 🤖
ĐỌC: Chụp ảnh hoá đơn của nhóm, dán vào ChatGPT hoặc Gemini kèm câu lệnh này.

## lenh
LỆNH: Đây là chi tiết hoá đơn ăn uống của nhóm. Với mỗi người, hãy cộng phần món họ gọi riêng với phần chia đều của món ăn chung, rồi in ra đúng 1 số tiền tổng duy nhất cho mỗi người theo dạng "Tên: số tiền"; cộng lại các số đó phải đúng bằng tổng hoá đơn.
MẪU:
Hoá đơn quán ăn của nhóm 2 người (Lan, Minh):
- Lan gọi riêng: Phở bò 50.000đ
- Minh gọi riêng: Cơm gà 70.000đ
- Cả 2 người cùng ăn chung: Nem rán 60.000đ (chia đều cho 2 người)
Tổng cộng hoá đơn: 180.000đ
ĐỌC: Dán đúng câu lệnh này cùng ảnh hoá đơn, ghi rõ ai gọi món nào nếu có. Chụp lại nhé.
GIỮ: 8

## ket-qua
HỎI: (dán ảnh hoá đơn + ai gọi món gì)
ĐÁP: @thu 2
ĐỌC: AI tính đúng phần ai gọi riêng, cộng thêm phần chia đều của món ăn chung, cộng lại khớp đúng tổng hoá đơn.

## ket
CHỮ:
Mẹo 96/30
! Nhóm bạn hay chia tiền kiểu gì?
ĐỌC: Nhóm bạn hay chia tiền ăn chung theo kiểu nào — chia đều hay ai gọi gì trả đó? Lưu lại bài này để dùng lần ăn chung tới. Mẹo tiếp theo mai.
