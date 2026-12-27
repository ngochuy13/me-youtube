"""Soát kịch bản bằng một phiên Claude MỚI, model rẻ (Haiku), không tool: chỉ BÁO lỗi, không sửa.

Học từ sơ đồ "AI SDLC" anh gửi 21/12/2026 (verifier: fresh context · reports, never fixes).
Phiên viết kịch bản dễ bỏ sót lỗi của chính mình; phiên mới chỉ thấy kịch bản + luật nên soi khách quan hơn.

  review_script.py <kịch bản>      in ĐẠT hoặc danh sách lỗi; mã 0 = đạt/không soát được, 3 = có lỗi
  render.py start tự gọi trước khi dựng: lần đầu có lỗi → chặn để sửa; lần sau chỉ cảnh báo (không kẹt vòng).
Lỗi phía soát (hết lượt, không có claude…) → bỏ qua, không bao giờ chặn dựng.
"""
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATE = ROOT / "state/review.json"
MODEL = os.environ.get("REVIEW_MODEL", "haiku")
NOWIN = getattr(subprocess, "CREATE_NO_WINDOW", 0)

RULES = """Luật kịch bản Shorts kênh "Dev · AI Dùng Ngay" (mẹo AI người đi làm/sinh viên Việt làm theo được ngay):
1. Cảnh `## hook` có cả dòng `CHỮ:` và `CLIP:`. Chữ hook nêu KẾT QUẢ người xem có (thời gian, tiền, điểm, đỡ ngại), không nêu vấn đề, không mở bằng tên tính năng/công cụ; (độ dài chữ qa_video.py đã đếm, đừng báo). ĐƯỢC PHÉP kiểu câu hỏi đời thật cụ thể ("Nghỉ việc, báo trước?") nếu câu đọc hứa đáp án rõ và bài trả lời đúng câu đó. ĐƯỢC PHÉP kiểu trước/sau: dòng 1 tả cách cũ lộn xộn, dòng 2 là kết quả — không tính là lỗi.
2. Câu đọc đầu tiên ngắn (≤ 2 giây), vào thẳng kết quả; không "xin chào", không giới thiệu kênh.
3. Có 1 câu lệnh (prompt) người xem dán vào là chạy, hiện NGUYÊN VĂN trên màn hình và có trong mô tả (upload.py tự chép `LỆNH:` vào mô tả, đừng báo thiếu).
4. Có tên công cụ + ngày tự thử lại; có nguồn. Không hứa quá sự thật ("kiếm tiền tự động", "100%", "triệu view").
5. Câu kết: 1 câu hỏi thật GẮN VỚI CHÍNH MẸO của bài (không chung chung), có "Mẹo NN/30" hoặc hứa mẹo tiếp theo; không "nhớ like và sub".
6. Nếu có lời rủ bình luận 1 từ thì phải có mục `GỬI:` với nội dung thật để gửi. Chỉ áp cho lời hứa gửi đồ; mời trả lời câu hỏi ("bình luận đáp án", "chọn A hay B") KHÔNG cần `GỬI:`.
7. Tiêu đề ≤ 60 ký tự, nói việc cụ thể + kết quả; không kiểu "3 mẹo ChatGPT…". Mô tả có 3 hashtag, có #Shorts (dòng `tags:` ở đầu kịch bản tự được chép vào mô tả, có ở đó là đủ).
8. Cảnh giữa bài có `CLIP:` đúng ý cảnh; không cảnh nào chỉ có chữ quá ~10 giây.
9. Đúng chủ đề mẹo AI dùng ngay, có bản miễn phí; không tin tức chung chung, không hù doạ "AI thay bạn".
10. Kịch bản có `style: anim` (kiểu hoạt hình) thì KHÔNG cần `CLIP:` ở bất kỳ cảnh nào (bỏ luật 1 và 8 về CLIP): hook cần `CHỮ:` ≤ 5 chữ + `HÌNH:` hoặc `ĐÁP:`; cảnh giữa nên có `HÌNH:`/`HỎI:`/`ĐÁP:`, ít chữ (≤ 2 dòng `CHỮ:` mỗi cảnh); `ĐÁP: @thu` = câu trả lời thật do máy điền sau khi thử câu lệnh, hợp lệ; bài có `@thu` mà chưa có dòng `tested:` là ĐÚNG (máy tự ghi công cụ + ngày thử), đừng báo thiếu ngày thử.
11. Kịch bản có `format: long` (video dài ngang, KHÔNG phải Shorts) thì bỏ luật về "Mẹo NN/30", #Shorts và câu đọc đầu ≤ 2 giây; tiêu đề được tới 70 ký tự; các `LỆNH:` tự được chép vào mô tả, đừng báo thiếu."""

ASK = """Em là người SOÁT kịch bản, chỉ báo lỗi, KHÔNG viết lại kịch bản. Đối chiếu kịch bản dưới đây với luật.
Chỉ báo lỗi CHẮC CHẮN vi phạm luật, mỗi lỗi 1 dòng ngắn tiếng Việt, chỉ rõ chỗ (cảnh/dòng) và cách sửa.
Không bắt bẻ văn phong, không khen. Không lỗi nào thì danh sách rỗng.
Chỉ trả JSON đúng dạng: {{"loi": ["..."]}}

{rules}

=== KỊCH BẢN {name} ===
{text}"""


def load():
    try:
        return json.loads(STATE.read_text(encoding="utf-8"))
    except Exception:
        return {}


def review(script):
    """→ (danh sách lỗi | None nếu không soát được, chi phí USD). Cùng nội dung đã soát thì dùng lại kết quả."""
    p = Path(script)
    p = p if p.is_absolute() else ROOT / p
    # bỏ dòng `tested:` (dây chuyền tự ghi sau khi thử câu lệnh): đổi mỗi dòng đó thì không soát lại
    text = p.read_text(encoding="utf-8")
    if "@thu" in text:
        text = re.sub(r"(?m)^tested:.*\n?", "", text)
    h = hashlib.md5(text.encode("utf-8")).hexdigest()
    st = load()
    rec = st.get(p.stem, {})
    if rec.get("hash") == h and rec.get("loi") is not None:
        return rec["loi"], 0.0
    exe = shutil.which("claude") or str(Path.home() / ".local/bin/claude.exe")
    # cwd ngoài repo: phiên mới không nạp CLAUDE.md/bộ nhớ của repo → nhẹ, và chỉ thấy đúng kịch bản + luật
    cmd = [exe, "-p", "--model", MODEL, "--output-format", "json", "--strict-mcp-config",
           "--disable-slash-commands", "--tools", ""]
    try:
        r = subprocess.run(cmd, input=ASK.format(rules=RULES, name=p.name, text=text[:20000]), capture_output=True,
                           text=True, encoding="utf-8", timeout=300, cwd=tempfile.gettempdir(), creationflags=NOWIN)
        out = json.loads(r.stdout or "{}")
        res = out.get("result") or ""
        cost = out.get("total_cost_usd") or 0.0
        if out.get("is_error") or "{" not in res:
            return None, cost
        loi = json.loads(res[res.index("{"):res.rindex("}") + 1]).get("loi")
        loi = [str(x).strip() for x in loi if str(x).strip()] if isinstance(loi, list) else None
    except Exception:
        return None, 0.0
    if loi is not None:
        rec.update(hash=h, loi=loi, at=dt.datetime.now().replace(microsecond=0).isoformat(),
                   cost=round(rec.get("cost", 0) + cost, 4))
        st[p.stem] = rec
        STATE.parent.mkdir(exist_ok=True)
        STATE.write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding="utf-8")
    return loi, cost


def gate(script):
    """Cho render.py: True = được dựng. Chặn đúng 1 lần mỗi bài (lần đầu có lỗi), sau đó chỉ cảnh báo."""
    loi, cost = review(script)
    if not loi:
        print("SOÁT KỊCH BẢN: " + ("ĐẠT" if loi is not None else "không soát được, dựng tiếp") + f" (${cost:.3f})")
        return True
    stem = Path(script).stem
    st = load()
    first = not st.get(stem, {}).get("blocked")
    print(f"SOÁT KỊCH BẢN ({MODEL}, phiên mới, ${cost:.3f}): {len(loi)} lỗi")
    for x in loi:
        print(" - " + x)
    if first:
        st.setdefault(stem, {})["blocked"] = True
        STATE.write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding="utf-8")
        print("→ CHƯA DỰNG: sửa kịch bản theo các lỗi trên (lỗi nào thấy sai thì bỏ qua), rồi chạy lại đúng lệnh vừa rồi.")
        return False
    print("→ Đã chặn 1 lần, giờ chỉ cảnh báo: dựng tiếp.")
    return True


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    loi, cost = review(sys.argv[1])
    if loi is None:
        print(f"Không soát được (${cost:.3f})")
        sys.exit(0)
    print("ĐẠT" if not loi else "\n".join("- " + x for x in loi), f"(${cost:.3f})")
    sys.exit(3 if loi else 0)
