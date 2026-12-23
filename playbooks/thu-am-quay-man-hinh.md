# Thu giọng + quay màn hình (anh làm, ~5 phút/bài)

Mục đích: video có **người thật** làm (giọng anh, thao tác thật) — tránh bị YouTube xếp vào nội dung AI sản xuất hàng loạt, và không cần nhãn "giọng AI".

## 1. Thu giọng (1 tệp cho cả bài)
1. Mở kịch bản `content/scripts/NN-ten.md`, đọc lần lượt **các dòng `ĐỌC:`** từ trên xuống.
2. **Nghỉ ~1,5 giây giữa các cảnh** (công cụ cắt theo chỗ nghỉ). Trong 1 cảnh thì đọc liền, nghỉ ngắn bình thường.
3. Đọc sai → nghỉ 1,5s rồi đọc lại **cả cảnh đó**, xong thì báo em cảnh nào đọc lại (hoặc thu lại cả bài, nhanh hơn).
4. Thu bằng app ghi âm điện thoại, phòng yên, miệng cách máy ~20 cm. Được phép nói tự nhiên, sửa chữ cho hợp miệng anh.
5. Lưu thành `content/voice/NN-ten.m4a` (cùng tên kịch bản; .wav/.mp3 cũng được).

## 2. Quay màn hình (tuỳ bài, khuyến khích)
1. `Win + Alt + R` (Xbox Game Bar) bắt đầu/dừng quay. Quay cửa sổ trình duyệt đang mở ChatGPT/Gemini.
2. Dán câu lệnh mẫu → chờ kết quả hiện ra. 10–20 giây là đủ, phóng to trình duyệt (`Ctrl +`) cho chữ to.
3. Video nằm ở `Videos\Captures` → chép vào `content/clips/` (ví dụ `01-chatgpt.mp4`), báo em tên tệp. Em gắn vào cảnh bằng dòng `CLIP:`.
4. Không để lộ email, tên tài khoản, lịch sử chat riêng trong khung quay.

## 3. Dựng
```powershell
$env:PYTHONUTF8=1; .venv\Scripts\python tools\make_video.py content\scripts\NN-ten.md
```
Báo "Giọng thật: …" là đã dùng giọng anh. Báo "DỪNG: … chỗ nghỉ" → đọc lại, nghỉ rõ hơn.
Giọng thật → `upload.py` tự **tắt** nhãn nội dung tổng hợp; giọng AI → tự **bật**.

## 4. Video dài Chủ nhật (cách CŨ, chỉ khi anh muốn tự quay; từ 23/12/2026 xem CLAUDE.md mục 3)

Khác Short ở chỗ: dài, nhiều cảnh (~20–30 dòng `ĐỌC:`), chia **chương** (mỗi chương 1 mẹo). Làm theo thứ tự này:

**Bước 1 — Quay màn hình trước (không cần nói):**
1. Mỗi chương quay **1 clip**: dán câu lệnh → chờ AI trả lời → cuộn chậm qua kết quả. Mỗi clip **40–90 giây** (dài hơn đoạn đọc của chương; clip ngắn quá sẽ bị lặp lại).
2. Phóng to trình duyệt `Ctrl +` 2–3 nấc, cửa sổ ngang toàn màn hình. Dùng 1 cuộc chat mới, che email/tên tài khoản.
3. Đặt tên theo chương: `content/clips/31-c1-prompt-4-phan.mp4`, `31-c2-hoi-lai.mp4`… Kịch bản có sẵn dòng `CLIP:` trỏ đúng tên này.

**Bước 2 — Thu giọng (1 tệp cho cả video):**
1. Đọc lần lượt các dòng `ĐỌC:` từ trên xuống, **nghỉ ~1,5 giây giữa các cảnh** như Short.
2. **Hết 1 chương thì bấm Tạm dừng** trên app ghi âm, uống nước, đọc lướt chương sau, rồi bấm Tiếp tục. Vẫn ra **1 tệp** duy nhất. Không cần đọc một mạch 10 phút.
3. Đọc sai → nghỉ 1,5 giây, đọc lại **cả cảnh** đó, ghi lại số cảnh để báo em. Sai nhiều trong 1 chương → báo em, em tách chương đó ra thu lại.
4. Giọng như đang chỉ cho bạn ngồi cạnh: chậm hơn Short một chút, được nói tự nhiên, sửa chữ cho hợp miệng.
5. Lưu thành `content/voice/31-<tên-kịch-bản>.m4a`.

**Bước 3 — Báo em:** "xong 31" + cảnh nào đọc lại (nếu có). Em dựng, nghe thử chỗ cắt, làm ảnh bìa và hẹn giờ.

Mẹo: thu **sau** khi quay clip, vì lúc đó anh vừa thấy kết quả thật nên nói tự nhiên hơn. Thứ Sáu nhận kịch bản, thứ Bảy làm, em dựng tối thứ Bảy.
