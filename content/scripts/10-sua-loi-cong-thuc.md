---
title: Hết lỗi #VALUE! trong Excel 10 giây — Gemini miễn phí
description: Dán đủ 3 thứ — công thức lỗi, nguyên văn thông báo lỗi, vài dòng dữ liệu mẫu — AI tìm đúng chỗ sai và sửa trong 1 lần. Dùng cho ChatGPT, Gemini, Claude bản miễn phí.
tags: #Shorts #MeoAI #Excel
tool: Gemini (bản miễn phí) — dùng được cả ChatGPT, Claude
tested: Gemini free, 10/12/2026 (trò chuyện tạm thời) — dựng lỗi thật trong Google Sheets (locale tiếng Việt): công thức =A2+B2 với A2=5000000 (số), B2="chưa có" (chữ) báo lỗi thật "Tham số 2 của hàm ADD yêu cầu giá trị số. Nhưng 'chưa có' là văn bản và không thể ép gán thành số." Dán công thức + nguyên văn lỗi + dữ liệu mẫu vào Gemini, Gemini trả =SUM(A2,B2) (hoặc =N(A2)+N(B2)). Dán vào Sheets: máy tiếng Việt cần đổi dấu phẩy giữa các ô thành dấu chấm phẩy (=SUM(A2;B2)) mới hết lỗi, ra đúng 5000000 — khớp tính tay.
quay: Ô Excel/Sheets báo đỏ lỗi #VALUE/#ERROR thật → dán công thức + lỗi + dữ liệu mẫu vào Gemini → copy công thức mới dán đè vào ô → hết đỏ, ra đúng số ngay.
---

## hook
CHỮ:
! Hết lỗi #VALUE!
→ chỉ trong 10 giây
CLIP: 10-sau-dung.png
ĐỌC: Hết lỗi Excel đỏ lòm, chỉ mất 10 giây thôi.

## van-de
CHỮ:
> VẤN ĐỀ
Dán công thức, Excel báo lỗi đỏ
Nhìn vào chẳng biết sai chỗ nào
CLIP: 10-truoc-loi.png
ĐỌC: Công thức báo lỗi đỏ, nhìn vào chữ #VALUE! chẳng biết sai ở đâu mà sửa. Dò tay rất mất thời gian.

## cach
CHỮ:
> CÁCH LÀM
Gửi AI đủ 3 thứ: công thức, lỗi, dữ liệu mẫu
AI tìm đúng chỗ sai, sửa trong 1 lần
ĐỌC: Đừng chỉ gửi mỗi công thức. Gửi AI đủ 3 thứ: công thức đang lỗi, nguyên văn thông báo lỗi, và vài dòng dữ liệu mẫu. AI sẽ tìm đúng chỗ sai.

## lenh
LỆNH: Công thức Excel của tôi là [dán công thức], đang báo lỗi: "[dán nguyên văn thông báo lỗi]". Dữ liệu mẫu: cột A là "[tên cột]", A2 = [giá trị]. Cột B là "[tên cột]", B2 = [giá trị gây lỗi]. Sửa giúp tôi công thức để không bị lỗi nữa. Chỉ đưa công thức, đừng giải thích dài dòng.
CLIP: 10-lenh-gemini.png
ĐỌC: Dán đúng 3 thứ này: công thức, nguyên văn lỗi, và dữ liệu mẫu. Chụp lại nguyên văn nhé.
GIỮ: 3

## sua
CHỮ:
> DÁN ĐÈ VÀO Ô
Copy công thức mới → dán đè vào ô cũ
Hết đỏ, ra đúng số ngay
CLIP: 10-sau-dung.png
ĐỌC: Copy công thức AI vừa đưa, dán đè vào ô cũ. Máy tiếng Việt nhớ đổi dấu phẩy giữa các ô thành dấu chấm phẩy. Hết báo đỏ, ra đúng số ngay.

## ket
CHỮ:
Mẹo 10/30 · mai có mẹo tiếp
! Lưu lại để dùng
Công thức Excel nào hay báo lỗi với bạn nhất?
ĐỌC: Lưu lại để dùng lần sau. Công thức Excel nào hay báo lỗi với bạn nhất?
