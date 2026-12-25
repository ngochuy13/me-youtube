"""Tạo ảnh vé xe mẫu (dữ liệu giả) để thử tính năng vision của Gemini/ChatGPT cho bài 71.
Chạy: .venv/Scripts/python.exe content/sample_img/make_tickets.py
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).parent

try:
    font_big = ImageFont.truetype("arial.ttf", 34)
    font = ImageFont.truetype("arial.ttf", 28)
except Exception:
    font_big = font = ImageFont.load_default()

tickets = [
    {
        "name": "ve1-minh.png",
        "lines": [
            ("VÉ XE KHÁCH", font_big),
            ("Nhà xe Hoàng Long", font),
            ("Tuyến: Hà Nội - Nam Định", font),
            ("Ngày: 28/01/2027", font),
            ("Giờ xuất bến: 14:00", font),
            ("Số ghế: A12", font),
            ("Họ tên: Minh", font),
        ],
    },
    {
        "name": "ve2-lan.png",
        "lines": [
            ("VÉ XE KHÁCH", font_big),
            ("Nhà xe Đức Phúc", font),
            ("Tuyến: Hà Nội - Thái Bình", font),
            ("Ngày: 28/01/2027", font),
            ("Giờ xuất bến: 14:45", font),
            ("Số ghế: B07", font),
            ("Họ tên: Lan", font),
        ],
    },
    {
        "name": "ve3-minh2.png",
        "lines": [
            ("VÉ XE KHÁCH", font_big),
            ("Nhà xe Hoàng Long", font),
            ("Tuyến: Hà Nội - Hải Phòng", font),
            ("Ngày: 29/01/2027", font),
            ("Giờ xuất bến: 08:00", font),
            ("Số ghế: C03", font),
            ("Họ tên: Minh", font),
        ],
    },
]

for t in tickets:
    img = Image.new("RGB", (900, 500), "white")
    d = ImageDraw.Draw(img)
    d.rectangle([10, 10, 890, 490], outline="black", width=4)
    y = 50
    for text, f in t["lines"]:
        d.text((50, y), text, fill="black", font=f)
        y += 55
    path = OUT / t["name"]
    img.save(path)
    print(path)
