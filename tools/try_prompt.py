"""Thử câu lệnh của kịch bản bằng AI miễn phí — KHÔNG mở Chrome, 0 token Claude.

  python tools/try_prompt.py content/scripts/NN-ten.md

Lấy `LỆNH:` (câu lệnh mẫu) + `MẪU:` (dữ liệu giả để thử, vd ghi chú/hoá đơn dạng chữ) trong kịch bản,
gửi Gemini API free (nếu .env có GEMINI_API_KEY) hoặc Qwen trên máy (Ollama), ghi câu trả lời thật vào
content/tested/<tên kịch bản>.md kèm tên model + ngày. Kịch bản kiểu hoạt hình (`style: anim`) dùng
`ĐÁP: @thu` để bộ dựng tự lấy vài dòng đầu của câu trả lời thật này làm bong bóng chat.

Chỉ dùng cho mẹo CÂU LỆNH (chạy được trên mọi AI chat). Mẹo về TÍNH NĂNG riêng của 1 công cụ
(nút mới, chế độ mới…) vẫn phải tự kiểm tra trên công cụ đó (đọc trang bằng get_page_text, không chụp ảnh).
"""
import datetime
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import scout  # noqa: E402  (dùng chung llm(): Gemini free → Qwen)
from make_video import parse  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "content" / "tested"


def main(path: Path):
    meta, scenes = parse(path.read_text(encoding="utf-8"))
    prompt = next((s["prompt"] for s in scenes if s["prompt"]), "")
    sample = next((s["sample"] for s in scenes if s.get("sample")), "")
    if not prompt:
        sys.exit("DỪNG: kịch bản không có LỆNH:")
    lang = "English" if meta.get("lang") == "en" else "tiếng Việt"
    ask = prompt + (f"\n\n{sample}" if sample else "")
    ans, model = scout.llm(ask + f"\n\n(Answer in {lang}. Plain text, no markdown tables.)")
    ans = ans.strip()
    OUT.mkdir(parents=True, exist_ok=True)
    out = OUT / f"{path.stem}.md"
    day = datetime.date.today().strftime("%d/%m/%Y")
    out.write_text(f"---\nmodel: {model}\ndate: {day}\n---\n## Hỏi\n{ask}\n\n## Đáp\n{ans}\n", encoding="utf-8")
    print(f"{out}  ({model}, {day})\n\n{ans[:1500]}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(Path(sys.argv[1]))
