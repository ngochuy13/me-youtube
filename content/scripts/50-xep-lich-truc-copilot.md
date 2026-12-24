---
title: Xếp lịch trực cả tuần bằng 1 câu lệnh — Copilot miễn phí
description: Ai bận hôm nào, ai phải trực sau ai, cứ ghi hết vào 1 câu lệnh. Copilot xếp lịch rồi tự dò lại từng điều kiện. Vẫn nên liếc lại một lượt trước khi gửi cho cả nhóm.
Câu lệnh: Xếp lịch trực cho 5 người: An, Bình, Chi, Dũng, Hà, mỗi người đúng 1 ngày từ thứ 2 đến thứ 6. An không trực được thứ 2 và thứ 6. Bình chỉ trực được thứ 3 hoặc thứ 5. Chi phải trực ngay hôm sau Bình. Dũng phải trực trước An. Hà chỉ trực được thứ 5 hoặc thứ 6. Cho mình lịch cuối cùng, rồi kiểm lại từng điều kiện.
tags: #Shorts #MeoAI #Copilot
tool: Microsoft Copilot (copilot.com, tài khoản miễn phí)
theme: sang
style: anim
tested: Microsoft Copilot tài khoản miễn phí, 24/12/2026, thử tay cùng 1 câu lệnh ở 2 chế độ. Quick Response ra lịch đúng ngay; Think Deeper đưa 1 bảng sai (Hà trực thứ 4), tự phát hiện khi kiểm lại rồi sửa thành cùng lịch đúng đó. Đã tự giải tay: chỉ có đúng 1 lịch thoả mọi điều kiện, là Dũng, Bình, Chi, An, Hà từ thứ 2 đến thứ 6. Tên người là giả lập.
---

## hook
CHỮ:
> Lịch trực, AI xếp hộ
HÌNH: 👥 → 📅
ĐỌC: Lịch trực cả tuần, AI xếp hộ.

## van-de
HÌNH: 🤯 📅
ĐỌC: Người bận thứ hai, người chỉ rảnh thứ năm, xếp tay kiểu gì cũng vướng một người.

## lenh
LỆNH: Xếp lịch trực cho 5 người: An, Bình, Chi, Dũng, Hà, mỗi người đúng 1 ngày từ thứ 2 đến thứ 6. An không trực được thứ 2 và thứ 6. Bình chỉ trực được thứ 3 hoặc thứ 5. Chi phải trực ngay hôm sau Bình. Dũng phải trực trước An. Hà chỉ trực được thứ 5 hoặc thứ 6. Cho mình lịch cuối cùng, rồi kiểm lại từng điều kiện.
ĐỌC: Dán câu lệnh này vào Copilot, đổi tên và ngày bận theo nhóm của bạn. Đừng bỏ câu cuối: kiểm lại từng điều kiện.
GIỮ: 10

## ket-qua
HỎI: (5 người, thứ 2 đến thứ 6)
ĐÁP:
Thứ 2: Dũng
Thứ 3: Bình
Thứ 4: Chi
Thứ 5: An
Thứ 6: Hà
ĐỌC: Lịch ra đây. Mình tự dò lại từng người, đúng hết mọi điều kiện.

## tu-sua
HÌNH: ❌ → ✅
ĐỌC: Mình thử thêm lần nữa thì nó xếp sai một người, nhưng nhờ câu kiểm lại nên tự thấy và tự sửa.

## ket
CHỮ:
! Nhóm bạn mấy người?
Bình luận con số
ĐỌC: Lưu lại cho lần xếp lịch tới. Nhóm bạn có mấy người phải chia ca? Bình luận con số, mai có mẹo nữa.
