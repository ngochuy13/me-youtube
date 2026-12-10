---
title: Ghi chú họp lộn xộn thành bảng việc trong 5 giây — Gemini miễn phí
description: Dán nguyên ghi chú họp lộn xộn + 1 câu lệnh, AI trả về bảng Việc – Người phụ trách – Hạn chót, chỗ nào thiếu thì tự ghi "CHƯA RÕ" thay vì bịa. Dùng được cả ChatGPT, Claude bản miễn phí.
tags: #Shorts #MeoAI #HopNhom
tool: Gemini (bản miễn phí) — dùng được cả ChatGPT, Claude
tested: Gemini free, 10/12/2026 (trò chuyện tạm thời) — dán ghi chú họp thật (lộn xộn, nhiều người, có chỗ thiếu hạn/thiếu người phụ trách) kèm yêu cầu bảng 3 cột và quy tắc "không rõ thì ghi CHƯA RÕ". Gemini trả đúng bảng 7 dòng: 3 việc có đủ người + hạn (Lan/báo cáo, Minh/ngân sách, Hương/demo thứ Sáu, Tùng/kick-off 20/12), 3 việc đúng là ghi chú không nói rõ thì ghi "CHƯA RÕ" (không bịa người/ngày) — đúng yêu cầu, không bịa thêm thông tin ghi chú không có.
quay: Khung chat Gemini: dán ghi chú họp lộn xộn + lệnh → Gemini trả bảng 3 cột rõ ràng, dòng thiếu thông tin ghi "CHƯA RÕ".
---

## hook
CHỮ:
! Họp xong, ghi chú rối tung
→ gọn thành bảng việc trong 5 giây
CLIP: 11-bang-ket-qua.png
ĐỌC: Họp xong tay ghi rối tung, giờ gọn thành 1 bảng việc rõ ràng chỉ trong 5 giây.

## van-de
CHỮ:
> VẤN ĐỀ
Ghi chú họp lộn xộn, ai nói gì cũng có
Không biết việc nào của ai, hạn bao giờ
CLIP: 11-ghi-chu-lon-xon.png
ĐỌC: Họp xong tay ghi một mớ lộn xộn, ai nói gì cũng chép vào. Đọc lại chẳng biết việc nào của ai, hạn bao giờ.

## cach
CHỮ:
> CÁCH LÀM
Dán nguyên ghi chú, xin bảng 3 cột
Thiếu thông tin thì AI ghi CHƯA RÕ, không bịa
ĐỌC: Dán nguyên ghi chú rối đó cho AI, xin bảng 3 cột: việc, người phụ trách, hạn chót. Dặn thêm: chỗ nào ghi chú không nói rõ thì ghi CHƯA RÕ, đừng tự bịa người hay ngày.

## lenh
LỆNH: Đây là ghi chú họp của tôi, viết vội nên lộn xộn: [dán nguyên văn ghi chú]. Giúp tôi trích thành bảng 3 cột: Việc cần làm – Người phụ trách – Hạn chót. Chỗ nào ghi chú không nói rõ người hoặc hạn thì ghi "CHƯA RÕ", đừng tự đoán hay bịa thêm.
CLIP: 11-ghi-chu-lon-xon.png
ĐỌC: Dán nguyên ghi chú họp của bạn vào chỗ này, giữ câu dặn CHƯA RÕ để AI không bịa. Chụp lại nguyên văn nhé.
GIỮ: 3

## ket-qua
CHỮ:
> KẾT QUẢ
Bảng việc – người – hạn, rõ từng dòng
Chỗ nào thiếu thì thấy ngay CHƯA RÕ
CLIP: 11-bang-ket-qua.png
ĐỌC: Chỉ vài giây, ghi chú rối thành bảng rõ ràng: việc gì, ai làm, hạn bao giờ. Chỗ nào ghi chú thiếu thì thấy ngay chữ CHƯA RÕ để hỏi lại, không sợ bỏ sót việc.

## ket
CHỮ:
Mẹo 11/30 · mai có mẹo tiếp
! Lưu lại để dùng
Ghi chú họp của bạn đang rối ở chỗ nào nhất?
ĐỌC: Lưu lại để dùng sau mỗi cuộc họp. Ghi chú họp của bạn đang rối ở chỗ nào nhất?
