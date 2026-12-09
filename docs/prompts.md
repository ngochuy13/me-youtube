# Câu lệnh mẫu để giao việc cho agent

Dán lần lượt vào Claude Code (mở trong thư mục repo này). Chủ đề kênh: **Mẹo AI dùng ngay**.

## ① Viết bản giao việc

> Anh muốn giao cho em vận hành kênh YouTube Shorts chủ đề "Mẹo AI dùng ngay" trong 30 ngày. Em đọc CLAUDE.md, hỏi anh những gì còn `[ĐIỀN]` và những gì cần biết, rồi tự hoàn thiện CLAUDE.md làm bản giao việc cho chính em.

## ② Học trước khi làm

> Em mở 5–10 Shorts đang nhiều lượt xem cùng chủ đề "Mẹo AI dùng ngay" trên YouTube. Rút ra điểm chung về câu mở đầu, độ dài, chữ trên màn hình, cách kết, lý do người xem chia sẻ. Ghi chi tiết vào docs/research.md, cập nhật mục "Công thức nội dung" trong CLAUDE.md, rồi lập lịch 30 ngày không trùng ý trong content/calendar.md.

## ③ Tự làm video và lồng tiếng

> Em viết công cụ trong tools/ dựng video dọc 9:16 từ một tệp kịch bản: chữ to theo màu kênh, giọng đọc tiếng Việt chạy trên máy (miễn phí), nhạc nền nhỏ, 30–45 giây. Làm thử 1 video vào output/ để anh xem.

Mỗi lần góp ý ("chữ to hơn", "đọc chậm lại", "cảnh kết dài hơn"):

> Sửa theo góp ý này và ghi luôn vào mục 6 của CLAUDE.md để lần sau tự nhớ.

## ④ Tự đăng

> Em dùng YouTube Data API (OAuth, anh tự đăng nhập cấp quyền lần đầu) để tải video lên, điền tiêu đề + mô tả, đánh dấu nội dung tổng hợp, hẹn giờ theo lịch. Làm xong 1 bài thì ghi các bước vào playbooks/upload-youtube.md để lần sau làm y như vậy.

Sau đó hẹn agent tự chạy mỗi ngày (ví dụ 21:30) với lệnh:

> Làm "Việc hằng ngày" theo mục 5 của CLAUDE.md.

## Mẹo

- Nói với AI như giao việc cho nhân viên: mục tiêu, quyền hạn, giới hạn, cách báo cáo.
- Cái gì muốn nó nhớ lâu → bảo nó ghi vào CLAUDE.md.
- 2 ngày đầu xem kỹ từng bước; từ ngày 3 trở đi để nó tự chạy.
- Theo dõi **chia sẻ** và **tỉ lệ xem hết**, không phải like.
