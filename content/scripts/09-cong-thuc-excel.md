---
title: Không nhớ hàm Excel? Nói tiếng Việt là đủ — Gemini free
description: Mô tả việc tính toán bằng tiếng Việt, AI viết đúng công thức Excel — dán vào ô là chạy ngay. Dùng cho ChatGPT, Gemini, Claude bản miễn phí.
tags: #Shorts #MeoAI #Excel
tool: Gemini (bản miễn phí) — dùng được cả ChatGPT, Claude
tested: Gemini free, 09/12/2026 (trò chuyện tạm thời) — mô tả bảng có cột "Chi nhánh" (Hà Nội, Đà Nẵng, TP HCM) và cột "Doanh thu", xin công thức tính tổng doanh thu riêng chi nhánh Hà Nội; Gemini trả đúng =SUMIF($A$2:$A$6,"Ha Noi",$B$2:$B$6) — dán vào Google Sheets thật (đổi khớp chữ có dấu) ra đúng kết quả 24, khớp số tính tay (10+8+6).
quay: Mô tả bảng dữ liệu bằng tiếng Việt trong Gemini → nhận công thức SUMIF → dán vào ô Google Sheets/Excel, ô tính ra đúng số ngay.
---

## hook
CHỮ:
! Không nhớ hàm Excel?
Nói tiếng Việt là đủ
CLIP: 09-ket-qua-sheets.png
ĐỌC: Không nhớ tên hàm Excel? Không sao — chỉ cần nói tiếng Việt, AI viết công thức giúp bạn.

## van-de
CHỮ:
> VẤN ĐỀ
Nhớ sai tên hàm, sai dấu phẩy
Excel báo lỗi công thức liên tục
ĐỌC: Excel có hàng trăm hàm, nhớ sai tên hay sai dấu phẩy là công thức báo lỗi ngay. Không phải ai cũng nhớ hết.

## cach
CHỮ:
> CÁCH LÀM
Mô tả bảng của bạn bằng tiếng Việt
AI tự chọn đúng hàm, viết đúng công thức
ĐỌC: Thay vì tự nhớ hàm, cứ mô tả bảng của bạn bằng tiếng Việt: cột nào là gì, muốn tính cái gì. AI tự chọn đúng hàm.

## lenh
LỆNH: Tôi có bảng Excel: cột A là "[tên cột 1]" (gồm [vài giá trị mẫu]), cột B là "[tên cột 2]" (số), dữ liệu từ dòng 2 đến dòng [số dòng cuối]. Viết giúp mình 1 công thức Excel để tính [việc cụ thể, ví dụ: tổng/đếm theo điều kiện]. Chỉ cần đưa công thức, đừng giải thích dài dòng.
CLIP: 09-lenh-gemini.png
ĐỌC: Dán câu này vào Gemini, đổi tên cột và việc cần tính theo bảng của bạn. Chụp lại nguyên văn nhé.
GIỮ: 9

## dan
CHỮ:
> DÁN VÀO Ô
Copy công thức → dán vào ô
Excel/Sheets tính ra ngay
CLIP: 09-ket-qua-sheets.png
ĐỌC: Copy công thức AI đưa, dán thẳng vào ô — Excel hay Google Sheets đều tính ra kết quả ngay, không cần sửa gì thêm.

## ket
CHỮ:
! Lưu lại để dùng
Công thức Excel nào bạn hay quên nhất?
ĐỌC: Lưu lại để dùng lần sau. Công thức Excel nào bạn hay quên nhất?
