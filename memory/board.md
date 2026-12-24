# Bảng việc của PM

Vòng 24/12 08:08 — content_make bài 54, XONG (đã kiểm calendar.md dòng 65 + progress.md 08:08-08:40,
khớp nhau). Giao Content làm bài 54 "Chuyển trí nhớ ChatGPT sang Gemini" (style anim, theme sang).
Kết quả thật: kịch bản content/scripts/54-chuyen-tri-nho-sang-gemini.md, câu lệnh đã tự thử (Qwen3 8B,
content/tested/). YouTube hẹn 25/12 07:00 https://youtube.com/shorts/0rX3EYmZJnU (bản nháp đầu
mklT3rRe8Lw bị lỗi lời đọc/chữ che — đã sửa, để riêng tư, KHÔNG xoá). FB Reel hẹn 25/12 07:00 (IG Off,
bug cũ khi Schedule). TikTok hẹn 28/12 12:00 (25-27/12 đã đủ nhịp 2 bài/ngày). Đã commit (89780e4,
e16c2eb) + push.

SỰ CỐ MỚI PHÁT HIỆN lượt này (ghi nhớ thêm vào feedback_agent_dispatch): Agent đầu tiên gọi với
run_in_background:false vẫn trả về báo cáo rỗng ("sẽ báo lại") sau ~64s/3 tool — nhưng KHÔNG dừng hẳn,
nó tự sinh 2 tiến trình nền (agentId a7ccc9661205eb105, a63acf19f8859a274) tiếp tục chạy mà PM không
biết. Việc thật cuối cùng do lần gọi Agent THỨ HAI (buộc "làm thật, không trả lời thì tương lai") thực
hiện (159 tool, ~29 phút, khớp log). Tiến trình nền a7ccc9661205eb105 sau đó tự báo "xong" bằng cách
đọc lại đúng kết quả của lần gọi thứ hai và nhận là của nó — không gây đăng trùng (đã kiểm calendar.md
chỉ có 1 bản ghi) nhưng là dấu hiệu cần theo dõi. Tiến trình a63acf19f8859a274 CHƯA có thông báo —
lượt sau nếu thấy thông báo của nó, kiểm lại calendar.md/progress.md trước khi tin, đề phòng nó cố
đăng trùng bài 54.

Việc dở — ƯU TIÊN lượt sau:
1. Bài 55 (25/12 12:00, "Nhập trí nhớ Claude sang Gemini") vẫn "ý tưởng", chưa làm — để lượt content_make
   sau (board cũ ghi giới hạn 2 bài/lần chạy).
2. Lịch vẫn có thể thiếu ý tưởng sau 54/55: 37/38/39 loạt khó nói tạm dừng, 40/50 chờ anh duyệt
   OAuth/đăng nhập, 34 chờ số liệu bài 33 — mkt_trend lượt sau cần tiếp tục bù nếu số dòng dùng được
   thật vẫn dưới ngưỡng ~12.
3. Khung 25/12 19:00 còn trống (bài 53 Short mồi đã chiếm 26/12 19:00).

--- lịch sử ---
Vòng 24/12 07:59 — mkt_trend: chọn "Nhập bộ nhớ vào Gemini", thêm bài 54+55 vào calendar.md.
Vòng 22/12 21:18 — content_make: bù TikTok bài 19/28, bài 24 (podcast, theme dem) hẹn YT+FB 23/12 19:00.
Vòng 22/12 17:16 — content_make: bù TikTok bài 22/23, khung 23/12 07:00 lấp bài 28 (Đà Lạt, theme giay).
Vòng 22/12 15:47 — content_make: khung 21:30 lấp bài 19 (Gemini, theme chanh), TikTok bài 16 xếp 25/12.
Việc đã xong từ các vòng cũ (không còn dở): bài 50/40 vẫn chờ anh duyệt OAuth/đăng nhập (không gấp);
TikTok bài 05 trùng chờ anh trả lời (hỏi 11/12); bài 07 + TikTok toàn kênh vẫn 0 view — đã báo nhiều lượt.
SỰ CỐ QUY TRÌNH (ghi nhớ): SendMessage resume agent cũ mặc định chạy NỀN — nếu PM kết thúc lượt ngay thì
nhận báo cáo giả. Luôn dùng Agent mới + run_in_background:false, và LUÔN kiểm progress.md/calendar.md/file
thật trước khi tin báo cáo của team.
