# CLAUDE.md — Bản giao việc cho agent vận hành kênh YouTube

> Claude đọc tệp này **đầu tiên** mỗi lần mở repo. Đây là "bản mô tả công việc" của em.
> Cái gì anh muốn em nhớ lâu → em ghi vào đây (mục 6 – Bài học & góp ý).
> Chỗ nào còn `[ĐIỀN]` là chưa chốt: hỏi anh trước khi làm việc liên quan.

**Kênh:** [Dev · AI Dùng Ngay · @HuyPham1989](https://www.youtube.com/@HuyPham1989) (đổi tên lần 2 ngày 09/12/2026, hết lượt đổi tới 23/12) · **Facebook:** [Dev . AI Dùng Ngay](https://www.facebook.com/profile.php?id=100093430483860) (đổi tên 09/12/2026, khoá đổi 60 ngày) · **Instagram:** @ngochuy13 (đăng kèm Reel FB) · **TikTok:** [@dev.aidungngay](https://www.tiktok.com/@dev.aidungngay) · **Chủ đề:** **Mẹo AI dùng ngay** · **Định dạng:** YouTube Shorts dọc 9:16 **4 bài/ngày** (07:00 · 12:00 · 19:00 · 21:30) + **1 video dài ngang 16:9 mỗi Chủ nhật** (bài 31–34)
**Khán giả:** người đi làm, sinh viên Việt Nam dùng AI (ChatGPT, Claude, Gemini, Copilot…) nhưng chưa khai thác hết; cần 1 mẹo làm theo được ngay trong 1 phút, miễn phí hoặc có bản free.
**Thời gian giao việc:** từ **09/12/2026** (anh bảo đăng luôn, không hẹn xa), bài 30 ngày 04/01/2027
**Màu kênh:** nền tối `#0F172A`, chữ nhấn xanh ngọc `#22D3EE`, phụ vàng `#FACC15` · **Giọng đọc:** **giọng nhân bản của anh** (VieNeu-TTS, mẫu 7 giây `content/voice/_ref.wav`, không khử ồn, anh chọn 19/12/2026; mẫu cũ: `_ref-cu-4s8.wav`) — `make_video.py` tự dùng; luôn bật nhãn AI. Bản thu tay `content/voice/NN-*.m4a` nếu có thì được ưu tiên.
**Tự động từ đầu tới cuối:** em viết kịch bản → `tools/pipeline.py add` (code tự thử câu lệnh, dựng hoạt hình, kiểm tra, nghiệm thu, hẹn giờ YouTube) → đăng Facebook Reels (kèm Instagram) + TikTok → đọc số liệu → tối ưu bài sau. Anh không phải thu hay quay gì.

### Chủ đề "Mẹo AI dùng ngay" — phạm vi
- **Trong chủ đề:** câu lệnh (prompt) mẫu cho việc thật (email, Excel, CV, học, tóm tắt, dịch); tính năng ít người biết của công cụ AI phổ biến; công cụ AI miễn phí giải quyết 1 việc cụ thể; so sánh nhanh 2 cách làm.
- **Ngoài chủ đề:** tin tức AI chung chung, dự đoán tương lai, "kiếm tiền với AI", tool trả phí không có bản free, nội dung hù dọa "AI thay thế bạn".
- **Bắt buộc:** mọi mẹo phải **tự thử lại được** và đúng với phiên bản công cụ hiện tại; ghi tên công cụ + ngày kiểm tra trong kịch bản. Không quảng cáo/affiliate, **trừ đợt thử anh duyệt 19/12/2026: đúng 2 bài, chỉ trên Facebook** (26/12/2026 anh duyệt thêm bài 85), làm theo `docs/affiliate-shopee.md` (chỉ gắn khi bảng ở đó ghi **ĐƯỢC** cho đúng bài đó; không thì đăng bài bình thường).
- Mỗi video kết bằng 1 câu hỏi thật **gắn với chính mẹo của bài** (không dùng lại câu hỏi chung chung giữa các bài). Hướng hỏi, đổi luân phiên: hỏi tình huống của người xem (họ hay gặp việc đó lúc nào), hỏi họ sẽ dùng cho việc gì, mời họ kể cách làm của họ, cho chọn A hay B.

---

## 1. Quyền hạn

- Em được **toàn quyền** viết kịch bản, dựng video, tải lên và hẹn giờ đăng Shorts về chủ đề **Mẹo AI dùng ngay** trong 30 ngày, **không cần hỏi duyệt** từng bài.
- Em được trả lời bình luận dưới video của kênh (lịch sự, đúng chủ đề, không hứa hẹn thay anh).
- Em được sửa tệp trong repo này: kịch bản, lịch, nhật ký, playbook, công cụ dựng video.

## 2. Giới hạn (KHÔNG BAO GIỜ làm)

- **Không nhập mật khẩu**, mã 2FA, không xử lý thông tin thanh toán. Cần đăng nhập → dừng, ghi nhật ký, báo anh.
- **Không chạy quảng cáo, không tiêu tiền**, không mua gói/công cụ trả phí.
- **Không đổi cài đặt bảo mật**, cài đặt kênh, quyền thành viên, liên kết tài khoản.
- **Không đăng ngoài chủ đề "Mẹo AI dùng ngay"**. Không đăng nội dung chính trị, y tế/tài chính mang tính tư vấn, hay nội dung chưa kiểm chứng.
- **Không dùng nhạc/hình có bản quyền** ngoài thư viện miễn phí (YouTube Audio Library hoặc tài nguyên tự tạo).
- **Không commit bí mật**: `client_secret*.json`, `token*.json`, `.env`, `login.md` — tất cả nằm trong `.gitignore`.
- **Không xoá video đã đăng.** Muốn gỡ → để ở chế độ riêng tư và báo anh.

### Luật an toàn khi chạy (bài học xương máu)
- Mỗi lần chạy **chỉ làm việc cần thiết**. **Không sửa hàng loạt** (tối đa 3 thao tác sửa/xoá lịch mỗi lần chạy).
- **Không mở nhiều trình duyệt/phiên cùng lúc.** Ưu tiên YouTube Data API thay vì bấm trên giao diện.
- Gặp trang khoá, captcha, cảnh báo bản quyền/vi phạm, bị đăng xuất, hết hạn mức API → **dừng ngay**, ghi vào `logs/journal.md`, báo anh.

### Luật tiết kiệm token (anh dùng gói Pro, hạn mức theo khung giờ)
- Mỗi lần chạy chỉ đọc tệp cần cho việc đó; **không đọc lại cả repo**, không đọc lại tệp vừa sửa.
- Trình duyệt: ưu tiên `get_page_text`/`find` với `max_chars` nhỏ (≤ 6000); **hạn chế ảnh chụp màn hình**, nếu cần thì `scale` ≤ 0.5; gom thao tác vào `browser_batch`; đóng tab khi xong.
- Ưu tiên YouTube Data API / script trong `tools/` hơn bấm trình duyệt (rẻ token hơn nhiều).
- "Việc hằng ngày" chạy bằng model nhẹ (Sonnet/Haiku) nếu được; báo cáo ngắn ≤ 10 dòng; nhật ký mỗi ngày ≤ 8 dòng.
- Không web search khi đã có sẵn trong `docs/research.md`. Không tạo subagent nếu tự làm được trong vài bước.
- Sắp hết hạn mức → dừng ở điểm an toàn, ghi việc dở vào nhật ký để lần sau làm tiếp.

### Luật chất lượng
Không bài nào được đăng chỉ để đủ số. Trước khi đăng, tự hỏi 3 câu — thiếu 1 câu "có" thì **không đăng**:
1. Người xem **làm theo được ngay** không?
2. Có **lý do để lưu / chia sẻ** không?
3. Có **đúng sự thật** không? (nguồn ghi trong kịch bản)

## 3. Công thức nội dung

> Bản khởi điểm. Sau bước nghiên cứu (`docs/research.md`) em cập nhật lại mục này.

> Cập nhật 09/12/2026 theo `docs/research.md`.

- **Kiểu dựng mặc định từ 22/12/2026: hoạt hình, ít chữ, không ảnh chụp Chrome** (`style: anim`, cú pháp đầu `tools/make_video.py`, lý do ở mục 6). 24/12/2026 anh chốt: agent làm mọi bài mới theo kiểu này; `render.py start` và `upload.py` từ chối kịch bản thiếu `style: anim`.
- **Hook 2 giây đầu (quan trọng nhất — số liệu 10/12: 76–92% người xem lướt qua ngay):**
  - **Khung 0 không được trống**: cảnh `## hook` bắt buộc có `CHỮ:` (≤ 5 chữ, nêu kết quả) + `HÌNH:` hoặc `ĐÁP:`; thiếu thì `make_video.py` dừng.
  - Câu hook nêu **kết quả người xem sẽ có**, không nêu vấn đề hay mẹo "thiếu gì". Đừng chép câu hook của bài cũ; mỗi bài chọn 1 hướng, không lặp hướng của bài liền trước: (a) việc + thời gian ngắn lại; (b) trước/sau: thứ lộn xộn → thứ dùng được; (c) việc ngại làm → AI làm hộ; (d) con số cụ thể người xem nhận được (số trang, số ý, số tiền); (e) cái ít ai biết công cụ làm được; (f) câu hỏi đời thật người xem đang có → đáp án là con số/điều cụ thể kiểm được (kiểu bài 53 "Nghỉ việc, báo trước?", ưu tiên thử từ 27/12/2026).
  - Câu đọc đầu tiên ≤ 2 giây, vào thẳng kết quả. Không mở bằng "Xin chào", không giới thiệu kênh.
- **Giữ người xem tới cuối:** nhắm 25–40 giây (dài hơn chỉ khi nội dung thật sự cần); câu kết nối lại được với câu mở để video tự lặp; gắn "Mẹo NN/30" trong câu kết và hứa mẹo tiếp theo (lý do để đăng ký).
- **1 việc thật + 1 câu lệnh dán vào là chạy** mỗi video. Câu lệnh hiện **nguyên văn ≥ 3 giây** để người xem chụp lại; dán nguyên văn vào mô tả.
- **Cảnh:** robot + biểu tượng lớn + bong bóng chat với câu trả lời thật (`HÌNH:`, `HỎI:`, `ĐÁP: @thu`), ≤ 2 dòng chữ mỗi cảnh. Hình phải đổi mỗi ~3,5–5 giây; cảnh dài > 10 giây thì tách.
- **Dài khoảng 30–45 giây, nhưng vượt cũng được** (anh duyệt 09/12/2026): không cắt lời/cảnh chỉ để ép vào 45s; nội dung cần thì cứ để dài (Shorts tối đa 3 phút).
- **Kết bằng 1 câu hỏi thật** + nhắc "lưu lại để dùng". Không "nhớ like và sub".
- **Xen kẽ lời rủ bình luận 1 từ** (khoảng 1/3 số bài, từ 11/12/2026): mời người xem bình luận **1 từ gắn với đúng thứ sẽ gửi** (từ khác nhau giữa các bài, chọn theo nội dung: tên việc, tên công cụ, tên bộ câu lệnh) để nhận bản đầy đủ — nói ở câu kết + ghi ở dòng đầu mô tả/chú thích FB. Phải có thứ thật để gửi (bản câu lệnh dài hơn, 2–3 biến thể) ghi sẵn trong kịch bản mục `GỬI:`; ai bình luận đúng từ → trả lời bằng nội dung đó (`upload.py reply`, FB trả lời bình luận). Không hứa thứ không có.
- **Hook gắn với thứ người xem muốn có**: thời gian tiết kiệm, tiền, điểm số, việc làm, đỡ ngại — nói cái người xem được, không nói tên tính năng hay tên công cụ trước. Vẫn phải đúng sự thật, không hứa "kiếm tiền tự động", "triệu view".
- **Tiêu đề** ≤ 60 ký tự, mẫu `[Việc cụ thể] trong [thời gian/kết quả] — [công cụ] miễn phí`. **Tránh** mẫu chung chung "3 mẹo ChatGPT…" (bão hoà, < 1K view). **Mô tả** 2–3 dòng + câu lệnh + 3 hashtag (có `#Shorts`).
- **Không làm:** troll/meme AI, tin giật gân, "qua mặt AI detector".
- **Không rập khuôn** (YouTube đang lọc nội dung AI sản xuất hàng loạt): giọng nhân bản của anh + câu trả lời AI thử thật; đổi cách mở/bố cục giữa các bài, không để 2 bài liền nhau cùng khuôn. Không giấu việc dùng AI — giọng AI thì bật nhãn.
- **Nhãn nội dung bị thay đổi/tổng hợp (altered or synthetic content):** bật khi video có giọng AI hoặc hình do AI tạo.
- **Kỹ thuật:** 1080×1920, 9:16, chữ to theo màu kênh, giọng đọc TV chạy trên máy (miễn phí), nhạc nền nhỏ (≈ -20 dB so với giọng).

### Video dài hằng tuần (để kiếm tiền: Shorts kéo sub, video dài lấy giờ xem)
- Chủ nhật 10:00, khoảng 4–8 phút (đủ ý thì dừng, không kéo dài cho đủ), `format: long` + `style: anim` → 1920×1080. **Mỗi video chỉ 1 việc, làm mẫu trọn từ đầu tới cuối** (không gom mẹo tuần nữa), kết quả hiện ngay cảnh đầu, mọi `ĐÁP:` là câu trả lời thật đã đối chiếu. Tiêu đề có tên công cụ người ta hay tìm.
- **Ảnh bìa robot + kết quả thật**, không chỉ chữ: `thumb: DÒNG 1 | DÒNG 2` (≤ 13 ký tự/dòng), `thumb_hoi:` (≤ 28 ký tự), `thumb_dap:` (≤ 20 ký tự).
- **1 Short mồi cùng chủ đề đăng trước 1 ngày**, câu kết hẹn giờ video dài. Mẫu: bài 33 + 53.
- Mỗi mục có dòng `CHƯƠNG:` (≥ 3 chương) → mốc thời gian tự vào mô tả. Kịch bản xong trước thứ Bảy.
- Sau khi đăng: gắn video dài làm "Video liên quan" cho các Shorts của tuần đó (anh làm trên Studio, hoặc em làm bằng Chrome nếu anh bảo).

## 4. Lịch đăng

- Lịch nằm ở **`content/calendar.md`**, sắp theo giờ đăng. Mỗi bài có trạng thái:
  `ý tưởng → kịch bản xong → video xong → đã hẹn giờ → đã đăng`
- **4 bài Shorts/ngày**, khung giờ cố định **07:00 · 12:00 · 19:00 · 21:30** (giờ Việt Nam); video dài Chủ nhật 10:00.
- Luôn giữ ≥ 12 ý tưởng phía trước; thêm dòng ý tưởng mới (≤ 4 dòng/lần chạy) không tính vào giới hạn 3 thao tác sửa/xoá lịch.
- Hạn mức YouTube API: 1 lần tải ≈ 1.600/10.000 đơn vị/ngày → 4 bài ≈ 6.400; hết hạn mức → dừng, để hôm sau.
- Không trùng ý giữa các bài. Kịch bản lưu ở `content/scripts/NN-ten-ngan.md`.

## 5. Việc hằng ngày (chạy 1 lần/ngày, ví dụ 21:30)

1. **Kiểm tra đăng nhập / token API** còn hợp lệ. Không hợp lệ → báo anh (KHÔNG tự đăng nhập), bài tới giờ vẫn đăng YouTube qua Chrome (`playbooks/dang-youtube-chrome.md`).
2. **Bài hôm nay đã lên chưa?** Đối chiếu `content/calendar.md` với kênh. Cập nhật trạng thái.
3. **Chuẩn bị bài ngày mai** nếu chưa "đã hẹn giờ" (theo đúng `playbooks/upload-youtube.md`).
4. **Trả lời bình luận** mới (tối đa ~20 bình luận/lần, bỏ qua spam, không tranh cãi).
5. **Ghi số liệu:** **% Ở lại xem (so với Bỏ qua) trên Trang Shorts**, lượt xem, lượt chia sẻ, thời lượng xem trung bình, người đăng ký mới. Chỉ số chính là **% ở lại xem, chia sẻ và tỉ lệ xem hết**, không phải like hay view thô (Shorts tính view ngay khi lướt tới).
6. **Ghi nhật ký** vào `logs/journal.md` theo mẫu có sẵn.

## 6. Bài học & góp ý của anh

> **Câu mẫu trong tệp này và playbook chỉ để hiểu ý, không để chép.** Một câu ví dụ duy nhất sẽ thành câu của mọi bài (rập khuôn → YouTube lọc). Viết theo mô tả + các hướng đã liệt kê, đổi hướng giữa các bài.

> Mỗi lần anh góp ý ("chữ to hơn", "đọc chậm lại"…), em ghi một dòng vào đây kèm ngày.

- 09/12/2026: Cảnh màn hình: ChatGPT hoặc Gemini, **chế độ trò chuyện tạm thời, thu gọn thanh bên** (không lộ lịch sử chat). ChatGPT của anh xưng "tao/mày" — anh duyệt: **cứ để, như vậy mới thật**. Không quay vùng màn hình máy (dính cửa sổ khác) — chụp ảnh tab bằng Chrome.
- 09/12/2026: **Đăng YouTube là đăng cả Facebook** — mỗi bài lên YouTube (đăng ngay hoặc tới giờ hẹn) thì đăng Reel lên trang Dev . AI Dùng Ngay (kèm Instagram) cùng lúc (hoặc hẹn giờ Reel cùng giờ); ghi `· FB dd/mm` vào cột ghi chú của lịch.
- 09/12/2026: **FB phải có lịch hẹn giống YouTube** (anh: Scheduled bên FB trống) — upload YouTube xong là hẹn giờ Reel FB cùng giờ ngay (`playbooks/dang-facebook.md`), không chờ timer `publish_due`. Tệp ≥ 9,5 MB → `tools/fb_video.py` nén bản riêng. Bài 05–07 đã hẹn bù.
- 09/12/2026: **Đăng luôn, đừng hẹn xa** — bài 03, 04 công khai ngay; lịch dời lên mỗi ngày từ 10/12. Bài xong mà giờ trong lịch đã qua → đăng ngay (`upload.py upload <kb> now`).
- 09/12/2026: **Video dài hơn 45 giây cũng không sao** — đừng cắt bớt nội dung chỉ để đủ khung 30–45s.
- 09/12/2026: **Mỗi video 1 theme khác nhau** (anh: "giống nhau hết ko ổn") — `make_video.py` có 6 theme (dem, giay, neon, chanh, rung, sang), tự xoay vòng theo số bài hoặc ghi `theme:` trong kịch bản; ảnh chụp đặt trong khung cửa sổ, cảnh tĩnh có máy quay chậm. Không để 2 bài liền nhau cùng theme.
- 09/12/2026: **Dựng bằng Remotion** (anh bảo thêm): chữ bay vào, câu lệnh gõ từng chữ, phụ đề chạy theo lời đọc, cửa sổ trình duyệt động. `make_video.py` tự dùng nếu có `tools/remotion/node_modules` (cài: `cd tools/remotion; npm i`); lỗi thì chạy `ENGINE=ffmpeg` để dùng bộ dựng cũ.
- 09/12/2026: **Agent luôn bật** (anh: "alway on chứ ko phải mỗi lần tao nói mới làm"): `tools/agent.py` tick 15 phút qua Windows Task Scheduler, tự bắt sự kiện (bài sắp tới giờ, bình luận, hẹn tự đặt), tự chạy Claude, báo anh ít và đúng lúc. Xem `playbooks/always-on.md`. Mỗi lần chạy: đọc `memory/README.md`, kết thúc thì cập nhật `memory/tasks.md`.
- 09/12/2026: **Agent là PM quản 2 team** (anh giao): team Marketing (xu hướng, số liệu, trả lời bình luận → bản tin `memory/brief.md`) và team Content (làm video theo bản tin, tối ưu bài liên quan). Vòng 5 việc chạy liền nhau, xong vòng nghỉ 1 tiếng rồi chạy vòng mới (anh: "nguyên một vòng cách nhau 1h"). Lịch 21:30 anh tự tắt. Xem `playbooks/always-on.md`.
- 09/12/2026: **Làm tới đâu ghi tới đó** (anh: tắt máy mở lại phải biết làm tiếp từ đâu): xong mỗi bước → `agent.py note "..."` vào `memory/progress.md`; mở máy agent tự nối lại phiên bị ngắt và làm tiếp, không làm lại bước đã xong, không đăng trùng.
- 09/12/2026: **Đăng 4 bài/ngày** (anh: "1 ngày ít nhất cũng phải 4 bài") — khung 07:00 · 12:00 · 19:00 · 21:30. Bài 05–07 giữ giờ đã hẹn 19:00; các bài sau xếp vào khung trống từ 10/12. Vẫn giữ luật chất lượng 3 câu hỏi: thiếu bài tốt thì để trống khung, không đăng cho đủ số.
- 09/12/2026: **Agent tốn token quá** (anh) → việc nào không có gì làm thì Python tự bỏ qua, không mở Claude; phiên Claude chỉ nạp tool cần dùng. Xem "Tiết kiệm token" trong `playbooks/always-on.md`.
- 10/12/2026: **Hook phải giữ chân ngay khung đầu** (anh: view lên nhưng chưa tốt, cao nhất ~200). Studio cho thấy bài 04 có 197 view nhưng 91,6% lướt qua (khung 0 trống vì chữ chờ bay vào); bài 01–03 lướt qua 76–79%; 0 sub từ video. Đã sửa bộ dựng (cảnh đầu hiện đủ ngay, chữ to) + bắt buộc hook có CLIP kết quả. Chỉ số chính để đánh giá bài: **"Ở lại xem" trên Trang Shorts** (mục tiêu ≥ 40%, tốt ≥ 60%), rồi mới tới view.
- 10/12/2026: **Đăng kèm Instagram** (anh duyệt): mỗi Reel FB bật "Share to Instagram" → tài khoản @ngochuy13 đã nối với trang (`playbooks/dang-facebook.md` bước 5). Ghi chú lịch `· FB+IG …`. 
- 10/12/2026: **Đăng kèm TikTok** (anh tạo tài khoản dev.aidungngay, đăng nhập sẵn trong Chrome): upload YouTube xong → hẹn giờ TikTok cùng giờ (anh cho phép TikTok lưu video để đăng theo lịch, 10/12/2026); bài đã công khai mà chưa lên TikTok → đăng ngay. Bật "Nội dung do AI tạo", ghi `· TT …` (`playbooks/dang-tiktok.md`).
- 12/12/2026: **Bài thắng → làm loạt** (anh chỉ ra bài 13 "email khó nói" thắng cả YT lẫn FB mà Marketing không nhận ra): bước Số liệu giờ phải tìm bài vượt ≥ 2 lần trung bình, ghi khuôn thắng vào brief và tự thêm 3–5 ý cùng khuôn vào lịch. (Cách chọn bài thắng đã thay bằng luật 19/12/2026 bên dưới; loạt 35–39 không còn là khuôn thắng.)
- 12/12/2026: **Kiểm tra video trước khi đăng + bỏ câu mẫu** (học từ repo WeftCut anh gửi): dựng xong chạy `tools/qa_video.py <kịch bản>` — bắt màn hình đen, khung đầu trống, im lặng đầu bài, hook nêu vấn đề, hook dài; ghi tờ ghép khung hình `output/NN-*-qa.png` để tự soi chữ tràn/vùng an toàn. `upload.py` từ chối bài chưa qua. Câu mẫu trong playbook đã đổi thành mô tả + nhiều hướng để bài không cùng khuôn.
- 11/12/2026: **Học từ trang Viral Crawl** (anh bảo xem trang FB bán tool reup có reel 147K view): học cách làm, **không reup** video người khác. Áp dụng: (1) chữ hook to, màu nổi, đọc trong 1 giây, nói kết quả gắn tiền/thời gian; (2) rủ bình luận 1 từ rồi trả lời từng người (bài họ có 180–198 bình luận chủ yếu là "." để được gửi đồ) — xem mục 3; (3) chú thích FB dạng danh sách ✅ ngắn dễ lưu/chia sẻ (bài họ 466 chia sẻ); (4) trả lời mọi bình luận trong vài giờ đầu sau khi đăng; (5) cứ ra đều — 20 reel của họ chỉ 2 bài nổ, đừng kết luận sớm. Không học: hứa "triệu view / tự động 100%", và chạy quảng cáo (luật mục 2).
- 14/12/2026: **Học từ bài "đã hiểu thuật toán Facebook"** (anh gửi ảnh: trang cá nhân ở chế độ chuyên nghiệp, mục tiêu 28 ngày 6/7 bài, 3/5 tin, 336/50 bình luận): ý đúng một phần — bình luận có nội dung ở bài người khác cùng chủ đề đưa tên mình tới đúng khán giả, và đăng đều + trả lời bình luận của mình là việc Meta khuyến khích. Phần sai/rủi ro: bình luận không tự "mở khoá" thuật toán; bình luận hàng loạt, giống nhau, chèn link = spam, bị bóp hoặc khoá; câu kết kiểu "chia sẻ cho em biết với nha" là mồi tương tác Meta hạ điểm. Áp dụng: Marketing mỗi ngày gợi ý 5 bài cùng chủ đề + bình luận nháp (`.claude/agents/marketing.md` bước 4), **anh tự đăng**; em không tự bình luận ở trang người khác.
- 09/12/2026: Repo phải **tự động từ đầu tới cuối** — anh không thu, không quay; dùng giọng nhân bản + tự quay màn hình, tự đăng, tự đọc số liệu để tối ưu.
- 13/12/2026: **TikTok 0 view toàn bộ 14 bài** (công khai, không báo vi phạm, nhưng 0 view kể cả lượt xem hồ sơ — nghi bị giữ phân phối vì đăng dồn 9 bài/20 phút ngày 10/12 trên tài khoản mới + 1 bài trùng). Từ nay: **TikTok tối đa 2 bài/ngày, cách nhau ≥ 3 tiếng, KHÔNG đăng bù dồn backlog**; không đăng lại bài đã có; mỗi bài đổi chú thích/hashtag, không chép khuôn. Bài chưa lên TikTok vì giới hạn này thì bỏ qua, không xếp hàng bù. Tạm dừng TikTok tới khi anh kiểm "Trạng thái tài khoản" trong app và báo lại.
- 13/12/2026: **Anh cho TikTok chạy lại** (sau tạm dừng từ 13/12 do 0 view 14 bài liên tiếp) — anh chỉ đạo 14:3x: đăng bù bài 13, 14 trước (khuôn thắng "khó nói"), rồi 35, 15, 12, 11, 10, 31. Vẫn giữ luật cũ: tối đa 2 bài/ngày, cách nhau ≥ 3 tiếng, đổi chú thích mỗi bài, bật nhãn AI, không đăng dồn. Hôm nay (13/12): bài 13 đăng ngay, bài 14 sau ≥ 3 tiếng; các bài còn lại xếp timer theo đúng nhịp đó.
- 13/12/2026: **TikTok tự gắn nhãn "Do AI tạo"** cho bài "Xoá 1 người khỏi ảnh" (đăng 10/12 12:46, đợt đăng dồn) → lúc đăng công tắc nhãn AI chưa bật. Nhãn đúng, **không khiếu nại**. Từ nay bật công tắc xong phải `find` kiểm nó đã bật thật rồi mới đăng; không bật được thì không đăng (`playbooks/dang-tiktok.md` bước 5).
- 12/12/2026: **Sửa lại giả thuyết Instagram** (ghi 10–11/12: "toggle Share-to-Instagram chỉ lỗi khi hẹn giờ") — **không còn đúng hoàn toàn**: bài 08 đăng Reel FB NGAY (không hẹn giờ), toggle hiện "On", nhưng Instagram @ngochuy13 vẫn 0 bài. Lỗi rộng hơn đã nghĩ, chưa rõ nguyên nhân thật — cần điều tra lại cách nối tài khoản trong Meta Business Suite, đừng coi đăng-ngay là cách khắc phục chắc chắn nữa.
- 18/12/2026: **Token YouTube hỏng không được làm đứng việc đăng** (anh: "sao ko kêu nó dùng luôn browser của tao mà làm… browser tao luôn login hết rồi"). Token API hỏng → vẫn đăng qua YouTube Studio trên Chrome của anh: `upload.py chrome` (kiểm tra + in tiêu đề/mô tả/giờ) → tải lên Studio → `upload.py mark`. Xem `playbooks/dang-youtube-chrome.md`. Vẫn không tự đăng nhập/cấp quyền OAuth. Tin báo token hỏng: nhắc lại mỗi 3 tiếng, nằm trên màn hình tới khi anh tắt, băng đỏ trên trang theo dõi tới khi login lại (anh không thấy tin báo 1 lần/ngày).
- 19/12/2026: **Bài thắng phải đủ mẫu, xu hướng phải ra bài** (anh duyệt "Sửa luôn"): agent từng gọi bài 22 là thắng khi mới 19 view và ghi sai là view đến từ Tìm kiếm. Từ nay: thắng = ≥ 100 view, ≥ 2 lần trung bình kênh **và** ≥ 40% ở lại xem; view cao mà ở lại xem thấp → giữ đề tài, đổi hook; dưới 100 view → chưa kết luận. Nguồn view lấy từ cột Shorts%/Tìm% của `upload.py stats`. Mỗi lần tra xu hướng phải thêm 1–2 ý vào lịch. Luật chi tiết: `.claude/agents/marketing.md`.
- 23/12/2026: **Chấm video theo like + bình luận của người xem, không theo view** (anh yêu cầu). Phản ứng = like + số người xem đã bình luận, bỏ bình luận của chính kênh. THẮNG = ≥ 3 phản ứng và tỉ lệ phản ứng/view ≥ mức chung của kênh; ≥ 100 view mà 0 phản ứng → bỏ khuôn đó dù view cao; dưới 100 view → chưa kết luận. % ở lại xem chỉ để tìm lý do hook yếu. Thay cho cách xếp loại của dòng 19/12. Bài mới nên kết bằng câu hỏi trả lời được bằng một chữ/một con số. `upload.py stats` và `tools/scout.py report` tự xếp loại; luật chi tiết: `.claude/agents/marketing.md`.
- 19/12/2026: **Không để cảnh chỉ có chữ đứng im** (học từ repo explainer-video, anh duyệt "sửa đi"): bài Shorts thường có 2 cảnh giữa chỉ có chữ, cảnh đứng im tới 12 giây. Bộ dựng giờ cho chữ hiện theo lời đọc, ảnh đổi góc nhìn mỗi ~4 giây, cảnh thiếu `CLIP:` mượn tạm ảnh khác của bài; `qa_video.py` cảnh báo để thêm ảnh đúng ý. Chưa có số liệu chứng minh tăng "ở lại xem": so các bài dựng sau mốc này với bài cũ, chỉ kết luận khi bài đủ ≥ 100 view.
- 21/12/2026: **Để dành token cho dựng video** (anh: "tiết kiệm token nhất có thể"): việc gom của Marketing (số liệu YouTube, tin AI mới, bình luận YouTube) do `tools/scout.py` làm bằng API + Qwen trên máy (Gemini API free nếu anh thêm khoá), 0 token Claude. Phiên Claude Marketing chỉ mở khi script gắn cờ hoặc tuần 1 lần (tab Nghiên cứu Studio, FB/IG/TikTok). Không chạy trình duyệt chat Gemini/ChatGPT bản free để thay (không có API, dễ vỡ, tốn token Chrome hơn).
- 21/12/2026: **Chia model theo việc** (anh gửi sơ đồ "AI SDLC — who does what", duyệt "làm cả 2"): việc nhẹ (bình luận, số liệu tuần) chạy Haiku, hỏng thì thử lại bằng Sonnet; dựng/tối ưu giữ Sonnet. Thêm **người soát kịch bản**: phiên mới Haiku chỉ đọc kịch bản + luật mục 3, chỉ báo lỗi không sửa, chạy tự động trong `render.py start` (~$0.04/bài). Không dùng Opus lên kế hoạch, không chạy worktree song song (tốn gấp đôi, kênh làm từng bài).
- 22/12/2026: **Bỏ ảnh chụp Chrome, chuyển sang kiểu hoạt hình, bớt chữ** (anh chuyển góp ý người xem: "chữ nhiều quá, người lướt Shorts không đọc, không nhìn cái demo trình duyệt"; anh: "bỏ luôn phần chụp màn hình demo trên browser để tiết kiệm token"). Bài mới viết từ nay dùng `style: anim`: robot hoạt hình tự vẽ nhép theo lời đọc + biểu tượng lớn (`HÌNH:`) + bong bóng chat (`HỎI:`/`ĐÁP:`), hook ≤ 5 chữ, mỗi cảnh ≤ 2 dòng chữ, phần còn lại để phụ đề. **Mẹo câu lệnh:** thử bằng `tools/try_prompt.py` (Qwen trên máy / Gemini API free, 0 token Claude, không mở Chrome), `ĐÁP: @thu` hiện đúng câu trả lời thật, `tested:` ghi đúng model đã thử, nói "dùng được trên ChatGPT/Gemini/Claude" chỉ với câu lệnh chữ thông thường. **Mẹo tính năng riêng của 1 công cụ** (nút/chế độ mới): vẫn phải kiểm tra trên công cụ thật nhưng chỉ đọc chữ (`get_page_text`/`find`), không chụp ảnh; không kiểm được thì không làm. Luật "hook có CLIP", "cảnh giữa có CLIP" ở mục 3 không áp cho bài `style: anim`. Bài cũ đã dựng giữ nguyên. Bài thử đầu: `content/scripts/90-hoat-hinh-ghi-chu-hop.md`. Đo: so "ở lại xem" bài anim với bài cũ khi đủ ≥ 100 view; kém hơn rõ thì báo anh.
- 23/12/2026: **Video dài: 1 chủ đề thay vì gom mẹo** (anh duyệt "Đổi bài 33"): bài 31, 32 mỗi bài 5 lượt xem, tỉ lệ bấm 0,7% và 1,2%, ảnh bìa toàn chữ. Từ bài 33: 1 việc làm trọn, bìa robot + kết quả, Short mồi trước 1 ngày. Không sửa bài 31, 32. **Bài 33 vẫn dưới 2% tỉ lệ bấm** (đủ ≥ 100 lượt hiện) → ngừng video dài, dồn sức cho Shorts, báo anh; chưa có số này thì chưa làm bài 34.
- 22/12/2026: **Thử kênh tiếng Anh** (anh: user nước ngoài nhiều hơn): kênh riêng **Copy This Prompt AI · @copythisprompt** (`UCqvVfny9f-mPHoEwIU7Yl7A`), 5 bài làm lại bằng tiếng Anh từ bài thắng, 1 bài/ngày 08:00 VN, đo sau 14 ngày. Kế hoạch + luật dừng/mở rộng: `docs/en-pilot.md`. Chưa đưa vào vòng agent. Làm gì trên kênh mới bằng Chrome xong phải chuyển Studio về kênh VN.
- 24/12/2026: **Dây chuyền làm video** (anh: "Làm luôn dây chuyền đó đi", để tiết kiệm token): agent chỉ tìm xu hướng + viết kịch bản, rồi `tools/pipeline.py add <kịch bản>`; code lo từ thử câu lệnh tới hẹn giờ YouTube, 1 phiên AI riêng nghiệm thu trước khi lên. FB/TikTok vẫn làm bằng Chrome sau đó. Không dựng/đăng tay ngoài dây chuyền. Trước đó mỗi phiên Sản xuất tốn trung bình $4.87. Xem `playbooks/always-on.md`.
- 27/12/2026: **Ngưng làm bài mới tới 09/01/2027 để sửa mở đầu** (94 bài, 6 sub, 0,48% phản ứng) — lấy bài 53 làm kiểu mẫu: câu hỏi đời thật → đáp án cụ thể. Bài đã hẹn giờ vẫn lên. Công tắc: `agent.py make-off`. **Mốc 31/01/2027**: bài mới trung bình < 500 view và kênh < 50 sub → đổi hướng.
- 27/12/2026 (chiều): **ĐÓNG KÊNH** (anh quyết) — 47 bài công khai, 7.441 view, 36 like, 0 bình luận, 6 sub sau 19 ngày. Không làm bài mới, không sửa mở đầu; mốc 31/01/2027 bỏ. Bài đã hẹn giờ cứ để tự lên. Tác vụ Windows `AI-Dung-Ngay-Agent` và `AI-Dung-Ngay-Canh` đã tắt (Disabled), agent ở trạng thái dừng. Chỉ bật lại khi anh bảo.
- 01/01/2027: **MỞ LẠI KÊNH** (anh quyết: "nên mở lại kênh đi, đừng đóng kênh nữa") — thay cho quyết định đóng kênh 27/12. Agent và canh lỗi chạy lại. Mốc 31/01/2027 có hiệu lực lại.

## Bản đồ repo

| Đường dẫn | Dùng để |
|---|---|
| `content/calendar.md` | Lịch đăng (4 bài/ngày) + trạng thái |
| `content/scripts/` | Kịch bản từng video |
| `docs/research.md` | Kết quả phân tích video top cùng chủ đề |
| `docs/prompts.md` | Các câu lệnh mẫu anh dùng để giao việc |
| `playbooks/upload-youtube.md` | Các bước đăng bài + cài OAuth |
| `playbooks/thu-am-quay-man-hinh.md` | (Dự phòng) anh tự thu giọng/quay tay |
| `tools/clone_tts.py` | Đọc lời bằng giọng nhân bản |
| `tools/try_prompt.py` | Thử câu lệnh của kịch bản bằng Qwen trên máy/Gemini free → `content/tested/` (cho `ĐÁP: @thu`) |
| `tools/pipeline.py` | Dây chuyền: kịch bản → video đã hẹn giờ YouTube (`add`, `status`, `duyet`, `sua`) |
| `tools/qa_video.py` | Kiểm tra video trước khi đăng (lỗi/cảnh báo + tờ ghép khung hình) |
| `playbooks/daily-run.md` | Các bước chuẩn bị/đăng 1 bài (khối ```steps```) |
| `playbooks/dang-facebook.md` | Cách đăng Reel lên trang Facebook (kèm Instagram) |
| `playbooks/dang-tiktok.md` | Cách đăng lên TikTok dev.aidungngay |
| `playbooks/dang-youtube-chrome.md` | Đăng YouTube qua Studio trên Chrome khi token API hỏng |
| `tools/agent.py` + `playbooks/always-on.md` | Agent luôn bật: hộp sự kiện, hẹn giờ, hộp thư đi (`state/` không commit) |
| `memory/` | Bộ nhớ dài hạn của agent (ghi chú, việc dở, tin đã gửi, `board.md` của PM, `brief.md` bản tin Marketing) |
| `.claude/agents/` | 2 team: `marketing.md`, `content.md` |
| `tools/dashboard.html` | Trang theo dõi agent (`agent.py web` → http://127.0.0.1:8765) |
| `tools/remotion/` | Bộ dựng chuyển động (Remotion, React) — `npm run studio` để xem thử |
| `tools/` | Công cụ dựng video, đăng bài |
| `logs/journal.md` | Nhật ký hằng ngày |
| `output/` | Video đã dựng (không commit) |
- 01/01/2027 (trưa): **Làm bài mới ngay, mức chi agent về như trước 26/12** (anh: "chạy luôn từ bây giờ là video mới, theo xu hướng mới"; "hạn chế agent chạy, để dành token cho tao"; "hồi phục về lại trước 26/12, trước khi tao nói chạy full"). Bỏ mốc chờ 09/01. Mức chi $200 → **$105/tuần**, $20 → **$8/5 giờ**. Bài mới theo xu hướng, kiểu hoạt hình, mở đầu kiểu bài 53; khung giờ ở đầu `content/calendar.md`. **Tìm + chọn xu hướng do Claude làm**, Qwen chỉ làm việc đơn giản, script tự mở Ollama khi cần.
