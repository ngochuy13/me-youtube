---
title: Chuyển trí nhớ ChatGPT sang Gemini trong 1 phút — miễn phí
description: Đổi qua Gemini mà không mất ngữ cảnh cũ với ChatGPT. Vào gemini.google.com/import, bấm Sao chép lấy câu lệnh Gemini tự soạn sẵn, dán vào ChatGPT, rồi dán câu trả lời ngược lại và bấm "Thêm dữ liệu bộ nhớ" — xong, không cần app riêng, không đăng nhập tài khoản mới.
Câu lệnh (Gemini tự đưa ra, chỉ cần bấm Sao chép): Bạn đang giúp tôi nhập thông tin ngữ cảnh từ một trợ lý AI sang một trợ lý AI khác. Nhiệm vụ của bạn là xem lại các cuộc trò chuyện trước đây của chúng ta và tóm tắt những gì bạn biết về tôi. Trong kết quả đầu ra, tránh dùng đại từ "tôi/bạn", gọi là "người dùng". Giữ nguyên văn câu từ của người dùng nếu có thể. Gồm: thông tin nhân khẩu học, mối quan tâm lâu dài, mối quan hệ, sự kiện/dự án có ngày tháng, và các hướng dẫn đã dặn từ trước. Cuối câu trả lời ghi "Được nhập từ: ChatGPT".
tags: #Shorts #MeoAI #Gemini
tool: Gemini (gemini.google.com/import, free) — nguồn: ChatGPT (hay bất kỳ AI chat nào có lịch sử cũ)
theme: sang
style: anim
tested: Qwen3 8B chạy trên máy (tools/try_prompt.py), 24/12/2026 — câu trả lời thật ở content/tested/54-chuyen-tri-nho-sang-gemini.md
---

## hook
CHỮ:
> 1 phút, nhớ lại hết
HÌNH: 💬 → 🧠
ĐỌC: Đổi qua Gemini, một phút là nhớ lại hết chuyện cũ với ChatGPT.

## van-de
HÌNH: 😩 🔄
ĐỌC: Đổi sang AI khác là nó quên sạch, phải kể lại từ đầu mình là ai, thích gì, đã dặn gì.

## lenh
HÌNH: 📋 → 💬
LỆNH: Bạn đang giúp tôi nhập thông tin ngữ cảnh từ một trợ lý AI sang một trợ lý AI khác. Nhiệm vụ của bạn là xem lại các cuộc trò chuyện trước đây của chúng ta và tóm tắt những gì bạn biết về tôi. Trong kết quả đầu ra, tránh dùng đại từ "tôi/bạn", gọi là "người dùng". Giữ nguyên văn câu từ của người dùng nếu có thể. Gồm: thông tin nhân khẩu học, mối quan tâm lâu dài, mối quan hệ, sự kiện/dự án có ngày tháng, và các hướng dẫn đã dặn từ trước. Cuối câu trả lời ghi "Được nhập từ: ChatGPT".
MẪU:
Đoạn hội thoại cũ với ChatGPT (giả lập để thử): Tôi tên Minh, làm kế toán ở Đà Nẵng. Tôi thích chạy bộ buổi sáng và đang học tiếng Nhật N3. Tôi có một con mèo tên Mít. Tuần trước tôi báo sẽ đổi lịch họp nhóm sang thứ Ba. Từ nay hãy luôn trả lời ngắn gọn, không dùng emoji.
ĐỌC: Vào gemini.google.com/import, Gemini tự soạn sẵn câu lệnh này. Không cần gõ, chỉ bấm Sao chép rồi dán vào ChatGPT.
GIỮ: 10

## ket-qua
HỎI: (dán câu lệnh Gemini vừa đưa vào ChatGPT)
ĐÁP: @thu 3
ĐỌC: Mình thử với đoạn chat mẫu, AI tóm tắt ra thế này. Copy câu trả lời, dán ngược lại ô "Dán câu trả lời vào đây" trên Gemini, bấm Thêm dữ liệu bộ nhớ là xong.

## ket
CHỮ:
! Đổi từ AI nào?
Bình luận tên AI, nhận thêm cách
ĐỌC: Lưu video lại để làm theo. Bạn hay đổi từ AI nào qua AI nào? Bình luận tên AI đó, mình gửi thêm cách làm.
GỬI: Bộ 2 cách thêm — (1) ĐỔI TỪ COPILOT HAY CLAUDE: chỉ cần thay chữ "ChatGPT" trong câu lệnh bằng tên AI cũ đang dùng, các bước còn lại y hệt; (2) KHÔNG COPY-PASTE TAY: vào trang xuất dữ liệu của ChatGPT/Claude, xuất file hội thoại (.zip hoặc .json, tối đa 5GB), rồi tải thẳng file đó lên khung "Nhập cuộc trò chuyện" ở gemini.google.com/import. Ai bình luận tên 1 AI (ChatGPT/Claude/Copilot) thì gửi đủ 2 cách.
