# Nhật ký vận hành

Mẫu mỗi lần chạy (mới nhất ở trên):

```
## YYYY-MM-DD HH:MM
- Đăng nhập/token: OK | LỖI (...)
- Bài hôm nay (#NN): đã lên | chưa lên (...)
- Bài ngày mai (#NN): đã hẹn giờ | đang làm | chặn vì ...
- Bình luận: đã trả lời N, bỏ qua M spam
- Số liệu (bài #NN, 24h): xem ... · chia sẻ ... · xem hết ...% · sub mới ...
- Việc cần anh: (không có) | ...
```

---

## 2026-12-31
- Lỗi OAuth Claude 2 lần (19:33, 21:36) chặn mkt_report; anh đăng nhập lại 21:50, chạy lại thành công.
- mkt_report (21:51): bỏ qua giao Marketing — số liệu script gom sẵn 19:33 cho kết luận giống hệt vòng 29/12 (bài 53 vẫn thắng 4 like/506v, bài 16/41 đã có loạt đủ). Kênh vẫn ĐÓNG (27/12 chiều), không thêm loạt.
- content_optimize (21:52): bỏ qua lần 2 (giống vòng 29/12 14:25) — chỉ thị "sửa mở đầu" vẫn là chỉ thị từ trước quyết định ĐÓNG KÊNH, bị CLAUDE.md mới nhất ghi đè.
- Việc cần anh: không có.

## 2026-12-27
- 01:31-01:47 content_make: bài 101 (Gemini Skills — giọng email cá nhân) và 102 (NotebookLM điện thoại) viết kịch bản `style: anim`, cả 2 `pipeline.py add` ĐẠT ngay lần đầu; dây chuyền tự dựng/kiểm/nghiệm thu/hẹn giờ YouTube.
- 01:48-01:53 Dây chuyền xong: bài 101 hẹn YouTube 09/01 07:00, bài 102 hẹn 09/01 12:00 (nghiệm thu AI đạt cả 2).
- 02:01-02:16 pipe_posted: Content đăng FB+IG (hẹn cùng giờ YouTube, nhãn AI bật, IG tự tắt — bug cũ) + TikTok cho cả 2 bài. Phát hiện 19/01 đã kín 2 bài TikTok (99, 100) chứ không phải 1 như ghi trước → nối bài 101, 102 sang 20/01 07:00 và 10:00.
- Việc cần anh: (không có). Lịch "ý tưởng" sẵn sàng còn 0 dòng (101, 102 đã dùng hết) — vòng mkt_trend kế cần thêm ý mới ≥103.
- 08:5x-09:1x Content: dọn nốt FB+TikTok bảng 84-92 (bài 88,89,91,92) — cả 8 bài 84-92 đã xong cả 3 nền tảng.
- 08:5x-09:1x Marketing: thêm bài 93 (NotebookLM Tổng quan bằng video), 94 (trào lưu ảnh linh vật) theo xu hướng tuần.
- 09:1x-09:2x Marketing: việc Số liệu — bài 16, 41 vẫn THẮNG (kiểm chéo YT+FB+IG+TikTok); nối loạt bằng bài 95, 96.
- 09:1x Phát hiện quy trình: always-on tick tự bắt sự kiện mkt_report trước khi PM giao tay — không gây đăng trùng, đã kiểm calendar.md sạch.
- 14:2x content_make: PM tự viết kịch bản bài 93 (NotebookLM Tổng quan bằng video) + 94 (ảnh → vẽ linh vật giống mình), cả 2 đã `pipeline.py add` ĐẠT, dây chuyền đang tự dựng/hẹn giờ.
- Việc cần anh: (không có). Bài 85 affiliate: anh đã duyệt xoá bản cũ 13:24, xong.
- 03:01-03:04 mkt_trend: lịch chỉ còn 4 dòng "ý tưởng" (37-39, 34) đều bị chặn → Marketing thêm bài 103 (09/01 19:00) + 104 (09/01 21:30), xu hướng Gemini Live (camera điện thoại, free mọi gói từ 05/2025); lưu ý Content phải tự thử thật bằng điện thoại, không kiểm qua Chrome được.

## 2026-12-25
- 08:25 Xử lý hàng đợi đêm 24/12: pipe_fix bài 58/60 đã tự sửa+đăng từ phiên trước (xác nhận XONG qua pipeline status, không làm lại). Sửa calendar.md dòng 62 (mô tả cũ "phục chế ảnh" sai, đổi đúng thành "3 concept chụp ảnh Tết" khớp video thật).
- 08:30-08:51 Content: bài 63 "giảm cân/calo" PM chặn (trái luật y tế) → bỏ hẳn, thay ý mới "agenda họp chia phút" (youtube.com/shorts/pC81BGv4PLo, 30/12 12:00). Bài 64 "dọn nhà Tết" (shorts/5X0p-Ql-UC0, 30/12 19:00), bài 65 "caption bán hàng 3 giọng" (shorts/HhztXDelg4w, 30/12 21:30) — cả 3 đã hẹn YouTube.
- 08:50-08:51 pipe_posted bài 58/60/61/62: xong cả FB Reel (hẹn cùng giờ YouTube 29/12) + TikTok (dời sang 1-3/1/2027 vì 25/12-1/1 đã kín nhịp 2 bài/ngày, tự kiểm Studio thật trước khi xếp).
- 08:56-09:00 Content tiếp bài 66 "flashcard ôn lặp cách quãng" (shorts/l59Ezxe0XVI, 31/12 07:00). Bài 67 "ảnh tủ lạnh" không có ảnh thật để thử → đổi sang "gõ nguyên liệu còn lại" (text thuần), đang dựng.
- Việc cần anh: (không có). Còn lại: bài 67 chờ dây chuyền xong; bài 63-67 cần FB/TikTok (pipe_posted lượt sau); bài 68-71 còn "ý tưởng" chưa viết kịch bản.
- 13:2x-13:5x PM: kiểm lại sự kiện tồn (pipe_posted 67/68/69, pipe_fix 68/69) — xác nhận cả 3 bài đã XONG hoàn toàn (pipeline.py status + calendar.md khớp), không làm lại. Giao Content bài 70 ("phòng khách → Gemini bày Tết", ảnh mẫu CC0) + 71 ("vé xe → bảng lịch trình", ảnh vé giả tự tạo) — cả 2 thử thật trên Gemini web, `pipeline.py add` ĐẠT, đã KIỂM THẬT qua `pipeline.py status` (70 đang dựng, 71 chờ chạy). calendar.md → "kịch bản xong". Lịch hết "ý tưởng" phía trước — lượt sau cần thêm ý mới (≥72).
- 14:0x-14:4x PM (anh giao "chạy hết tốc lực"): Marketing thêm 12 ý 72-83 vào calendar (02-04/01/2027, không trùng, không y tế/tài chính). Content: bài 70+71 XONG cả 3 nền tảng (FB+TikTok hẹn 07/01 07:00 & 12:00). Viết mới + XONG đăng YouTube bài 72, 73, 74 (còn thiếu FB/TikTok, xếp TikTok từ 08/01). Đã kiểm thật qua `pipeline.py status`, không phải báo cáo giả.
- 14:5x PM: Content làm FB+TikTok xong bài 72/73/74 (TikTok hẹn 08/01 07:00·12:00, 09/01 07:00) và viết mới + đăng YouTube xong bài 75-80 (81-83 còn chạy dây chuyền lúc kết phiên). Bài 77 nghiệm thu bắt lỗi DỰNG THẬT (không phải đọc sai) — chữ "ỉ" trong "không chỉ" mất dấu hỏi ở bong bóng ĐÁP cỡ nhỏ, PM xác nhận bằng mắt qua ảnh QA, đổi theme chanh→giay rồi add lại, đang chờ kết quả để biết lỗi do Verdana hay do Video.jsx nói chung. Lịch hết "ý tưởng" sau bài 83 — cần Marketing thêm ý mới lượt sau.

## 2026-12-24
- 07:57 anh bấm BẬT LẠI agent (đã tắt từ 22/12 22:06).
- 07:59 mkt_trend: lịch chỉ còn 2 dòng "ý tưởng" khả dụng thật (26, 30) — giao Marketing tra xu hướng gấp. Kiểm 3 ứng viên script: loại Gemini Computer Use (vẫn Mac/vài nước) và Gemini gọi điện (cần gọi thật, không demo bằng Chrome); chọn "Nhập bộ nhớ vào Gemini" (gemini.google.com/import, free, đã tự thử nút bấm thật qua Chrome). Thêm bài 54 (25/12 07:00, nguồn ChatGPT) + bài 55 (25/12 12:00, nguồn Claude) vào calendar.md — đã kiểm file thật. docs/research.md + brief.md cập nhật mục Trend 24/12.
- 08:08 content_make bài 54: kịch bản hoạt hình "Chuyển trí nhớ ChatGPT sang Gemini" (theme sang), câu lệnh tự thử thật (Qwen3 8B). YouTube hẹn 25/12 07:00 (0rX3EYmZJnU, bản nháp lỗi mklT3rRe8Lw để riêng tư), FB Reel hẹn 25/12 07:00 (IG Off — bug cũ), TikTok hẹn 28/12 12:00 (25-27/12 đã đủ nhịp 2 bài/ngày). Đã kiểm calendar.md khớp thật, commit + push.
- Sự cố quy trình: lần giao việc đầu cho Content trả lời rỗng nhưng âm thầm sinh 2 tiến trình nền ngoài ý muốn; phải giao lại lần 2 ép "chỉ báo việc đã làm thật" mới ra kết quả. Không gây đăng trùng (đã kiểm), đã ghi chi tiết vào bộ nhớ dài hạn để lượt sau cảnh giác với các task-notification tới sau.
- 10:46 PM: sửa kịch bản bài 55 theo lỗi nghiệm thu (phụ đề trống 18.5s + hook quá dài) rồi add lại dây chuyền — hẹn giờ 25/12 12:00 (bj0Lr_NzJ-I). Bài 26 (đã lên YouTube 31/12 12:00) giao Content hẹn Reel FB + TikTok cùng giờ, calendar.md dòng 26 đã cập nhật.
- 16:4x content_make bài 30 (ý tưởng dùng được cuối cùng, 37-39/34 vẫn chờ): viết kịch bản "trợ lý cá nhân gộp mẹo 30 ngày" (style anim, theme neon), dời khung 15/12 quá hạn → 24/12 21:30 (trống gần nhất). Content sửa 3 chỗ (GIỮ, bớt khẳng định ĐỌC, thêm "Mẹo 30/30") rồi `pipeline.py add` ĐẠT lần 2 — dây chuyền đang tự thử/dựng/hẹn giờ, theo dõi bằng `pipeline.py status 30`.
- 20:5x PM: bài 56 (pipe_posted) hẹn xong Reel FB 27/12 07:00 + TikTok 30/12 19:00 cả 3 nền tảng; bài 57 (pipe_fix) sửa ĐÁP cảnh ket-qua (bỏ khẳng định chưa kiểm chứng), add lại ĐẠT, hẹn YouTube 28/12 07:00 https://youtube.com/shorts/8naBvwGKlYg (còn thiếu FB/TikTok, để lượt sau).
- Việc cần anh: không có.

## 2026-12-20
- content_optimize (15:34): bỏ qua — brief.md không có mục tối ưu khẩn (các gợi ý đều "không cần sửa gấp" hoặc là việc sản xuất tương lai).
- Phát hiện: tiến trình render bài 32 (video dài tuần 2, nhiều lần bị ngắt từ 19/12) chạy 38 phút nhưng CPU chỉ 3.6s — nghi TREO, không phải đang render thật. Đã ghi board.md để vòng content_make kế tiếp kiểm/kill/chạy lại (cân nhắc ENGINE=ffmpeg nếu Remotion tiếp tục treo).
- content_make (đợt làm liên tục 15:3x–21:2x): làm trọn 6 bài 45, 32, 43, 46, 47, 20 — tất cả đã hẹn giờ/đăng đủ YouTube + Facebook + TikTok (bài 45, 46 kèm affiliate Shopee theo docs/affiliate-shopee.md; bài 32 video dài đăng ngay, không cần IG/TikTok). Bài 20 (thiệp Noel) dùng ảnh gia đình MẪU/minh hoạ vì agent không có ảnh thật. Đã kiểm thực tế khớp calendar.md — không còn việc dở từ đợt này.
- Việc cần anh: không có.

## 2026-12-19
- mkt_report (08:2x): Marketing đọc lại số liệu, xác nhận bài 22 vẫn thắng (61,5% ở lại xem), bài 35/36 vẫn kém, sub vẫn 2. Không có bài thắng mới.
- Phát hiện lớn: `upload.py check` chạy OK — token YouTube API tự hoạt động lại, không cần anh login nữa.
- Đã giao Content đăng nốt bài 41 (YT hẹn 19:00 19/12 hERisu10mOQ, FB bị đăng NGAY ~8:28 do lỗi thao tác — không xoá, TikTok hẹn đúng 19:00) và bài 42 (YT hẹn 20/12 19:00 bn1IQBpHKa4, FB+TikTok hẹn đúng 20/12 19:00). Đã tự kiểm lại qua Chrome xác nhận đúng trạng thái.
- Cảnh báo: lúc đăng TikTok bài 42 thấy banner "người khác đang thao tác" — nghi 2 phiên Claude chạy trùng. Không gây hậu quả, đã báo anh kiểm agent.py/Task Scheduler.
- mkt_comments (13:4x): kiểm lại cả 4 nền tảng (cách lần trước 20h) — vẫn 0 bình luận khán giả thật, kể cả dưới bài 41 vừa đăng. Mẹo mới: Instagram kiểm được qua Meta Business Suite › Inbox › Instagram comments.
- content_make (13:5x): bài 44 (từ vựng tiếng Anh, hook mới) làm trọn từ ý tưởng → đã hẹn giờ 20/12 12:00 cả 3 nền tảng: YouTube hYoSEtUqc0Q, FB (IG lỗi cross-post cũ khi hẹn giờ), TikTok (nhãn AI xác nhận qua find). Tự thử thật ChatGPT free 19/12, theme "giay".
- Việc cần anh: xem lại agent.py/Task Scheduler có chạy trùng phiên không (luật an toàn cấm mở nhiều phiên cùng lúc).

## 2026-12-18
- Agent nghỉ hoàn toàn 15-17/12 — 17:3x thức dậy xử lý backlog: auth_problem, mkt_trend, tiktok_post (bài 10 đã đăng thật từ 10/12 không đăng lại; bài 31 bỏ qua; đăng bài 11 thành công 17:36).
- mkt_trend: thêm Claude Quick Write (giọng nói, beta), Copilot free Think Deeper/Voice; Gemini Agent mới chưa tới VN.
- mkt_report (18:0x): BÀI THẮNG xác nhận bài 22 (chụp hoá đơn→bảng Excel) 63,6% ở lại xem — cao nhất kênh; bài 23 (NotebookLM) 50%. Thêm bài 41-43 cùng khuôn vào calendar.md. Sửa nhận định sai cũ: loạt khó nói 37-39 vẫn kém (bài 35 6,1%, bài 36 12,7%).
- mkt_comments (17:4x): 0 bình luận khán giả thật trên cả 4 nền tảng cần trả lời.
- content_make (17:55-18:0x): xác nhận `upload.py check` → token YouTube chết thật (RefreshError). Giao Content làm bài 41 (khuôn thắng bài 22) tới video xong + QA sạch, dừng trước upload. calendar.md dòng 41 → "video xong".
- content_optimize (18:1x): bỏ qua sửa tiêu đề/mô tả bài cũ (brief nói không gấp + token vẫn chết) — thay bằng kịch bản bài 42 (sổ chi tiêu viết tay, khuôn bài 22) tới video xong + QA sạch; sửa ghi chú sai cũ "thắng: bài 13" ở dòng 37-39 thành cảnh báo đúng.
- Việc cần anh: chạy `upload.py login` (đã báo nhiều lần, chưa có gì mới để báo thêm — bài 41+42 đang chờ).

## 2026-12-14
- content_make (~08:3x): Chrome vẫn mất kết nối (lần 4) — PM tự kiểm trước khi giao, Content không thử lại. Viết kịch bản 3 bài trễ giờ hôm nay: #22 (07:00, đã trễ), #23 (12:00), #25 (21:30) — mỗi bài đánh dấu "chưa thử mẹo, cần Chrome để verify" trước khi dựng/đăng. Cập nhật calendar.md 3 dòng → "kịch bản xong". Thêm bài mới #40 "Gemini Tasks đọc hộp mail" vào calendar (17/12 07:00). Không dựng/không đăng gì. Việc cần anh: mở lại Chrome extension — hiện chặn cả việc thử mẹo, quay cảnh, đăng FB/TikTok cho các bài hôm nay.
- mkt_comments (~08:2x): YouTube 0 bình luận thật chưa trả lời (quét cả bài mới 16,17,18,21,35,36 qua API). FB/IG/TikTok bỏ qua — Chrome vẫn mất kết nối (PM tự xác nhận lần 3 bằng `tabs_context_mcp`). Đã chốt "Đề xuất cho Content" trong brief.md theo 6 ưu tiên (bài 07, hook loạt 36-39, bài Gemini Tasks, hook bài 04, bài trend mới, IG). Không `send` lại (chưa có gì mới).
- mkt_report (~08:2x): Marketing cập nhật Số liệu/Bài thắng trong brief.md. Chrome extension vẫn mất kết nối (cùng lỗi TikTok 08:08) → không đọc được % Ở lại xem (YouTube), Facebook, TikTok, Instagram. Chỉ lấy được số liệu thô qua `upload.py stats`: 13 (210 xem), 04 (200), 15 (122) cao nhất view nhưng CHƯA xác nhận hook tốt (thiếu % ở lại xem). Bài 07 vẫn 0 toàn bộ (>4 ngày). Bài 16,17,18,21,35,36 chưa có số liệu API (quá mới). Sub kênh vẫn 2, không đổi. Chưa thêm ý tưởng calendar (chưa có bằng chứng khuôn thắng). Việc cần anh: mở lại Chrome extension để đọc % ở lại xem bài 35 (ưu tiên cao nhất) khi có thể.
- mkt_trend (08:08): Marketing tra xu hướng mới — Gemini Skills (free, thay Gems), Gemini nhớ hội thoại cũ, NotebookLM 2026 free (nối bài 23); Gemini Tasks vẫn ưu tiên 1, chưa có dòng ý tưởng riêng trong calendar. Đã cập nhật docs/research.md + brief.md.
- tiktok_post bài 15 (08:08): BỊ CHẶN — Chrome extension "Claude in Chrome" không kết nối, Content không vào được TikTok Studio. Video+QA bài 15 đã sẵn (output/15-giai-thich-3-muc.mp4). Chưa đăng, chưa sửa calendar.md dòng 15.
- Việc cần anh: mở lại Chrome/extension để chạy tiếp TikTok bài 15 — đã `send` báo.
- Chrome nối lại (~09:13): Content hoàn thiện bài 22+23 (thử mẹo thật, dựng, QA, đăng YouTube+FB Reel), cả 2 đều IG vẫn 0 bài (lỗi cross-post cũ). Việc tiktok_post lúc 09:14 báo "đăng bài 12" nhưng kiểm Studio phát hiện bài 15 **đã đăng thật từ 12/12 12:00** (TikTok tự chạy lịch hẹn phía server dù Chrome từng mất kết nối) — sửa calendar.md, không đăng trùng, không đăng bài 12 (giữ nhịp ≥3h). content_optimize: bài 04/07 bỏ qua (không phải lỗi metadata), viết khung kịch bản bài #40 (Gemini Tasks đọc hộp mail) — chưa thử mẹo thật.
- 13:0x tiktok_post (báo "bài 11" nhưng PM kiểm hàng đợi, đúng ra phải là bài 12 trước): giao Content kiểm Studio trước — bài 12 và 11 đều chưa có, nhưng phát hiện **bài 10 đã đăng thật từ đợt đăng dồn 10/12 7:51 CH** (ngoài hàng đợi, sửa calendar.md không đăng lại). Đã đăng bài 12 ("Tóm tắt PDF") lên TikTok — caption mới, nhãn AI bật đã kiểm ảnh chụp, cách bài 35 thật (13/12 19:00) ~18h nên đủ ≥3h; sau đăng Studio xác nhận "Đang được xét duyệt". Hàng đợi còn lại: 11 → 31 (bài 11 chờ ≥3h từ 13:0x + kiểm lại giới hạn 2 bài/ngày).
- 14:0x content_make (ngày đã vượt ngân sách $13.4/$10, chỉ còn chạy content_make): bài 25 "CV theo JD" xong trọn — thử mẹo thật trên Gemini free, dựng, qa_video.py sạch, hẹn giờ 21:30 cả 3 nền tảng (YouTube LgR6HZ44InM, FB Reel, TikTok nhãn AI đã bật). Phát hiện: hẹn giờ Reel FB thì "Share to Instagram" bị khoá tắt (disabled khi chọn Schedule) — không phải lỗi thao tác.
- 15:3x content_make: giao bài 40 "Gemini Tasks đọc hộp mail" (ưu tiên 1 brief). BỊ CHẶN: Gemini bắt buộc hộp thoại "Giao nhiệm vụ cho Gemini" xin quyền rộng (dữ liệu ứng dụng kết nối, chia sẻ tên/liên hệ/tệp cho bên thứ 3) cho MỌI tác vụ Tasks — ngoài quyền PM tự duyệt (đổi liên kết tài khoản). Content bấm "Không, cảm ơn", chưa tạo tác vụ, chưa xác nhận mẹo thật. Đã `ask` anh có duyệt cấp quyền này không; chưa dựng/chưa đăng bài 40.

## 2026-12-13
- mkt_trend (2 lần trùng, anh bấm "Chạy ngay" 08:57): giao Marketing tra xu hướng mới (không chờ thứ Hai vì anh yêu cầu). Xong, cập nhật docs/research.md + brief.md.
- Phát hiện quan trọng: **Gemini Tasks** mở free 190 nước từ 02/12 (có VN) — tự đọc hộp mail, soạn sẵn trả lời email/tin nhắn chưa trả lời → khớp đúng khuôn đang thắng (bài 13 "khó nói... 10 giây"). Đã ghi board.md để Content làm bài mẫu khi tới lượt content_make.
- Khác: Nano Banana 3 thêm tách nền trong suốt; ChatGPT free bỏ giới hạn chat + nút Think (ưu tiên thấp hơn, không phải Gemini).
- content_make (12:40-14:23, 2 phiên bị session limit giữa chừng): bài 35 "từ chối sếp" xong toàn bộ — YouTube hẹn 19:00 (Acnbwm-qPs8), FB Reel hẹn 19:00; Instagram vẫn lỗi cũ (toggle tự tắt khi hẹn giờ); không TikTok (tạm dừng toàn kênh). Việc kế: đo % ở lại xem bài 35 sau 19:00 trước khi làm 36-39.
- Việc cần anh: không có.

## 2026-12-12
- mkt_trend (2 lần trùng, 08:2x): bỏ qua — research.md mới tra 09/12 (3 ngày), lịch lặp lại đã chốt thứ Hai; timer mới 15/12 08:00.
- check_stats bài 07/08/09 (08:2x-08:3x): bài 09 tốt nhất kênh (% ở lại xem tăng đều 18,8%→27,8%→30,0%, hook "hết lỗi #VALUE! Excel" nên lặp lại); bài 08 giảm đều (13,2%→10,6%); bài 07 bất thường — 0 xem/0 like sau ~48h dù xác nhận qua YouTube API public/processed/không bị từ chối, khác hẳn 08/09 đăng cùng giờ. Đã `send` báo anh.
- Phát hiện kèm: bài 08 thiếu Reel Facebook (không có trong Content Library) → đã đăng bù ngay: https://www.facebook.com/share/r/1D9sH54qFY/.
- Sửa lại giả thuyết Instagram: toggle "Share to Instagram" hiện "On" cả khi đăng Reel NGAY (bài 08) nhưng Instagram vẫn 0 bài — giả thuyết cũ "chỉ lỗi khi hẹn giờ" không còn đúng hoàn toàn, lỗi rộng hơn, cần điều tra lại ở vòng mkt_report kế (ghi CLAUDE.md mục 6).
- Việc cần anh: không có (đã gửi 1 tin số liệu+bất thường bài 07/08 trong lượt này).

## 2026-12-11
- mkt_fb_long31 (~09:4x, Chrome Facebook insights, ~24h sau đăng): bài 31 (video dài) 146 lượt phát/138 viewer, 25 qua giây 3 (17,1%, ngang Reel ngắn) nhưng TB chỉ xem 4 giây, xem hết TB 1%, 1 người tới mốc 1 phút, 0 bình luận/chia sẻ, 0 follow mới — FB phát nó như Reel ngắn (97,9% traffic Reels feed) nên không ai ở lại xem hết video dài 8-10 phút. Đã ghi brief.md.
- mkt_trend (2 lần trùng, 08:08-08:11): bỏ qua, không giao Marketing — trend mới tra 09/12, lịch lặp lại thứ Hai 15/12.
- mkt_report (2 lần trùng, 08:1x): giao Marketing đọc số liệu YouTube+FB+IG+TikTok, so với 10/12 14:3x. Bài 09 cải thiện rõ nhất (18,8%→27,8% ở lại xem); bài 04, 11 vẫn kém nhất ổn định lần 3; FB view cao (09, 05) nhưng % qua giây 3 chỉ 10-18%.
- Phát hiện TikTok bài 05 đăng trùng 2 lần — không tự xoá (luật an toàn), đã hỏi anh qua `ask`.
- Bất thường chưa giải quyết: Instagram @ngochuy13 vẫn 0 bài viết dù 44 follower + bài FB đăng ngay (không hẹn giờ) — cross-post vẫn lỗi, cần kiểm lại khi có phiên content.
- Việc cần anh: quyết TikTok bài 05 trùng (xoá/giữ/riêng tư).
- redo_uploads (sự kiện cũ, nay lỗi thời): đối chiếu calendar.md — cả 7 bài (08/05/10/11/06/07/31) đã "đã đăng" từ hôm trước — bỏ qua, không giao team.
- mkt_comments: giao Marketing kiểm tra lại 4 nền tảng — vẫn 0 bình luận chưa trả lời (không đổi so với 10/12 14:40). brief.md cập nhật mục Khán giả hỏi gì + Đề xuất cho Content.
- content_make: giao Content xác nhận bài 13 (FB+TikTok hẹn 21:30, YouTube đã đăng) và sản xuất bài 14 (tin nhắn gửi sếp, Gemini) — YouTube+FB+TikTok hẹn 12/12 07:00. Instagram bài 13/14 vẫn 0 do toggle Share-to-Instagram tự tắt khi hẹn giờ Reel (xác nhận nguyên nhân, chấp nhận hạn chế, không đào sâu thêm).
- 18:0x check_stats bài 05: YouTube Studio chỉ 2 xem từ khi đăng → "Không đủ dữ liệu" cho % ở lại xem/chia sẻ/% xem hết (chưa phải 0, chỉ chưa đủ mẫu); đọc lại sau khi view tăng. Ngân sách hôm nay đã $12.2 (2,4x mức ngày) — dừng phiên, không mở thêm việc khác.

## 2026-12-10
- Bài 31 (video dài tuần 1): thử đăng lại YouTube lúc 10:3x (ưu tiên cao hơn 05–07) — vẫn bị chặn "exceeded the number of videos they may upload", giống 05/06/07/08/10. Không thử bài khác, không đụng FB (đã đăng 10/12, reel 1039510072528835). Hẹn lại timer redo_long31 12:33.
- 12:01 content_make: tiếp tục bỏ qua làm bài 12 mới — nhận ra giới hạn upload là theo ngày/24h (chặn từ ~08:17), không phải cứ 2h lại mở; backlog 7 bài vẫn chờ. Đề xuất vòng sau giãn redo_uploads/redo_long31 về gần mốc 24h (~11/12 08:17) cho đỡ tốn quota thử sớm vô ích.
- 12:46 redo_long31: giới hạn upload MỞ LẠI sớm hơn dự kiến. Bài 31 + bài 08 đăng YouTube thành công; giao Content đăng tiếp 05/10/06/07/11 — cả 5 bài lên YouTube + Facebook Reel (Publish now, nhãn AI) không gặp chặn lại. Backlog "video xong" chờ upload nay đã TRỐNG.
- 15:17 timer redo_uploads (đặt lúc chặn, nay đã lỗi thời): đối chiếu calendar.md xác nhận 08,05,06,07,10,31,11 đều "đã đăng" có link — bỏ qua, không thử API, không giao team.

## 2026-12-09 — khảo sát kênh lần đầu
- Đăng nhập: OK (Chrome của anh).
- Kênh: Huy Pham · @HuyPham1989 · 2 người đăng ký · 0 video/Shorts · 0 bài đăng cộng đồng · 1 danh sách phát công khai "nhac Relax" (22 video, ngoài chủ đề).
- Bài hôm nay: chưa có (lịch bắt đầu 15/12/2026).
- Việc cần anh: quyết đổi tên kênh sang "AI Dùng Ngay" hay giữ tên; xử lý danh sách phát "nhac Relax" (giữ / ẩn).

- 09/12 bài 01: 122 xem, ở lại 23,4%, xem TB 14/31s, 0 chia sẻ → hook yếu; bài sau mở bằng clip kết quả trước/sau (docs/research.md).
- 09/12 bài 02: thử ChatGPT+Gemini (Gemini tự hỏi lại cả khi không có mẹo → sửa kịch bản nói ChatGPT), cảnh Gemini, giọng nhân bản, 43,7s, hẹn 16/12 19:00 https://youtube.com/shorts/JKrqD48XB4I

## 2026-12-09 14:30 — chạy hằng ngày
- Token: OK · Bài hôm nay: không có (lịch đăng từ 16/12; #02 đã hẹn 16/12).
- #03: thử ChatGPT free (hỏi thường cũng đã tự ghi nguồn → sửa kịch bản, bỏ ý "không có câu này AI bịa"); có câu lệnh → "tôi không chắc" số khách 2025. 34,8s, hẹn 17/12 19:00 https://youtube.com/shorts/2mPh5qWVQBg
- #04: thử ChatGPT free, trước 4 icon + 3 hashtag, sau đúng nhịp bài mẫu. 38,5s, hẹn 18/12 19:00 https://youtube.com/shorts/_9skVX5Xw9g
- Bình luận: 0 mới · Số liệu: API chưa có số; không đọc lại Studio (đã ghi số bài 01 sáng nay).
- FB Reels: chưa có bài nào tới ngày đăng → bỏ qua. Việc cần anh: không có.

- 09/12 15:00 (anh bảo): đăng ngay 03, 04 bằng `upload.py publish`; lịch 05–30 dời lên mỗi ngày từ 10/12, video dài 13/12, 20/12, 27/12, 03/01. 02 vẫn hẹn 16/12.
- 09/12 15:20: anh bảo đăng YouTube là đăng cả Facebook → Reels 03, 04 lên trang Dev . AI Dùng Ngay (nhãn AI bật); 01 đã có sẵn (132 lượt xem). Luật ghi vào CLAUDE.md + daily-run 3c.
- 09/12: anh bảo công khai 02 → `upload.py publish 02` + Reel 02 lên Facebook (nhãn AI). 01–04 đều đã lên cả 2 nơi.

## 2026-12-09 — publish_due bài 05
- Token: OK. Thử mẹo trên Gemini free (menu đổi tên: "Trí thông minh cá nhân → Chỉ dẫn cho Gemini", không còn "Thông tin đã lưu"); ChatGPT đã có dữ liệu cá nhân thật của anh nên không quay, chỉ xác nhận đường dẫn menu còn đúng. Thêm mẫu "kế toán" demo vào Gemini → hỏi thử → AI trả lời đúng giọng, đúng mẫu → xoá mục demo khỏi tài khoản thật, chỉ giữ ảnh chụp.
- Sửa kịch bản 05 theo tên menu mới + CLIP thật (content/clips/05-nhap-chi-dan.png, 05-sau-gemini.png).
- Dựng (Remotion, theme rung, 43,6s) → hẹn giờ YouTube 10/12 19:00: https://youtube.com/shorts/Y9VphAuCy9o
- FB Reel: chưa đăng (giờ hẹn YouTube chưa tới) → đặt timer publish_due 10/12 19:05 để đăng Reel cùng lúc YouTube lên.
- Việc cần anh: không có.

## 2026-12-09 — PM vòng Marketing+Content, việc 1 (Xu hướng)
- Giao Marketing tra xu hướng → brief.md cập nhật: nổi bật "sửa ảnh bằng 1 câu" (Nano Banana 3, Gemini), Gemini Live luyện nói, ưu tiên Gemini/tiếng Việt. docs/research.md không sửa (dữ liệu <24h).
- Việc cần anh: không có.

## 2026-12-09 19:21 — PM vòng Marketing+Content, việc 2 (Số liệu)
- Giao Marketing đọc số liệu YouTube+Facebook → brief.md mục Số liệu cập nhật: bài 04 cao nhất (240 xem); bài 02/03 thấp nhưng mới đăng, đọc lại sau 24-48h; YouTube Analytics (%xem, chia sẻ) chưa có số (video quá mới, không phải lỗi API).
- Việc cần anh: không có.

## 2026-12-09 — PM vòng Marketing+Content, việc 3-4 (Bình luận, Sản xuất)
- Việc 3: Marketing kiểm bình luận YouTube+Facebook bài 01-04 — 0 bình luận cả 2 nền tảng, kênh còn mới, không phải lỗi.
- Việc 4: giao Content làm bài 06 (sớm nhất chưa hẹn giờ) — thử mẹo trên Gemini free đúng y kịch bản, dựng theme "sang", đã hẹn giờ YouTube 11/12 19:00: https://youtube.com/shorts/3UH5W8RF-kM. FB Reel đặt timer đăng 11/12 19:05 (sau khi YouTube công khai).
- Việc 5 (Tối ưu): bỏ sửa bài cũ (02/03 chưa đủ 24-48h số liệu) → giao Content viết kịch bản bài 08 (trend Nano Banana 3/Gemini), đã thử mẹo thật + 3 ảnh content/clips/08-*.png, calendar.md → "kịch bản xong".
- Việc cần anh: không có. Vòng 5/5 xong, nghỉ 1h rồi vòng mới.

## 2026-12-09 19:13 — anh bấm chạy ngay việc 1 (Xu hướng), vòng mới
- Việc 1: bỏ qua giao lại Marketing — research.md mới tra 18:20 (<1h), brief.md còn đúng, chốt lặp lại vào thứ Hai.
- Việc 2 (Số liệu): bỏ qua — brief.md vừa cập nhật cùng ngày, bài 02/03 chưa đủ 24h; timer check_stats đã đặt 11/12.
- Việc 3 (Bình luận): bỏ qua — kiểm tra gần nhất 18:52 (26 phút trước) đã ra 0 bình luận, không có video mới công khai từ đó nên không thể có bình luận mới.
- Việc 4 (Sản xuất): giao Content làm bài 07 (sớm nhất chưa hẹn giờ, "trả về dạng bảng") — thử thật trên Gemini free, theme "dem", đã hẹn giờ YouTube 12/12 19:00: https://youtube.com/shorts/d8NH63RSONE. FB Reel đặt timer đăng 12/12 19:05.
- Việc 5 (Tối ưu): không sửa bài cũ (02/03 chưa đủ 24h, bài 01 chờ video dài tuần 1 chưa đăng) → giao Content viết kịch bản bài 09 ("công thức Excel tiếng Việt"), thử thật Gemini free + Google Sheets, calendar.md → "kịch bản xong". Vòng 5/5 xong, nghỉ 1h.
- Việc cần anh: không có.

## 2026-12-09 22:14 — sự kiện content_make (bài 08)
- Soát lịch theo brief.md (bài 10-19): không cần sửa, trend chính đã có sẵn ở bài 08/17.
- Giao Content dựng + hẹn giờ bài 08 ("xoá người đổi nền — Nano Banana 3/Gemini"), theme "giay", YouTube hẹn 10/12 07:00: https://youtube.com/shorts/0jS5AcRc8ds. FB Reel còn treo (xem ghi chú commit 8a3c641 đổi cách hẹn FB, chưa áp dụng lại cho bài 08).
- Việc cần anh: không có.

## 10/12/2026 sáng — làm lại bài 05–09 theo luật hook mới (anh duyệt xoá 1 lần)
- Dựng lại 05–09: cảnh đầu có chữ kết quả + ảnh kết quả ngay khung 0; câu kết "Mẹo NN/30 · mai có mẹo tiếp".
- Facebook: đã xoá 5 Reel hẹn giờ cũ (09 bị trùng 2 lần) + Reel 08 đã đăng 07:00. 09 mới hẹn 12:00.
- YouTube: 09 mới 4WSTYDZKGXw hẹn 12:00, đã xoá 09 cũ E5by-1q91JY. Tải 08 thì bị chặn "exceeded the number of videos they may upload" (giới hạn của kênh) → 05/06/07 cũ chuyển riêng tư, 08 cũ 0jS5AcRc8ds tạm để công khai; timer `redo_uploads` 2h thử lại.

## 10/12/2026 09:10 — thử video dài 31 sớm để lấy số liệu (anh bảo)
- Dựng 31 (5:51, 16:9, 8 chương, ảnh thử thật Gemini 10/12 + bài 02–06). Ảnh bìa có.
- YouTube: bị chặn "exceeded the number of videos they may upload" (giới hạn kênh) → chưa đăng; thử lại khi hết chặn: `upload.py upload content/scripts/31-tuan-1-cau-lenh.md now`.
- Facebook: bản 720p 9,4 MB đăng ngay lên trang (dạng Reel ngang), nhãn AI bật, không Boost.
- Việc cần anh: không.
- 09:31 content_make: dò lại bài 08 — vẫn chặn upload, không đụng 05/06/07/10/31. Làm bài 11 (biên bản họp) tới "video xong", chưa đăng. Timer redo_uploads 15:41.
- 10:3x: dò lại bài 31 (video dài) — vẫn chặn upload. Timer redo_uploads 12:01, redo_long31 12:33.
- 10:46 content_make: bỏ qua làm bài mới (12) — backlog 7 bài đã "video xong" vẫn chặn upload, làm thêm chỉ tăng backlog.
- 12:03 bỏ qua redo_uploads (còn ~20h tới mốc reset 24h, timer dời 11/12 08:20) và content_optimize (bài 02 mới 21h, chưa đủ 24h để tối ưu, timer dời 15:10).
- 12:46 redo_long31: giới hạn upload MỞ LẠI sớm hơn dự kiến — bài 31 + bài 08 lên YouTube; giao Content đăng tiếp 05/10/06/07/11 → cả 7 bài backlog lên YouTube+Facebook. 13:16 giao Content làm bài 12 (tóm tắt PDF) + đăng TikTok backlog 11 bài.
- 14:31 mkt_report: bài 04 xác nhận hook yếu (8,4% ở lại xem, không đổi 24h); bài 08/09 (hook sửa) đỡ hơn (13,2%/18,8%) nhưng chưa đạt 40%. Phát hiện Instagram @ngochuy13 0 bài viết dù 11 Reel FB đã đăng (cross-post có vẻ hỏng) → đã `send` báo anh.
- 14:40 mkt_comments: vẫn 0 bình luận mới cả 4 nền tảng. TikTok Studio vẫn "chưa có bài đăng nào" — việc đăng TikTok backlog (giao 13:16) chưa xác nhận xong, theo dõi tiếp vòng content_make/optimize kế.
- 19:34 content_make (2 sự kiện trùng): bài 12 hẹn giờ YouTube xong (H9d-fiwDCs0, 11/12 12:00) + hẹn Reel FB cùng giờ. Phát hiện: Facebook không cho bật "Share to Instagram" khi hẹn giờ (chỉ Publish now) — lý do Instagram 0 bài trước đó, không phải lỗi cấu hình. TikTok backlog thêm bài 08 xong; 10/11/31 chưa xác nhận.

## 2026-12-11
- 08:08 mkt_trend: phiên bắt đầu nhưng không ghi "xong" (có thể bị ngắt) — board.md/brief.md không đổi gì từ phiên đó.
- mkt_trend (2 sự kiện trùng): BỎ QUA — research.md mới tra 09/12 (2 ngày), lịch lặp lại là thứ Hai (15/12), tra lại ngay trùng việc tốn token. Việc dở còn lại: xác nhận TikTok bài 10/11/31/12.
- 09:06 check_stats (phiên trước bị ngắt, nối lại): bài 04 sau đổi tiêu đề vẫn 8,3% (số lifetime, video mới ~42h) — còn quá sớm, hẹn đọc lại 13/12. Bài 01 ổn định 23,7%, bài 03 yếu 21,1%, bài 02 mẫu quá nhỏ.

## 2026-12-12
- 08:2x check_stats 07/08/09: bài 09 tốt nhất kênh (30,0% ở lại xem, tăng đều); bài 08 kém nhất, giảm đều (10,6%); bài 07 bất thường 0 xem/0 like sau ~48h dù API xác nhận public/processed — đã `send` báo anh.
- 08:31 Content đăng bù Reel FB bài 08 (thiếu từ 10/12): facebook.com/share/r/1D9sH54qFY/. Instagram vẫn 0 bài dù toggle "On" — sửa giả thuyết cũ (không chỉ lỗi khi hẹn giờ).
- 08:4x content_make (2 sự kiện trùng, gộp 1): giao Content làm bài 15 "Giải thích khái niệm 3 mức" (Gemini, ví dụ "lãi suất kép") từ ý tưởng → kịch bản → dựng → đăng.
- Kết quả bài 15: YouTube hẹn 12/12 12:00 (youtube.com/shorts/yDb2g-UocGk); FB Reel hẹn 12:00 (Instagram không bật được khi hẹn giờ, đúng quy luật cũ); TikTok hẹn 12:00. calendar.md đã cập nhật "đã hẹn giờ".

## 2026-12-13
- 08:57 mkt_trend: Gemini Tasks free/VN (tự trả lời email) khớp khuôn KHÓ NÓI — ghi research.md + brief.md.
- 09:0x check_stats/mkt_report: bài 01 24,8% (tăng nhẹ), bài 04 8,5% (đổi tiêu đề không cứu được), bài 07 vẫn 0 xem >68h (API bình thường). SỬA LẠI kết luận cũ: bài 13-15 view cao nhưng % ở lại xem YT chỉ 4,8-6,6% (kém hơn cả bài 04) — do thuật toán đẩy rộng test, không phải hook tốt. Đã `send` báo anh.
- Sự cố: lock `tools/agent.py` chạy trùng 2 phiên PM 2 lần sáng nay (mkt_trend 08:57, check_stats/mkt_report 09:02) — không hỏng dữ liệu nhưng tốn gấp đôi token. Đã `send` báo anh, chờ duyệt sửa agent.py.
- 12:3x mkt_comments: 0 bình luận thật (YT/FB/TikTok, IG vẫn 0 bài). Sửa bug `upload.py comments()` đếm nhầm comment kênh tự đăng (ghim) là "chưa trả lời" → gây gate báo giả mỗi 12h; đã lọc theo `authorChannelId`, kiểm lại trả về rỗng đúng kỳ vọng.
- 14:3x: kiểm lại Reel FB bài 35 theo yêu cầu anh (nghi phiên trước bị cắt giữa chừng) — xác nhận THẬT đã có trên Scheduled 19:00 13/12, log cũ đúng, không tạo trùng. Content tối ưu: bài 07 Studio xác nhận không vi phạm/không hạn chế nhưng 0 view >70h (thuật toán không phân phối, hết cách sửa); bài 04 quyết định không dựng lại (Shorts đã đăng không đổi được file, view thấp không đáng công); nối link liên quan bài 35↔13; viết sẵn kịch bản bài 36 (nhắc nợ khách, Gemini).

## 11/12/2026 — sửa video dài 31 ít view (anh bảo)
- Nguyên nhân: kênh 2 sub, 75/76 view từ feed Shorts; không có cầu nối Shorts → video dài.
- Đã làm: playlist 'Mẹo AI dùng ngay' (PLVXVGu6Q68DI) gồm 31 + mọi Short; bình luận link bài 31 dưới Short 01–06 (chưa ghim — anh ghim tay); bản trùng bài 08 Vbn-bhdrN8A → private, giữ 0jS5AcRc8ds.
- Anh tự làm trong Studio: Video liên quan = bài 31 cho Short 01–06, màn hình kết thúc bài 31, ẩn livestream 2023.
- Video dài tuần 2: nội dung mới 8–10 phút (không gom lại Short), tiêu đề theo từ khoá tìm kiếm, Short mồi trước 1 ngày trỏ sang. Mỗi lần đăng Short mới: thêm vào playlist PLVXVGu6Q68DI.

## 2026-12-22
- 08:3x mkt_trend: giao Marketing kiểm 4 ứng viên trend.md (chưa kiểm) — tất cả loại: Gemini điều khiển Mac (không hợp đối tượng Windows/Chrome), ChatGPT điều khiển máy (không free VN), Claude Quick Write + dịch trực tiếp (xác nhận beta trên app Desktop/điện thoại riêng — không mở được trong tab Chrome để tự thử/quay). Tab Nghiên cứu Studio: không tín hiệu mới. Không ép thêm bài — đúng luật chất lượng. Đã ghi docs/research.md + brief.md.
- 09:49 mkt_trend (event lặp lại, không WebSearch/Studio lại): giao Marketing việc hẹp "giữ kho ý tưởng" — dùng 2 trend đã xác nhận free+VN sẵn trong brief (Copilot Think Deeper+Voice, Gemini nhớ hội thoại) thêm bài 50 (22/12 19:00) + bài 51 (22/12 21:30) vào calendar.md. Lịch 11→13 dòng "ý tưởng", đủ ngưỡng ≥12. Đã sửa xong, không cần bù thêm.
- 10:0x-10:5x content_make: bài 29 (luyện phỏng vấn) hoàn tất cả 3 nền tảng (FB Reel+IG đăng ngay, TikTok hẹn 24/12 19:00). Bài 50 (Copilot) BỊ CHẶN — bắt đăng nhập Microsoft thật, không còn chat khách; giống bài 40, để "ý tưởng" chờ anh. Lấp khung 19:00 bằng bài 51: tự thử Gemini free 2 lần độc lập xác nhận mẹo gốc "nói 1 lần nhớ mãi" SAI SỰ THẬT (không tự nhớ qua chat mới dù bật Bộ nhớ) — đổi hướng thật "xem & tự sửa Tóm tắt bộ nhớ trong Cài đặt", dựng + đăng xong: YouTube https://youtube.com/shorts/1s3_rHJQvUA (19:00), FB+IG hẹn 19:00, TikTok hẹn 25/12 19:00 (nhịp 22-24/12 đã đủ).
- Sự cố nội bộ: PM gửi SendMessage resume agent mặc định chạy nền rồi không chờ, nhận báo cáo giả "đã giao việc" (chỉ 4 tool call, không có file/note thật) — phải giao lại bằng Agent mới (run_in_background:false) mới làm thật. Bài học: resume qua SendMessage cũng cần chờ đồng bộ, không tin báo cáo thì tương lai ("sẽ làm") mà không có bằng chứng file/note.
- 17:16-17:56 content_make: bù TikTok bài 22 (hẹn 26/12 12:00) + bài 23 (hẹn 26/12 19:00, nhãn AI xác nhận qua find). Khung mới 23/12 07:00 lấp bằng bài 28 (lịch trình du lịch Đà Lạt theo ngân sách, tự thử thật ChatGPT free, theme giay): YouTube hẹn 23/12 07:00 https://youtube.com/shorts/nQokCXldJGU, FB hẹn cùng giờ (IG Off — bug cũ), TikTok chưa hẹn (23-26/12 đã đủ nhịp 2 bài/ngày, để lượt sau). Đã kiểm progress.md + calendar.md + file thật trước khi tin báo cáo.
- 21:18-21:48 content_make: bù xong TikTok bài 19 (27/12 12:00) + bài 28 (27/12 19:00). Khung mới 23/12 19:00 lấp bằng bài 24 (podcast tóm tắt tài liệu, Gemini Notebook, tự thử thật xác nhận có tiếng Việt, theme dem): YouTube hẹn 23/12 19:00 https://youtube.com/shorts/D7px14DeBiE, FB hẹn cùng giờ (IG Off — bug cũ), TikTok chưa hẹn (23-27/12 đã đủ nhịp, mở lại từ 28/12). Đã kiểm progress.md + calendar.md + file thật khớp báo cáo.
- Việc cần anh: không có (bài 50 Copilot vẫn chờ, không gấp — đã có bài 40 cùng loại chờ sẵn).

## 2026-12-21
- 13:1x mkt_trend: tra web lại (quá 24h từ 18/12), 3 tin mới (Claude Sheets+Whiteboards free 17-18/12, NotebookLM Data Tables, Claude Voice Mode nâng cấp). Thêm 2 ý tưởng calendar.md: bài 48 (21/12 21:30, Claude Sheets, nhóm Excel/bảng yếu nhất kênh), bài 49 (22/12 07:00, NotebookLM Data Tables, nhóm học tập mạnh nhất). Content cần tự thử 2 mẹo này qua Chrome trước khi viết kịch bản.
- 13:2x mkt_report: đọc lại số liệu 4 nền tảng, vẫn CHƯA CÓ BÀI THẮNG. "Đề tài hút view" (view cao, ở lại xem <40%) mở rộng 3→6 bài: thêm 41 (603v, 4,3%), 42 (656v, 5,0%), 44 (544v, 6,0%) — nghi sóng đẩy thuật toán, không do đề tài. Đáng theo dõi: bài 45 169v/25,4% ở lại xem (mới 1h, chưa kết luận). TikTok vẫn 0 view toàn bộ 8 bài. Không sửa calendar.md (không có bài thắng đủ điều kiện).
- 13:28 mkt_comments: kiểm lại bình luận 4 nền tảng (lần trước 19/12), dù bài 41/42/44/45 đã lên view trăm — vẫn 0 bình luận khán giả thật. Xác nhận vấn đề là hook/giữ chân, không phải thiếu nội dung. Cập nhật brief.md.
- 13:3x-13:5x content_make: bài 48 (Claude Sheets, tự thử thật) xong — YouTube https://youtube.com/shorts/xlz6fVRWqXI hẹn 21:30, FB hẹn 21:30 (IG lại bị tắt — bug cũ), TikTok hoãn đúng nhịp 2 bài/ngày (đã dùng hết). Sự cố nội bộ: PM vô tình giao trùng 2 phiên Content cho bài 48 — không ai đăng chồng, đã sửa quy trình (chờ notification thay vì kiểm file sớm).
- 18:3x-19:0x content_make: bài 49 (NotebookLM Data Tables, tự thử thật, hook đổi hướng tránh khuôn 16/17/18/41/42/44) xong cả 3 nền tảng — YouTube https://youtube.com/shorts/RFp5DHMLMww hẹn 22/12 07:00, FB hẹn 22/12 07:00 (IG bị tắt — bug cũ), TikTok hẹn 23/12 19:00 (Content tự phát hiện bài 46 đã chiếm sẵn khung 22/12 12:00, dời để không vượt 2 bài/ngày — đúng luật). Bù xong TikTok bài 48: hẹn 22/12 07:00. 22/12 TikTok = bài 48+46 (2 bài, đủ nhịp); 23/12 = bài 47+49 (2 bài, đủ nhịp).
- 19:0x content_optimize: brief không có bài cũ nào đủ điều kiện sửa tiêu đề/mô tả → không sửa video nào. Viết sẵn kịch bản bài 29 (luyện phỏng vấn, tự thử thật trên Gemini, theme giay) — `content/scripts/29-luyen-phong-van.md`, calendar.md → "kịch bản xong". Còn dở: chưa dựng.

- 24/12 10:23 content_make: giao Content soạn bài 55 ("1 mẫu → 5 bài luyện") + 26 (cuối năm) vào dây chuyền, cả 2 ĐẠT soát kịch bản, đang chạy nền.

- 24/12 19:5x (phiên với anh): gửi phản hồi TikTok về 0 view, TikTok báo "Cảm ơn bạn đã phản hồi!" (không để email). Kiểm: gần 30 bài công khai đều 0 view, 0 lượt xem hồ sơ 16–22/12, Studio không có thông báo vi phạm; khách chưa đăng nhập mở được kênh, phát được bài thiệp Noel. Không gửi lại.
- 24/12 19:5x (phiên với anh): anh đồng ý, đã gửi lại phản hồi TikTok lần 2 có kèm email của anh, TikTok báo đã nhận. Trả lời (nếu có) sẽ vào Gmail của anh. Không gửi thêm.
- 24/12 21:2x PM: xử lý 2 sự kiện pipe_posted (bài 57, bài 59) — giao Content hẹn Reel FB cùng giờ YouTube + TikTok (28/12 07:00, 30/12 07:00 đã kín nên bài 57 TikTok→31/12 07:00, bài 59 TikTok→01/01/2027 07:00, đúng luật ≥3h/≤2 bài ngày). Kiểm thật calendar.md dòng 69, 71 khớp. Ghi nhận: dây chuyền đang tự chạy liên tục bài 58, 60-71; bài 58 nghiệm thu chưa đạt (phụ đề đè chữ cảnh ket-qua) — để lượt sau xử lý.

- 25/12 15:1x PM: xong FB+TikTok 7 bài 75,76,78,79,80,81,83 (xác nhận thật qua calendar.md), bài 77 xong qua pipeline (đổi theme sửa lỗi mất dấu). Phát hiện + sửa lỗi dựng thật bài 82: make_video.py load_replies() xoá nhầm dấu "*" phép nhân (regex cũ xoá mọi dấu *); đổi thành chỉ xoá **/#/backtick. Phát hiện thêm bug render.py: sửa code dựng không làm đổi mtime kịch bản nên bị coi "đã dựng", dùng lại video cache lỗi — đã touch kịch bản để ép dựng lại thật, đang chạy.
- 25/12 16:0x PM: bài 83 trong hộp thư là sự kiện cũ (đã xong từ vòng trước), bỏ qua. Bài 77: Content xong FB (03/01 12:00) + TikTok (13/01 07:00). Bài 82: lỗi dấu "*" lượt trước đã sửa đúng — pipeline XONG, lên YouTube (.../M4BTD0LNMpM); Content xong FB (04/01 19:00) + TikTok (13/01 12:00). Lịch hết ý tưởng sau bài 83 → Marketing thêm 8 ý mới (bài 84-89,91,92, nhân khuôn thắng 41 + 16/52). Hàng đợi TikTok hiện kín tới 13/01/2027 12:00.
- 25/12 16:1x PM: sự kiện pipe_posted bài 82 trong hộp thư là bản cũ (calendar.md xác nhận đã xong 3 nền tảng từ vòng trước) — bỏ qua. content_optimize: brief.md không có bài cũ nào cần sửa tiêu đề/mô tả (chỉ đề xuất đổi hook bài sau) → giao Content viết trọn 8 bài 84-92; cả 8 đã dựng xong + hẹn giờ YouTube thật (xác nhận qua calendar.md, link kèm theo). Content tự sửa 3 lỗi phát hiện khi thử câu lệnh (bài 84 tổng sai + ghi nhầm tên model, bài 86 markdown che bong bóng, bài 88 AI trả lời sai phong tục vùng miền → thu hẹp câu hỏi). Còn thiếu FB+TikTok cho 84-92, chờ `pipe_posted` lượt sau. Lịch lại hết ý tưởng sau bài 92.
- 26/12 09:1x PM: xong bảng FB+TikTok còn thiếu của 84-92 (88 TT hẹn 15/01 07:00, 89 FB 06/01 12:00, 91 FB 06/01 19:00 + TT 15/01 12:00, 92 FB 06/01 21:30) — xác nhận thật qua calendar.md. 2 pipe_fix (84,86) trong hộp thư là bản cũ, bỏ qua. Marketing xong Xu hướng tuần: thêm bài 93 (NotebookLM Tổng quan bằng video) + 94 (trào lưu ảnh linh vật) vào calendar.md, cập nhật research.md + brief.md. Ghi nhận ngoài luồng: 1 phiên khác đang hỏi anh về xoá bản Reel cũ (affiliate) của bài 85 — không động vào.
- 26/12 14:5x PM: xử lý pipe_posted bài 94 — giao Content hẹn Reel FB (07/01 12:00) + TikTok (16/01 12:00, nối sau bài 93 đúng nhịp ≥3h/2 bài-ngày). Xác nhận thật qua calendar.md dòng 105 + TikTok Studio/Content Library. Bài 93+94 nay đã xong cả 3 nền tảng. Còn dở: bài 95,96 vẫn "ý tưởng".
- 26/12 18:4x PM: 2 sự kiện. pipe_fix bài 95 hoá ra là sự kiện CŨ (PM đã tự sửa + add lại ở vòng 18:46 trước đó) — kiểm `pipeline.py status 95` thật: "đang chạy · dựng video", không kẹt → bỏ qua. pipe_posted bài 96: giao Content hẹn Reel FB (07/01/2027 21:30, xác nhận qua Content Library) + TikTok (17/01/2027 07:00, nối sau bài 94 đúng nhịp ≥3h/2 bài-ngày) — xác nhận thật qua calendar.md dòng 96. Ngoài lề: pipeline tự chạy xong bài 97 (0 token), đã hẹn giờ YouTube 08/01 07:00.
- 26/12 19:2x PM: 2 sự kiện bài 95. pipe_fix là sự kiện CŨ (đã tự sửa 19:14: upload.py đổi dấu < > thành [ ] trong mô tả, đăng lại thành công) — bỏ qua. pipe_posted: giao Content hẹn Reel FB (07/01/2027 19:00, cùng giờ YouTube) + TikTok (18/01/2027 07:00, hàng đợi 17/01 đã đủ 2 bài 96+97 nên dời ngày kế) — xác nhận thật qua calendar.md dòng 106 + Content Library/TikTok Studio. Bài 95 xong đủ 3 nền tảng.
- 26/12 20:0x PM: content_make — lịch rà thấy ý tưởng còn 98,99,100 (đủ đề tài từ brief 26/12 lượt 2) → giao Content viết kịch bản bài 98 (NotebookLM flashcard) + 99 (Nano Banana tách nền ảnh sản phẩm), cả 2 pipeline.py add ĐẠT soát kịch bản, xác nhận thật qua calendar.md dòng 109-110 + pipeline status (98 đang dựng video, 99 chờ chạy). Bài 100 để lượt sau.
- 26/12 20:1x-20:3x PM: sự kiện pipe_posted bài 98 (hẹn YouTube 08/01 12:00). Giao Content hẹn Reel FB (08/01/2027 12:00) + TikTok (18/01/2027 12:00, nối sau bài 95 đúng nhịp ≥3h/2 bài-ngày, tự kiểm Studio thật). Trong lúc xử lý, dây chuyền tự chạy xong bài 99 (hẹn YouTube 08/01 19:00) — xử lý luôn cùng lượt: Content hẹn Reel FB (08/01/2027 19:00) + TikTok (19/01/2027 07:00, 18/01 đã đủ 2 bài 95+98). Cả 2 bài xác nhận thật qua calendar.md dòng 109-110. Bài 98+99 xong đủ 3 nền tảng. Còn dở: bài 100 vẫn "ý tưởng".
- 27/12 00:2x PM: content_make xong bài 100 (kịch bản + pipeline.py add ĐẠT, hẹn YouTube 08/01 21:30). Sự kiện pipe_posted bài 100: giao Content hẹn Reel FB (08/01/2027 21:30, IG Off — bug cũ) + TikTok (19/01/2027 10:00, nối sau bài 99 đúng nhịp ≥3h/2 bài-ngày, xác nhận thật qua Studio). Xác nhận thật qua calendar.md dòng 111. Bài 100 xong đủ 3 nền tảng. Còn dở: lịch 'ý tưởng' = 0, lượt sau PM/Marketing phải thêm ý mới ≥101.

## 2026-12-27
- 01:3x PM: content_make bai 101, 102 — giao Content soan kich ban style anim, ca 2 pipeline.py add DAT (xac nhan that qua pipeline.py status + calendar.md): 101 dang dung video, 102 cho chay thu cau lenh. Lich y tuong lai ve 0, luot sau can Marketing them y moi >=103.
- 03:0x PM: content_make bai 103,104 - Content tu kiem Gemini Live qua gemini.google.com (Chrome): web chi co STT, khong co che do Live/camera -> khong kiem chung duoc, dung dung theo luat, KHONG viet kich ban. Lich 0 dong y tuong san sang. Da hen mkt_trend 1h + bao anh tu thu Gemini Live bang dien thoai that.
- 03:3x PM: mkt_trend - giao Marketing tim y thay the cho bai 103,104 (Gemini Live bi huy). Doi sang Google Tim kiem 'Che do AI' (103 cau hoi dai, 104 so sanh mua sam), da kiem that qua Chrome (google.com VN, free, khong doi nang cap). Sua calendar.md dong 114-115 + brief.md. Lich 103/104 san sang viet kich ban, luot sau giao Content.
- 09:1x PM: content_make bai 103,104 - Content viet kich ban, pipeline.py add ca 2 DAT, day chuyen tu dung xong va hen gio YouTube: bai 103 09/01 19:00 (shorts/EQnIwGiFYIE), bai 104 09/01 21:30 (shorts/OHbvzU-csnY, tu chay xong trong luc PM dang xu ly bai 103).
- 09:3x PM: pipe_posted bai 103+104 - giao Content hen Reel FB+IG cung gio YouTube ca 2 bai, xac nhan that qua Content Library > Scheduled (FB thanh cong, IG Off - bug cu). TikTok CA 2 bai BI CHAN: hang doi tiktokstudio kin MAX 30 bai len lich, da xac nhan that qua find()/network, huy draft an toan, khong dang "Bay gio". Calendar.md dong 114-115 da cap nhat. Hen timer check_stats 28/12 09:46 kiem lai hang doi.
- 13:15 Anh bam DUNG agent. 27/12 chieu: anh quyet DONG KENH (47 bai, 7.441 view, 36 like, 0 binh luan, 6 sub/19 ngay) - khong lam bai moi, Task Scheduler da tat, chi bat lai khi anh bao.

## 2026-12-29
- 13:58 Anh bam BAT LAI agent + tu bam "chay ngay" mkt_trend. Kenh van o trang thai DONG (chua co lenh mo lai ro rang) - PM xu ly 2 viec ton, KHONG mo lai san xuat.
- 13:58-14:0x mkt_trend: giao Marketing nghien cuu xu huong (chi research, khong viet kich ban/pipeline). Ca 3 ung vien trend.md deu loai (Gemini Mac-only da loai 3 lan truoc; Gemini CarPlay gan phan cung khong tu kiem qua Chrome duoc; "3 app AI mien phi" qua chung chung). Khong them dong y tuong vao calendar.md, chi cap nhat docs/research.md + brief.md.
- 14:0x-14:1x check_stats: giao Content kiem hang doi TikTok (timer hen tu 27/12 cho bai 103+104). Hang doi da voi, het bao MAX 30. Hen TikTok THANH CONG ca 2 bai dung gio YouTube/FB (103: 09/01 19:00, 104: 09/01 21:30), nhan AI xac nhan bat qua find(), xac nhan that qua tiktokstudio/content?tab=scheduled. calendar.md dong 114-115 cap nhat du 3 nen tang - bai 103/104 het viec do.
- Viec can anh: khong co. Kenh van DONG - lan sau neu co content_make/mkt_trend lai doi them y tuong, PM se tiep tuc giu nguyen khong lam bai moi cho toi khi anh noi ro "mo lai" hoac giao thang 1 bai cu the.
- 14:2x mkt_report: so lieu da gom san 0 token (docs/scout/report.md + brief.md, script 14:22). THANG (like+binh luan): bai 53 (509v), 16 (673v), 41 (607v). 16/41 da co loat (bai 52,27,95,96). Bai 53 CHUA co loat nhung KHONG them - kenh dang DONG, chan cao hon luat "thang-lam-loat". Ghi vao tasks.md + board.md de lam ngay khi mo lai.

## 2027-01-01
- 11:54 mkt_trend: PM tu WebSearch (tim xu huong gio la viec cua Claude, khong giao Marketing). Loai Gemini Ask Maps+Ask Music (phai chuyen tay 2 app di dong, khong demo web duoc) va Gemini Student Offer (het han nhan 31/12/2026). Them 3 dong y tuong vao calendar.md: bai 105+106 (Gemini Canvas - infographic & slide that, free moi goi) va bai 107 (AI Hay - app Viet, 8 luot free chua dang nhap), khung 10/01 07:00/12:00/19:00. Cap nhat research.md + brief.md, chay scout.py trend-done.
- 12:00-12:07 content_make: giao Content viet kich ban bai 105, 106 (uu tien TREND 01/01, bo qua loat kho noi 37-39 tam dung va bai 34 cho so lieu). Content tu thu Gemini Canvas THAT qua Chrome (infographic + xuat file Google Slides that), viet content/scripts/105-*.md + 106-*.md, pipeline.py add ca 2 tra ma 0 (DAT) - da vao hang cho day chuyen (status: 105 dang chay thu cau lenh, 106 cho chay). Khong can lam gi them.

## 2027-01-02
- 07:57 Phien truoc (mkt_report) bi ngat giua chung (tat may/treo) - noi lai phien b81a0583. mkt_report: bai 53 (THANG, 4 like/508v) van la THANG duy nhat chua co loat tiep - 16 va 41 da du (bai 95,96). Them bai 108-111 vao calendar.md (05-08/01 16:00, khuon "cau hoi doi that - dap an cu the theo Bo luat Lao dong VN", moi ngay 1 bai, ghi "thang: bai 53"). Chay scout.py checked 53 (sua loi go nham "checked 4" truoc do - khong anh huong vi trung gia tri cu cua bai 04). Cap nhat brief.md muc Bai thang + board.md.
- Viec con lai: Content viet kich ban 107 (AI Hay) va 108-111 (tu thu luat lao dong that qua Chrome, khong bia DAP) roi pipeline.py add. TikTok 105/106 cho kiem lai hang doi.
- 09:0x auth_problem: token YouTube API hong lai (RefreshError) - bao anh, hen timer 4h (13:10) kiem lai, khong tu dang nhap. Khong chan viec vi 108/109 da hen xong truoc do. Tranh thu giao Content viet kich ban 110 (het thu viec) + 111 (cong ty pha san - sua dung thanh Dieu 46 tro cap thoi viec + Dieu 54 Luat Pha san, lich cu ghi nham Dieu 47), ca 2 pipeline.py add DAT, dang trong hang doi.
- 09:13 pipe_fix bai 110: token YouTube van hong - dang qua Chrome Studio, nen video bang tools/fb_video.py (gioi han bridge <10MB, file goc giu nguyen). Hen gio 07/01 16:00: youtube.com/shorts/8cOIMH_C7kw. Chua hen FB/TikTok cho 110. Bai 111 van chay trong day chuyen (nghiem thu).
- 09:26 mkt_trend+pipe_fix+pipe_posted: bai 111 dang qua Chrome (het hen 08/01 16:00), FB hen dung gio ca 110+111, TikTok bo qua (hang doi kin). Marketing them bai 112-114 (TREND thue/Tet dau nam, 10/01).
- 09:41 mkt_report + pipe_posted(111): ca 2 su kien la BAN CU da xu ly o vong 09:26 - kiem that report_at/calendar.md trung khop, khong lam lai, khong giao team.
- 13:0x auth_problem+mkt_trend: token van hong (DUNG, chua login lai). PM tu WebSearch them bai 115-117 (10/01 21:30, 11/01 07:00/12:00 - di lam Tet luong 400%/490%, thuong Tet chiu thue, li xi KHONG chiu thue - khuon bai 53). scout.py trend-done.
- 16:1x content_make: phien truoc (9fc467c7, bat dau 14:31) het 60 phut giua chung - da viet xong kich ban 112+113 nhung chua pipeline.py add. Kiem lai, sua loi hook DOC qua 2 giay (haiku soat bao) o ca 2 bai, add lai - ca 2 DAT, dang trong day chuyen. Bai 114-117 van la y tuong, chua viet kich ban.
- 16:3x pipe_fix x2 (112, 113): ket dang YouTube vi token van hong - Content dang qua Chrome Studio thanh cong, hen dung lich 10/01 07:00 (shorts/DeQP6jxBLyw) va 12:00 (shorts/OK6uZa1rGTs), FB hen cung gio. TikTok bo qua (hang doi kin toi 20/01). Da bao anh lai ve token (sent.md).
