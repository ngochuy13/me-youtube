---
title: Trước khi trình sếp, để Gemini phản biện cách giải quyết trước
description: Mô tả vấn đề + cách giải quyết định trình bày vào Gemini kèm câu lệnh dưới đây → AI đóng vai phản biện, chỉ ra lỗ hổng trước khi trình bày thật.
Câu lệnh: Đây là vấn đề và cách giải quyết mình định trình bày với sếp. Đóng vai người phản biện khó tính, chỉ ra 2-3 lỗ hổng hoặc câu hỏi sếp có thể hỏi ngược lại.
tags: #Shorts #MeoAI #CongViec
tool: Gemini (đóng vai phản biện trước khi trình bày) — câu lệnh cũng dùng được trên ChatGPT, Claude
theme: neon
style: anim
tested: Qwen3 8B chạy trên máy (tools/try_prompt.py), 25/12/2026 — câu trả lời thật ở content/tested/83-gemini-phan-bien-truoc-khi-trinh-sep.md
---

## hook
CHỮ:
> Trình sếp, AI phản biện trước
HÌNH: 🗣️ → 🤔
ĐỌC: AI phản biện trước, đỡ bị sếp hỏi vặn.

## van-de
HÌNH: 😬🗣️
ĐỌC: Chuẩn bị trình bày cách giải quyết với sếp mà không chắc còn lỗ hổng nào, tới lúc trình bày mới bị hỏi vặn thì đứng hình.

## lenh
HÌNH: 📝🤔
LỆNH: Đây là vấn đề và cách giải quyết mình định trình bày với sếp. Đóng vai người phản biện khó tính, chỉ ra 2-3 lỗ hổng hoặc câu hỏi sếp có thể hỏi ngược lại.
MẪU:
Vấn đề: khách hàng phàn nàn giao hàng chậm. Cách giải quyết: thuê thêm 2 nhân viên giao hàng vào giờ cao điểm.
ĐỌC: Dán vấn đề và cách giải quyết của bạn vào Gemini, ChatGPT hay Claude kèm câu lệnh này.
GIỮ: 7

## ket-qua
HỎI: (vấn đề + cách giải quyết ở trên)
ĐÁP: @thu 2
ĐỌC: AI hỏi vặn đúng chỗ còn hở: sao không tối ưu quy trình giao hàng trước khi thêm người, và liệu thêm người có đủ nếu đơn hàng tăng tiếp về sau.

## ket
CHỮ:
Mẹo 83 · mai có mẹo mới
! Bạn sắp trình sếp việc gì?
ĐỌC: Lưu lại dùng trước buổi trình bày sắp tới. Bạn sắp trình sếp việc gì — bình luận kể mình nghe.
