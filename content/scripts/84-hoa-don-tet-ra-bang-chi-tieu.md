---
title: Chụp hoá đơn Tết, AI ra bảng chi tiêu ngay
description: Gõ lại các khoản trên hoá đơn chợ/siêu thị Tết, dán vào ChatGPT/Gemini/Claude kèm câu lệnh dưới đây → bảng chi tiêu theo khoản, so luôn với ngân sách đã đặt.
Câu lệnh: Đây là các khoản mình vừa mua sắm Tết (danh sách kèm số tiền). Gộp thành bảng theo từng nhóm (ăn uống, bánh mứt, hoa quả, trang trí…), ghi tổng từng nhóm và tổng cộng. Ngân sách của mình là 3 triệu, so tổng cộng với ngân sách và nói còn dư hay đã vượt.
tags: #Shorts #MeoAI #Tet
tool: Câu lệnh dùng được trên mọi AI chat (ChatGPT, Gemini, Claude…)
theme: neon
style: anim
tested: Qwen3 8B chạy trên máy (tools/try_prompt.py), 25/12/2026 — câu trả lời thật ở content/tested/84-hoa-don-tet-ra-bang-chi-tieu.md
---

## hook
CHỮ:
> Tốn bao nhiêu? Biết ngay
HÌNH: 🧾 → 📊
ĐỌC: Mua sắm Tết tốn bao nhiêu rồi, gõ 1 câu là biết ngay.

## van-de
HÌNH: 🛍️ 😵
ĐỌC: Hoá đơn chợ, siêu thị, tiệm bánh mứt cứ chất chồng, không biết đã tiêu bao nhiêu so với dự tính.

## lenh
LỆNH: Đây là các khoản mình vừa mua sắm Tết (danh sách kèm số tiền). Gộp thành bảng theo từng nhóm (ăn uống, bánh mứt, hoa quả, trang trí…), ghi tổng từng nhóm và tổng cộng. Ngân sách của mình là 3 triệu, so tổng cộng với ngân sách và nói còn dư hay đã vượt.
MẪU:
Giò chả 250k, bánh chưng 180k, mứt Tết 150k, bia nước ngọt 320k, dưa hấu 2 trái 160k, dây đèn trang trí 90k.
ĐỌC: Liệt kê từng khoản đã mua kèm số tiền, dán vào ChatGPT hay Gemini cùng câu lệnh này, đổi ngân sách theo nhà bạn.
GIỮ: 8

## ket-qua
HỎI: (dán danh sách hoá đơn Tết)
ĐÁP: @thu 7
ĐỌC: Thử với đoạn mẫu, AI gộp đúng từng nhóm, cộng đúng tổng và so ngay với ngân sách 3 triệu mình đặt ra.

## ket
CHỮ:
! Tết này tốn hơn hay ít hơn năm ngoái?
ĐỌC: Tết này nhà bạn tiêu nhiều hơn hay ít hơn năm ngoái? Bình luận con số, lưu lại để dùng lúc đi chợ Tết. Mai có mẹo nữa.
