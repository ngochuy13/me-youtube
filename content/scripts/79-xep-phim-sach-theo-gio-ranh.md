---
title: Danh sách phim/sách dài cả cây số — AI xếp xem cái nào trước
description: Dán danh sách phim/sách đang muốn xem/đọc vào Gemini kèm câu lệnh dưới đây → phân loại theo thể loại và gợi ý nên bắt đầu từ cái nào theo thời gian rảnh hiện có.
Câu lệnh: Đây là danh sách phim/sách mình đang muốn xem/đọc, ghi lộn xộn. Phân loại giúp theo thể loại, và gợi ý nên bắt đầu từ cái nào nếu mình chỉ có khoảng 1 giờ rảnh mỗi tối.
tags: #Shorts #MeoAI #GiaiTri
tool: Gemini (phân loại danh sách + gợi ý thứ tự theo thời gian rảnh) — câu lệnh cũng dùng được trên ChatGPT, Claude
theme: giay
style: anim
tested: Qwen3 8B chạy trên máy (tools/try_prompt.py), 25/12/2026 — câu trả lời thật ở content/tested/79-xep-phim-sach-theo-gio-ranh.md
---

## hook
CHỮ:
> Danh sách dài, xếp gọn
HÌNH: 🎬📚🎬📚 → 📋
ĐỌC: AI xếp gọn danh sách phim sách dài cả cây số.

## van-de
HÌNH: 📝😵 🎬📚
ĐỌC: Ghi chú điện thoại chất đầy tên phim, tên sách muốn xem muốn đọc, lộn xộn tới mức mở lên là không biết bắt đầu từ đâu.

## lenh
HÌNH: 📋📝
LỆNH: Đây là danh sách phim/sách mình đang muốn xem/đọc, ghi lộn xộn. Phân loại giúp theo thể loại, và gợi ý nên bắt đầu từ cái nào nếu mình chỉ có khoảng 1 giờ rảnh mỗi tối. Trả lời ngắn gọn dạng gạch đầu dòng, không giải thích dài dòng.
MẪU:
Danh sách: phim "Hành Trình Rực Rỡ" (tâm lý, 2 tiếng), sách "Nhà Giả Kim" (tiểu thuyết, đọc ~5 tiếng), phim "Siêu Nhiên Báo Động" (hành động, 1 tiếng 40), sách "Tư Duy Nhanh Và Chậm" (kiến thức, đọc ~8 tiếng).
ĐỌC: Dán danh sách của bạn vào Gemini, ChatGPT hay Claude kèm câu lệnh này.
GIỮ: 7

## ket-qua
HỎI: (danh sách phim/sách ở trên)
ĐÁP: @thu 6
ĐỌC: AI chia đúng 4 mục theo thể loại, rồi gợi ý bắt đầu từ phim hành động 1 tiếng 40 vì ngắn và nhanh gọn nhất trong danh sách.

## ket
CHỮ:
Mẹo 79 · mai có mẹo mới
! Danh sách của bạn đang dài cỡ nào?
ĐỌC: Lưu lại dùng cho danh sách đang chất đống. Danh sách phim sách của bạn đang dài cỡ nào — bình luận kể mình nghe.
