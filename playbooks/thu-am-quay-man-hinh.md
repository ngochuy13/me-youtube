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
