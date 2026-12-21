# Bảng việc của PM

Vòng 21/12 13:1x — mkt_trend, XONG. Marketing tra web thật (2 lượt, quá 24h từ lần 18/12), tìm 3 tin mới: Claude Sheets+Whiteboards
(free từ 17-18/12), NotebookLM Data Tables, Claude Voice Mode nâng cấp (chưa gán bài, cần tự thử tiếng Việt trước). Đã ghi
docs/research.md mục "Cập nhật 21/12/2026", brief.md mục Xu hướng đã cập nhật, thêm 2 dòng ý tưởng calendar.md: bài 48
(21/12 21:30, Claude Sheets, nhóm Excel/bảng đang yếu nhất kênh) và bài 49 (22/12 07:00, NotebookLM Data Tables, nhóm học tập
đang mạnh nhất). Đã kiểm thực tế khớp report. Việc dở: bài 48/49 chưa tự thử mẹo qua Chrome — Content phải tự thử trước khi
viết kịch bản (luật chất lượng).

--- lịch sử ---
Vòng 20/12 21:01 — content_make, XONG. Bài 20 (thiệp Noel Gemini) đã HOÀN TẤT cả 3 nền tảng, hẹn 24/12 12:00:
YouTube https://youtube.com/shorts/YiDp-hnKw6I, FB Reel hẹn (không affiliate, Share to Instagram tắt do lỗi cũ), TikTok hẹn
(nhãn AI xác nhận). Dùng ảnh gia đình MẪU/minh hoạ (Nano Banana tạo, không phải ảnh thật anh Huy) vì agent không có ảnh thật —
kịch bản ghi rõ. calendar.md dòng 20 = "đã hẹn giờ". **ĐỢT LÀM LIÊN TỤC 20/12 (45, 32, 43, 46, 47, 20) ĐÃ XONG TOÀN BỘ** —
đã kiểm thực tế khớp report (calendar.md + progress.md). Không còn việc dở từ đợt này; lượt content_make kế tiếp quay lại
chu trình bình thường (Marketing báo bản tin mới hoặc chọn ý tưởng kế trong calendar).

--- lịch sử ---
Vòng 20/12 16:44 — content_make (chế độ LÀM LIÊN TỤC, anh giao). Bài 45, 43 đã HOÀN TẤT cả 3 nền tảng (xem progress.md).
Giao Content làm TRỌN bài 46 (vở ghi → đề cương 1 trang, hook "trước/sau cùng khung", theme khác 43 rung/45 neon/44 giay):
tự thử mẹo thật → kịch bản → render.py → qa_video.py → đăng YouTube hẹn giờ + Facebook Reel **kèm affiliate vở Hồng Hà**
(docs/affiliate-shopee.md: link https://s.shopee.vn/9fNMIQ85Jx, dòng đầu #QuangCao, chỉ nói đúng điều anh đã kể — vở bìa vàng
có ở nhà anh, môn Văn/Sử/Địa, KHÔNG bịa trải nghiệm/độ bền, Share to Instagram TẮT) → TikTok (kiểm nhịp: 21/12 đã có TikTok
12:00 + 19:00 nên bài 46 lên lịch 22/12 12:00 là ngày mới, không đụng nhịp) → cập nhật calendar.md dòng 46.
Sau bài 46 xong, tiếp bài 47 rồi bài 20 (đã giao sẵn trong việc liên tục, không cần PM giao lại nếu còn hạn mức).
Đang chờ Content làm (phiên def0f940), PM không tự làm thay.

Vòng 20/12 15:34 — content_optimize, BỎ QUA. Lý do: brief.md không có mục "bài cũ nên tối ưu" khẩn (mục 2,3 Đề xuất cho Content
ghi rõ "không cần sửa gấp" / là việc sản xuất tương lai, không phải sửa tiêu đề/mô tả bài đã đăng). Ưu tiên vẫn là bài 32 đang kẹt (xem dưới).
ĐÍNH CHÍNH 20/12 15:40: PID 6536/16032 là công cụ gitnexus + ollama của máy anh, KHÔNG phải bản dựng, KHÔNG kill. Bản dựng bài 32 chết vì
chạy nền trong phiên. Đã dựng lại bằng `tools/render.py` (tách phiên, phiên tắt vẫn chạy): xem `render.py wait content/scripts/32-tuan-2-sau-meo.md`.

Vòng 20/12 (~14:5x–15:1x) — content_make, ĐANG CHẠY (chưa xong). Bài 32 (video dài tuần 2, lẽ ra đăng 20/12 10:00, đã trễ):
phiên 19/12 21:18 bấm chạy nền `make_video.py` rồi báo "đang đợi" nhưng máy tắt/treo giữa chừng → tiến trình chết, KHÔNG có mp4.
PM (tôi) đã tự kiểm bằng Win32_Process: không phải agent.py tick trùng phiên (đó là tiến trình tick bình thường đang chờ con chạy xong,
không phải xung đột). Đã tự chạy lại `make_video.py content/scripts/32-tuan-2-sau-meo.md` TRỰC TIẾP (không giao qua subagent nữa vì
subagent cũng chỉ bắn nền rồi báo "đang đợi" — lặp lại đúng lỗi cũ). Audio/ảnh dàn dựng đã có sẵn (cache từ 19/12), bước tốn thời gian
là lệnh `node remotion render` 1 lần cho cả video dài (nhiều phút, CPU tăng dần — xác nhận đang chạy thật, không treo).
Đã đặt watcher nền chờ tới 30 phút cho `output/32-tuan-2-sau-meo.mp4` xuất hiện. XONG RENDER thì làm tiếp: qa_video.py → xem ảnh QA →
vì đã trễ giờ hẹn nên ĐĂNG NGAY (không hẹn xa) YouTube (video dài, có CHƯƠNG) + FB Reel (theo đúng tiền lệ bài 31: không cần TikTok/IG
cho định dạng video dài) → cập nhật dòng 32 trong calendar.md → "đã đăng".

Vòng 19/12 (~13:5x) — content_make, xong. Bài 44 (học tập/tiếng Anh, hook mới "hiện sẵn kết quả") làm từ ý tưởng → đã hẹn giờ cả 3 nền tảng, 20/12 12:00: YouTube hYoSEtUqc0Q, FB (IG lỗi cross-post cũ khi hẹn giờ — không IG), TikTok (nhãn AI xác nhận qua find). Tự thử thật ChatGPT free 19/12, theme "giay" (khác bài 41/42). Chưa đăng bù TikTok backlog 16/22/23 (để lượt sau, không bắt buộc).

Vòng 19/12 (~13:4x) — mkt_comments, xong. 0 bình luận khán giả thật trên cả 4 nền tảng (đã kiểm lại, không đổi so với 18/12 17:4x) — kể cả dưới bài 41 vừa đăng sáng nay. Mẹo mới: Instagram kiểm được qua Meta Business Suite › Inbox › Instagram comments (thay vì instagram.com trực tiếp, hay bị chặn đăng nhập). brief.md mục Khán giả hỏi gì + Đề xuất cho Content đã cập nhật.

Vòng 19/12 (~08:2x) — mkt_report, xong. TIN LỚN: token YouTube API tự hoạt động lại (`upload.py check` OK, không cần anh login).
- Marketing: đọc lại số liệu, xác nhận bài 22 vẫn thắng (61,5% ở lại xem), bài 35/36 vẫn kém, sub vẫn 2, TikTok/IG không đổi. Không có bài thắng mới, không thêm dòng lịch.
- Nhân token sống lại: giao Content đăng nốt bài 41+42 (kẹt từ 18/12). Bài 41: YT hẹn 19:00 19/12 (hERisu10mOQ), FB bị đăng NGAY ~8:28 do lỗi thao tác (không xoá, đã ghi calendar), TikTok hẹn đúng 19:00. Bài 42: YT hẹn 20/12 19:00 (bn1IQBpHKa4), FB+TikTok hẹn đúng 20/12 19:00 (IG vẫn lỗi cross-post cũ khi hẹn giờ). Đã tự kiểm lại qua Chrome xác nhận cả 2 bài đúng trạng thái.
- CẢNH BÁO: lúc đăng TikTok bài 42, Content thấy banner "người khác đang thao tác" trên tab — nghi có phiên Claude/agent khác chạy trùng giờ. Không gây hậu quả (đã kiểm lại), đã báo anh kiểm agent.py/Task Scheduler.

Việc dở — ƯU TIÊN lượt sau:
0. Bài 45, 46, 47 (học tập/tiếng Anh, giờ 21/12-23/12) — tiếp tục khuôn hook mới như bài 44; chờ số bài 41/42/44 trước khi làm thêm khuôn 22/23.
1. Content: xem lại hook loạt 37-39 trước khi dựng (đừng copy khuôn 13-15/35/36 — % ở lại xem thấp dù view cao).
2. Chờ anh trả lời `ask` bài 40 (quyền Gemini Tasks, hỏi 14/12) — thử hướng mới (chỉ bật quyền Gmail hẹp) nếu không trả lời.
3. Hàng đợi TikTok còn lại: bài 16, 22, 23 — xếp nhịp tối đa 2 bài/ngày, cách ≥3h (chưa đăng bù lượt 19/12).
4. Bài 07 (hVjJmQmX5UA): 0 view tuyệt đối, hết cách sửa — không làm thêm.
5. Chờ anh trả lời `ask` TikTok bài 05 trùng 2 lần (hỏi 11/12, không tự xoá).
6. Kênh vẫn chưa có bình luận khán giả thật (kiểm lại 19/12 13:4x, không đổi) — ưu tiên tăng view thật trước khi làm bài trả lời riêng.
7. Theo dõi: tin cảnh báo "phiên Claude khác chạy trùng" sáng 19/12 — nếu lặp lại, dừng ngay và báo anh (luật an toàn cấm 2 phiên cùng lúc).
