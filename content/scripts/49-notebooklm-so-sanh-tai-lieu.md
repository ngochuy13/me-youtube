---
title: So sánh 3 tài liệu ra bảng — NotebookLM miễn phí
description: Không cần mở từng tài liệu dò từng dòng — tải lên NotebookLM (nay là Gemini Notebook), gõ đúng 1 câu, công cụ tự so sánh và trả về 1 bảng đầy đủ, tự in đậm giá trị nổi bật nhất.
Câu lệnh: So sánh 3 [laptop/hợp đồng/báo giá] trong các tài liệu trên theo [giá, CPU, RAM, ổ cứng, pin, trọng lượng, bảo hành, đối tượng phù hợp]. Trả về dưới dạng bảng.
Xem tiếp: https://youtube.com/shorts/m2lbcc5Llf0 (NotebookLM hỏi đáp trên tài liệu — bài này là so sánh nhiều tài liệu)
tags: #Shorts #MeoAI #NotebookLM
tool: NotebookLM (nay là Gemini Notebook, miễn phí) — Data Tables, so sánh nhiều tài liệu thành 1 bảng ngay trong khung chat
theme: rung
CÔNG CỤ: NotebookLM / Gemini Notebook free (notebooklm.google.com — tải hoặc dán nhiều tài liệu làm nguồn, hỏi so sánh)
tested: NotebookLM/Gemini Notebook free, 21/12/2026 — tạo 1 sổ ghi chú mới, dán trực tiếp 3 đoạn văn bản mô tả 3 mẫu laptop khác nhau (giá, CPU, RAM, ổ cứng, pin, trọng lượng, bảo hành, đối tượng phù hợp) làm 3 nguồn riêng biệt (dữ liệu tự đặt ra để demo, không phải tài liệu cá nhân/nhạy cảm). Gõ đúng câu lệnh so sánh — công cụ tự hiện trạng thái "Comparing laptop specifications..." rồi "Reviewing Laptop Hardware Specs..." (đúng tính năng Data Tables), trả về 1 bảng 8 hàng tiêu chí x 3 cột laptop, tự in đậm giá trị nổi bật nhất mỗi hàng (RAM 16GB, pin 10 giờ, bảo hành 24 tháng) mà không cần yêu cầu thêm. Ảnh thật: content/clips/49-nguon-tai-lieu.png (3 nguồn trong sổ ghi chú), content/clips/49-cau-lenh.png (câu lệnh đã gửi), content/clips/49-bang-so-sanh.png (bảng kết quả đầy đủ).
quay: Khung Gemini Notebook: danh sách 3 nguồn tài liệu khác nhau bên trái → gõ câu lệnh so sánh → bảng so sánh hiện ngay trong khung chat, tự in đậm giá trị nổi bật nhất mỗi hàng.
---

## hook
CHỮ:
Mở từng tài liệu, tự so tay
Gõ 1 câu, ra bảng so sánh
CLIP: 49-bang-so-sanh.png
PHÓNG: 50,20,1.4
ĐỌC: Gõ 1 câu, NotebookLM tự so 3 tài liệu ra bảng này.

## tinh-huong
CHỮ:
Nhiều tài liệu cần so: hợp đồng, báo giá
Mở từng cái, ghi ra giấy, dễ sót
CLIP: 49-nguon-tai-lieu.png
PHÓNG: 50,55,1.3
ĐỌC: Mỗi lần cần so sánh nhiều tài liệu — hợp đồng, báo giá, hồ sơ ứng viên — lại phải mở từng cái, ghi ra giấy rồi tự so từng dòng, mất cả buổi mà vẫn dễ sót.

## lenh
LỆNH: So sánh 3 laptop trong các tài liệu trên theo giá, CPU, RAM, ổ cứng, pin, trọng lượng, bảo hành và đối tượng phù hợp. Trả về dưới dạng bảng.
CLIP: 49-cau-lenh.png
PHÓNG: 50,30,1.4
ĐỌC: Chỉ cần gõ đúng câu lệnh này, đổi lại tên tài liệu và tiêu chí cho đúng việc bạn đang so sánh.
GIỮ: 9

## ket-qua
CHỮ:
> Hiện ngay trong khung chat
Đủ 8 tiêu chí, 3 tài liệu cạnh nhau
CLIP: 49-bang-so-sanh.png
PHÓNG: 20,45,1.3; 70,45,1.3
ĐỌC: Bảng hiện ra ngay trong khung chat, đủ cả tám tiêu chí, xếp 3 tài liệu cạnh nhau để so trong một lần nhìn — khỏi mở lại từng file.

## chi-tiet
CHỮ:
Tự in đậm chỉ số nổi bật nhất
Pin lâu nhất, bảo hành dài nhất
CLIP: 49-bang-so-sanh.png
PHÓNG: 84,62,1.8
ĐỌC: Để ý NotebookLM còn tự in đậm giá trị nổi bật nhất ở mỗi hàng — pin lâu nhất, bảo hành dài nhất — khỏi phải dò lại bằng mắt.

## ket
CHỮ:
Mẹo 49/30 · mẹo tiếp theo mai
! Lưu lại để dùng
Bạn hay so sánh tài liệu gì: hợp đồng, báo giá hay hồ sơ ứng viên?
ĐỌC: Lưu lại để dùng khi cần. Bạn hay phải so sánh tài liệu gì — hợp đồng, báo giá hay hồ sơ ứng viên?
