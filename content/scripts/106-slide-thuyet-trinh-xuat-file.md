---
title: Thuyết trình gấp — AI soạn trọn bộ slide, xuất file thật
description: Gõ 1 câu mô tả đề tài + số trang vào Gemini Canvas (gemini.google.com) → AI soạn trọn bộ slide kèm tiêu đề, gạch đầu dòng, bấm Xuất chọn Trang trình bày → ra thẳng file Google Slides thật, mở là sửa tiếp được ngay. Khác bài 89 (chỉ ra dàn ý chữ để tự dán vào PowerPoint) — bài này Canvas tự dựng cả bộ slide có màu/bố cục và xuất file thật.
Câu lệnh: Soạn trọn bộ slide thuyết trình [số trang] chủ đề "[đề tài]" do [tên] trình bày: [liệt kê outline từng phần]. Mỗi slide có tiêu đề ngắn và gạch đầu dòng súc tích.
tags: #Shorts #GeminiCanvas #VanPhong
tool: Gemini Canvas (gemini.google.com), bản miễn phí mọi gói
theme: neon
style: anim
tested: Qwen3 8B chạy trên máy (tools/try_prompt.py), 01/01/2027 — câu trả lời thật ở content/tested/106-slide-thuyet-trinh-xuat-file.md
---

## hook
CHỮ:
> 1 câu → cả bộ slide
HÌNH: ⌨️ → 🖥️
ĐỌC: Gõ một câu, AI soạn nguyên bộ slide thuyết trình.

## van-de
HÌNH: 🕑 😵
ĐỌC: Sáng mai thuyết trình mà tối nay mới ngồi vào làm slide, không biết chia sao cho đủ ý mà không trễ giờ.

## lenh
LỆNH: Soạn trọn bộ slide thuyết trình 6 trang chủ đề "Dự án trồng rau sạch tại nhà cho người mới bắt đầu" do Minh trình bày: trang bìa, vấn đề, giải pháp, các bước thực hiện, chi phí ước tính, lời kêu gọi hành động. Mỗi slide có tiêu đề ngắn và gạch đầu dòng súc tích.
MẪU:
(không cần dán gì thêm — đổi tên đề tài, số trang và người trình bày theo bài của bạn)
ĐỌC: Mở Gemini, bấm dấu cộng, chọn Canvas, gõ câu lệnh này với đề tài và số trang của bạn.
GIỮ: 8

## ket-qua
HỎI: (đề tài trồng rau sạch tại nhà, 6 trang)
ĐÁP:
Đủ 6 slide: bìa, vấn đề, giải pháp, các bước, chi phí, kêu gọi
Chi phí ước tính: khoảng 100.000đ
ĐỌC: Đủ sáu trang, tới cả phần chi phí ước tính cũng ra số thật: khoảng một trăm nghìn đồng.

## xuat
HÌNH: 🖱️ → 📊
ĐỌC: Bấm Xuất, chọn Trang trình bày — chưa đầy hai phút đã có file Google Slides thật, mở ra sửa tiếp ngay, khỏi gõ lại từ đầu.

## ket
CHỮ:
! Đề tài nào bạn sắp thuyết trình?
Lưu lại, dùng lúc gấp
ĐỌC: Đề tài nào bạn sắp thuyết trình? Lưu lại dùng lúc gấp, mai có mẹo nữa.
