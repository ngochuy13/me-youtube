---
title: Nhóm bạn bàn hoài không chốt lịch Tết? Gemini tổng hợp 1 phương án
description: Dán đoạn hội thoại nhóm (ai rảnh ngày nào, muốn đi đâu) vào Gemini kèm câu lệnh dưới đây → ra ngay 1 phương án chung, kèm người nào chưa xác nhận.
Câu lệnh: Đây là đoạn chat nhóm bạn đang bàn kế hoạch đi chơi Tết. Tổng hợp giúp 1 phương án chung hợp với số đông nhất (ngày, chỗ đi), và ghi rõ ai còn chưa xác nhận.
tags: #Shorts #MeoAI #Tet
tool: Gemini (dán đoạn chat nhóm, tổng hợp thành 1 phương án) — câu lệnh cũng dùng được trên ChatGPT, Claude
theme: neon
style: anim
tested: Qwen3 8B chạy trên máy (tools/try_prompt.py), 25/12/2026 — câu trả lời thật ở content/tested/76-chot-lich-tet-nhom-ban.md
---

## hook
CHỮ:
> Bàn hoài, AI chốt giúp
HÌNH: 💬💬💬 → 📅
ĐỌC: Nhóm bàn cả tuần không chốt, AI tổng hợp 1 phương án.

## van-de
HÌNH: 😩💬📱
ĐỌC: Nhóm bạn nhắn qua lại cả tuần bàn lịch đi chơi Tết, người rảnh ngày này, người muốn chỗ khác, cuối cùng không ai chốt được.

## lenh
HÌNH: 💬📝
LỆNH: Đây là đoạn chat nhóm bạn đang bàn kế hoạch đi chơi Tết. Tổng hợp giúp 1 phương án chung hợp với số đông nhất (ngày, chỗ đi), và ghi rõ ai còn chưa xác nhận.
MẪU:
Minh: tao rảnh mùng 3, mùng 4 thôi.
Lan: mùng 3 được, muốn đi Đà Lạt.
Huy: mùng 4 tao bận rồi, mùng 3 ok, đi đâu cũng được.
An: chưa biết lịch, để tao xem lại.
ĐỌC: Dán nguyên đoạn chat nhóm vào Gemini kèm câu lệnh này, đổi lại tên và ngày cho đúng nhóm bạn.
GIỮ: 7

## ket-qua
HỎI: (đoạn chat nhóm ở trên)
ĐÁP: @thu 5
ĐỌC: AI chọn đúng mùng 3 vì 3 trên 4 người rảnh, gợi ý đi Đà Lạt theo Lan, và nhắc rõ An vẫn chưa xác nhận lịch.

## ket
CHỮ:
Mẹo 76 · mai có mẹo mới
! Nhóm bạn bạn hay đi đâu dịp Tết?
ĐỌC: Lưu lại dùng cho nhóm chat đang bàn dở. Nhóm bạn bạn hay chọn đi đâu dịp Tết — bình luận kể mình nghe.
