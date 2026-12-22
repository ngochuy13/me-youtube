# Thử kênh tiếng Anh — 5 bài (anh duyệt 22/12/2026)

**Kênh:** [Copy This Prompt AI · @copythisprompt](https://www.youtube.com/@copythisprompt) — ID `UCqvVfny9f-mPHoEwIU7Yl7A`, tạo 22/12/2026 trên Chrome của anh (Brand Account, cùng Google với kênh VN).
Tên trần "Copy This Prompt" bị YouTube từ chối lúc tạo → thêm "AI". Avatar + ảnh bìa: `brand/en/`.
**Vì sao tên này:** đúng khuôn kênh (mỗi bài 1 câu lệnh dán vào là chạy), "copy this prompt" là cụm người ta tìm thật, handle còn trống, không trùng thương hiệu nào.

**Câu hỏi cần trả lời:** khán giả nước ngoài có ở lại xem Shorts mẹo AI của mình không? Có → mở rộng thành nhịp đều. Không → dừng, không tốn thêm.

## 5 bài chọn (số liệu `docs/scout/report.md` 22/12)

| VN | View VN | Bản tiếng Anh (ý) | Vì sao |
|---|---|---|---|
| 16 tài liệu → trắc nghiệm | 673 | Turn any notes into a 10-question quiz | Bài cao nhất kênh; học sinh/sinh viên ở đâu cũng cần |
| 41 hoá đơn quán ăn → bảng | 611 | Snap a receipt → ChatGPT splits the bill in a table | Khuôn "chụp ảnh → bảng" thắng 3 bài liền |
| 43 lịch viết tay → Claude | 581 | Photo of a handwritten schedule → Google Calendar-ready table | Cùng khuôn, khác công cụ (Claude) |
| 17 trả lời email khó | 541 | Paste a tough email → Gemini drafts a polite reply | Dân văn phòng toàn cầu; có sub+ |
| 21 video dài → tóm tắt + flashcard | 265 | Long YouTube video → summary + flashcards in 1 prompt | Đổi nhóm (học tập), không 5 bài cùng khuôn |

Bỏ 18, 44 (học tiếng Anh cho người Việt — vô nghĩa với người bản xứ), 42 (gần y bài 41).

## Làm lại gì cho mỗi bài (không dịch phụ đề — viết lại cho người Mỹ/Anh/Ấn xem)

1. **Kịch bản tiếng Anh** `content/en/scripts/NN-*.md`, cùng cú pháp `make_video.py`. Viết lại hook theo cách người nói tiếng Anh nói, không dịch từng câu. Câu lệnh tiếng Anh, thử lại trên công cụ thật.
2. **Ảnh màn hình mới**: chạy câu lệnh tiếng Anh trên ChatGPT/Gemini/Claude bằng Chrome (trò chuyện tạm thời, giao diện tiếng Anh). Dữ liệu mẫu tiếng Anh (hoá đơn, email, lịch tự tạo — không dùng giấy tờ thật của ai).
3. **Giọng đọc tiếng Anh**: VieNeu chỉ đọc tiếng Việt. Thử theo thứ tự:
   - **Chatterbox** (MIT, nhân bản giọng tiếng Anh từ mẫu vài giây, chạy được trên GTX 1060 6GB) → giọng anh nói tiếng Anh. Cài vào venv riêng `.venv-en-tts`.
   - Dự phòng: **Piper `en_US`** (đã có Piper trên máy, miễn phí, nhanh, nhưng không phải giọng anh).
   - Nghe thử 1 bài rồi mới làm cả 5. Vẫn bật nhãn AI.
4. **Dựng**: `make_video.py` + `render.py` như bài VN; `qa_video.py` + `review_script.py` (luật mục 3 viết cho tiếng Việt — cần bản luật tiếng Anh, ví dụ hook ≤ 8 words/dòng).
5. **Tiêu đề/mô tả tiếng Anh**, mẫu `[Task] in [time] — [tool] (free)`, câu lệnh dán nguyên văn trong mô tả, 3 hashtag có `#Shorts`.

## Đăng

- **Kênh mới chưa có token API.** Cách 1: anh bấm cấp quyền OAuth 1 lần cho kênh Copy This Prompt (chọn đúng kênh ở màn hình Google) → `upload.py` thêm `--channel en` dùng `token-en.json`. Cách 2: đăng qua Studio trên Chrome theo `playbooks/dang-youtube-chrome.md`, URL dùng ID kênh mới, kiểm tên kênh trước khi tải.
- **Nhịp:** 1 bài/ngày, 5 ngày liền, **08:00 giờ VN** (= 20:00 New York, 17:00 California — giờ vàng Mỹ). Không đăng dồn (bài học TikTok 13/12).
- Chỉ YouTube trong đợt thử. Không FB/IG/TikTok tiếng Anh.
- **Sau khi làm gì trên kênh mới bằng Chrome, chuyển Studio về lại kênh VN** (`studio.youtube.com/channel/UCl5qcTM7EwbdFQOxD5EUB2w`) để agent không đăng nhầm.

## Đo và quyết định (14 ngày sau bài cuối)

Đọc Studio kênh mới: % Ở lại xem trên Trang Shorts, view, nguồn quốc gia.
- **Mở rộng** nếu ≥ 3/5 bài ở lại xem ≥ 40%, **hoặc** 1 bài ≥ 1.000 view với ≥ 50% view ngoài VN.
- **Dừng** nếu cả 5 bài < 30% ở lại xem và < 200 view.
- Ở giữa → làm thêm 5 bài đổi hook rồi đo lại 1 lần.

## Chi phí, giới hạn

- Token: mỗi bài ≈ 1 bài Content thường (viết + chụp + dựng); dùng chung hạn mức Pro với kênh VN → làm vào khung agent rảnh, không chen ngang bài VN tới giờ đăng.
- Không đưa vào vòng của agent cho tới khi đợt thử có kết quả. Em làm tay từng bài theo tệp này.
- Luật kênh VN (mục 2 CLAUDE.md) áp dụng y nguyên: không quảng cáo, không tiêu tiền, không nhạc/hình có bản quyền, không đăng ngoài chủ đề.

## Việc tiếp theo

1. [x] Cài Chatterbox (`.venv-en-tts`, torch cu124, GPU) — 22/12 xong; `tools/clone_tts_en.py`, kịch bản ghi `lang: en` là bộ dựng tự dùng. Còn chờ anh nghe, duyệt giọng.
2. [x] EN-01 (`content/en/scripts/en01-notes-to-quiz.md`) dựng xong 22/12, QA đạt 34,9s → chờ anh xem trước.
3. [x] Đăng qua Chrome (anh chọn 22/12). Công cụ tải tệp chỉ nhận < 10 MB → nén bản riêng vào `output/yt/` (libx264 2000k, aac 128k, faststart). Xong phải chuyển Studio về kênh VN.
   - EN-01 đã hẹn **23/12/2026 08:00** (GMT+7): https://youtube.com/shorts/ZEcMXP36XE0 — Giáo dục, có dùng AI, không dành cho trẻ em.
4. [ ] Làm 4 bài còn lại, đăng 1 bài/ngày 08:00.
5. [ ] 14 ngày sau bài cuối: đọc số liệu, quyết định theo luật trên.
