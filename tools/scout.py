"""Marketing tiết kiệm token: script gom số liệu, tin xu hướng, bình luận; model rẻ tóm tắt (0 token Claude).

Anh giao 21/12/2026: "làm sao tiết kiệm token nhất, để dành token dựng video".
Model tóm tắt: Gemini API bản free nếu .env có GEMINI_API_KEY, không có/lỗi thì Qwen trên máy (Ollama).

  scout.py report     số liệu YouTube (Analytics + Data API) → docs/scout/report.md + brief "Số liệu"/"Bài thắng"
  scout.py trend      tin AI 7 ngày qua (Google News RSS) → docs/scout/trend.md + đầu mục "Xu hướng đáng làm"
  scout.py comments   bình luận YouTube chưa trả lời
  scout.py checked 41 42   Claude đã xử lý (làm loạt tiếp theo) các bài THẮNG này
  thêm --force để bỏ qua giờ chờ.

Dòng cuối in ra: "CLAUDE: <lý do>" khi cần Claude làm tiếp (quyết định/đăng/trả lời), "OK: <kết quả>" khi script đã đủ.
"""
import datetime as dt
import hashlib
import json
import os
import re
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
STATE = ROOT / "state/scout.json"
OUT = ROOT / "docs/scout"
BRIEF = ROOT / "memory/brief.md"
NOW = lambda: dt.datetime.now().replace(microsecond=0)  # noqa: E731
EVERY_H = {"report": 6, "trend": 12, "comments": 0}
OLLAMA = os.environ.get("OLLAMA_HOST", "http://127.0.0.1:11434")
QWEN = os.environ.get("SCOUT_QWEN", "qwen3:8b")
GROUPS = ["học tập/tiếng Anh", "email/tin nhắn", "Excel/bảng", "ảnh", "câu lệnh", "khác"]
# Xếp loại bài: upload.grade() — theo like + bình luận của người xem, KHÔNG theo view (anh chốt 23/12/2026).
# `giữ chân%` = engagedViews/views (API), gần giống "Ở lại xem" của Studio nhưng lệch thang → chỉ để đoán hook yếu/mạnh.


def env(k):
    if os.environ.get(k):
        return os.environ[k]
    f = ROOT / ".env"
    if f.exists():
        for ln in f.read_text(encoding="utf-8").splitlines():
            if ln.strip().startswith(k + "="):
                return ln.split("=", 1)[1].strip().strip('"')
    return None


def load():
    return json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {}


def save(st, keys):
    """Chỉ ghi các khoá của phần đang chạy: report/trend/comments chạy song song không đè nhau."""
    STATE.parent.mkdir(exist_ok=True)
    cur = load()
    cur.update({k: st[k] for k in keys if k in st})
    STATE.write_text(json.dumps(cur, ensure_ascii=False, indent=1), encoding="utf-8")


def post(url, body, headers=None, timeout=300):
    req = urllib.request.Request(url, json.dumps(body).encode(), {"Content-Type": "application/json", **(headers or {})})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())


def llm(prompt, want_json=False):
    """(câu trả lời, tên model). Gemini free trước, hỏng thì Qwen trên máy."""
    key = env("GEMINI_API_KEY")
    if key:
        model = env("GEMINI_MODEL") or "gemini-flash-latest"
        try:
            cfg = {"temperature": 0.3, **({"responseMimeType": "application/json"} if want_json else {})}
            r = post(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                     {"contents": [{"parts": [{"text": prompt}]}], "generationConfig": cfg},
                     {"x-goog-api-key": key}, timeout=120)
            return r["candidates"][0]["content"]["parts"][0]["text"], model
        except Exception as e:  # hết lượt free / lỗi mạng → Qwen
            print(f"(Gemini lỗi, dùng Qwen: {str(e)[:120]})", file=sys.stderr)
    r = post(f"{OLLAMA}/api/chat", {"model": QWEN, "think": False, "stream": False,
                                    **({"format": "json"} if want_json else {}),
                                    "options": {"num_ctx": 12288, "temperature": 0.3},
                                    "messages": [{"role": "user", "content": prompt}]})
    return r["message"]["content"], QWEN


def parse_json(text):
    m = re.search(r"[\[{].*[\]}]", text, re.S)
    return json.loads(m.group(0)) if m else None


def set_section(head, lines, mode="replace"):
    """Thay (hoặc chèn lên đầu, mode='top') nội dung mục '## <head>…' trong brief, giữ nguyên mục khác."""
    s = BRIEF.read_text(encoding="utf-8")
    m = re.search(rf"^## {re.escape(head)}[^\n]*\n(.*?)(?=^## |\Z)", s, re.S | re.M)
    block = "\n".join(lines) + "\n"
    if not m:
        s = s.rstrip("\n") + f"\n\n## {head}\n" + block
    elif mode == "top":
        body = re.sub(r"^- \[script[^\n]*\n(?:  [^\n]*\n)*", "", m.group(1), flags=re.M)   # bỏ khối script cũ
        s = s[:m.start(1)] + block + body + s[m.end(1):]
    else:
        s = s[:m.start()] + f"## {head}\n" + block + "\n" + s[m.end():]
    BRIEF.write_text(s, encoding="utf-8")


def due(st, kind, force):
    last = st.get(kind + "_at")
    if force or not last:
        return True
    return NOW() - dt.datetime.fromisoformat(last) >= dt.timedelta(hours=EVERY_H[kind])


# ---------------------------------------------------------------- số liệu
def titles():
    import upload as u
    out = {}
    for ln in u.calendar_rows():
        m = u.ROW.match(ln)
        if m:
            out[m.group(1)] = m.group(3).split("|")[0].strip()
    return out


def report(force=False):
    st = load()
    if not due(st, "report", force):
        return "OK", f"số liệu đã gom lúc {st['report_at'][11:16]}"
    import upload as u
    from googleapiclient.discovery import build
    ids = u.posted_ids()                                   # {video_id: số bài}
    if not ids:
        return "OK", "chưa có bài đăng"
    cr = u.creds()
    ya = build("youtubeAnalytics", "v2", credentials=cr, cache_discovery=False)
    yd = build("youtube", "v3", credentials=cr, cache_discovery=False)
    an = {}
    r = ya.reports().query(ids="channel==MINE", startDate="2026-12-01", endDate=dt.date.today().isoformat(),
                           metrics="views,engagedViews,shares,subscribersGained",
                           dimensions="video", filters="video==" + ",".join(ids)).execute()
    for row in r.get("rows", []):
        an[row[0]] = row[1:]
    live = u.reactions(yd, ids)                           # Analytics trễ ~2 ngày → view/like/bình luận lấy trực tiếp
    prev = st.get("views", {})
    tt = titles()
    groups = st.setdefault("groups", {})
    new = [ids[v] for v in ids if ids[v] not in groups]
    if new:                                                # phân nhóm đề tài 1 lần/bài bằng model rẻ
        ask = ("Xếp mỗi bài video sau vào ĐÚNG 1 nhóm trong danh sách: " + " · ".join(GROUPS) +
               '. Trả JSON {"<số bài>": "<nhóm>"}.\n' + "\n".join(f"{n}: {tt.get(n, '')}" for n in new))
        try:
            got = parse_json(llm(ask, want_json=True)[0]) or {}
            for n in new:
                g = next((v for k, v in got.items() if re.sub(r"\D", "", str(k)).lstrip("0") == n.lstrip("0")), None)
                g = next((x for x in GROUPS if g and (str(g).lower() in x.lower() or x.split("/")[0].lower() in str(g).lower())), None)
                if g:
                    groups[n] = g
        except Exception as e:
            print(f"(chưa phân nhóm được: {e})", file=sys.stderr)
    rows = []
    for v, n in sorted(ids.items(), key=lambda x: x[1]):
        a = an.get(v, [0] * 4)
        lv, likes, fans = live.get(v, (0, 0, 0))
        views = max(lv, int(a[0]))
        eng = round(100 * a[1] / a[0], 1) if a[0] else None
        rows.append({"n": n, "v": v, "views": views, "delta": views - prev.get(n, views), "eng": eng,
                     "shares": int(a[2]), "likes": likes, "cmt": fans, "react": likes + fans,
                     "rate": u.rate(views, likes + fans), "sub": int(a[3]),
                     "group": groups.get(n, "?"), "title": tt.get(n, "")})
    tot_v, tot_r = sum(x["views"] for x in rows), sum(x["react"] for x in rows)
    avg = u.rate(tot_v, tot_r)
    for x in rows:
        x["level"] = u.grade(x["views"], x["react"], avg)
    won = st.setdefault("won", {})                         # bài THẮNG Claude đã xử lý: {số: phản ứng lúc xử lý}
    need = [x for x in rows if x["level"] == "THẮNG" and x["react"] >= 2 * won.get(x["n"], 0)]
    rows.sort(key=lambda x: (-x["react"], -x["rate"], x["n"]))
    # ---- ghi bảng đầy đủ (Claude chỉ đọc khi cần) + mục brief ngắn
    OUT.mkdir(parents=True, exist_ok=True)
    gstat = {}
    for x in rows:
        g = gstat.setdefault(x["group"], [0, 0, 0])
        g[0] += x["views"]
        g[1] += x["react"]
        g[2] += 1
    by_group = " · ".join(f"{g} {u.rate(v, r):.2f}% ({r} phản ứng / {v} view, {k} bài)"
                          for g, (v, r, k) in sorted(gstat.items(), key=lambda kv: -u.rate(kv[1][0], kv[1][1])))
    cmts = sum(x["cmt"] for x in rows)
    total = f"{tot_r} phản ứng ({tot_r - cmts} like + {cmts} bình luận) / {tot_v} view = {avg:.2f}%"
    lines = [f"# Số liệu YouTube — script gom {NOW():%d/%m %H:%M} (0 token Claude)", "",
             f"Cả kênh: {total} · {len(rows)} bài. **Chấm bài theo phản ứng = like + bình luận của người xem** (đã bỏ bình luận "
             f"của chính kênh), không theo view. THẮNG = ≥ {u.WIN_REACT} phản ứng và tỉ lệ ≥ mức chung; ĐÁNG THỬ LẠI = "
             f"{u.RETRY_REACT} phản ứng, tỉ lệ ≥ mức chung; dưới {u.MIN_VIEWS} view chưa xếp loại. `giữ chân%` = engagedViews/views "
             "của API, chỉ để đoán hook (không bằng 'Ở lại xem' Studio).", "",
             "| # | like | bình luận | phản ứng% | xếp loại | view | +so lần trước | giữ chân% | chia sẻ | sub+ | nhóm | tiêu đề |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for x in rows:
        lines.append(f"| {x['n']} | {x['likes']} | {x['cmt']} | {x['rate']:.1f} | {x['level']} | {x['views']} | {x['delta']:+d} | "
                     f"{x['eng'] if x['eng'] is not None else '-'} | {x['shares']} | {x['sub']} | {x['group']} | {x['title'][:60]} |")
    lines += ["", "Phản ứng theo nhóm: " + by_group]
    (OUT / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    fmt = lambda x: f"bài {x['n']} ({x['likes']} like, {x['cmt']} bình luận / {x['views']} view)"  # noqa: E731
    pick = lambda lv: ", ".join(fmt(x) for x in rows if x["level"] == lv) or "chưa có"  # noqa: E731
    dead = sorted([x for x in rows if x["level"] == "KHÔNG PHẢN ỨNG"], key=lambda x: -x["views"])[:5]
    sec = [f"- Script gom {NOW():%d/%m %H:%M} (0 token), bảng đủ: `docs/scout/report.md`. Cả kênh: {total}.",
           "- THẮNG (theo like + bình luận): " + pick("THẮNG"),
           "- Đáng thử lại: " + pick("ĐÁNG THỬ LẠI"),
           "- Có view mà không ai phản ứng: " + (", ".join(fmt(x) for x in dead) or "không có"),
           "- Phản ứng theo nhóm: " + by_group]
    set_section("Số liệu", sec)
    if need:
        set_section("Bài thắng", [f"- Script {NOW():%d/%m %H:%M}: BÀI THẮNG MỚI chờ Claude làm loạt tiếp theo: "
                                  + ", ".join(fmt(x) for x in need)], mode="top")
    st["reacts"] = {x["n"]: x["react"] for x in rows}
    st["views"] = {x["n"]: x["views"] for x in rows}
    st["report_at"] = NOW().isoformat()
    save(st, ["views", "reacts", "report_at", "groups", "won"])
    if need:
        return "CLAUDE", "bài thắng mới theo like + bình luận: bài " + ", ".join(x["n"] for x in need)
    return "OK", f"đã cập nhật số liệu {len(rows)} bài, không có bài thắng mới"


# ---------------------------------------------------------------- xu hướng
FEEDS = [("Gemini", "vi"), ("ChatGPT", "vi"), ("Claude AI", "vi"), ("NotebookLM", "vi"), ("Copilot AI", "vi"),
         ("Gemini app new feature free", "en"), ("ChatGPT new feature free users", "en"),
         ("Claude Anthropic launches", "en"), ("NotebookLM new feature", "en"), ("Microsoft Copilot free feature", "en")]


def news():
    items = []
    for q, lang in FEEDS:
        loc = "hl=vi&gl=VN&ceid=VN:vi" if lang == "vi" else "hl=en-US&gl=US&ceid=US:en"
        url = f"https://news.google.com/rss/search?q={urllib.parse.quote(q + ' when:7d')}&{loc}"
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (rss reader)"})
            root = ET.fromstring(urllib.request.urlopen(req, timeout=20).read())
        except Exception as e:
            print(f"(RSS {q}: {e})", file=sys.stderr)
            continue
        for it in root.iter("item"):
            items.append({"t": (it.findtext("title") or "").strip(), "l": it.findtext("link") or "",
                          "d": (it.findtext("pubDate") or "")[5:16]})
            if sum(1 for x in items if x.get("q") == q) >= 8:
                break
            items[-1]["q"] = q
    return items


def trend(force=False):
    st = load()
    if not due(st, "trend", force):
        return "OK", f"xu hướng đã tra lúc {st['trend_at'][11:16]}"
    seen = set(st.get("seen", []))
    items = [x for x in news() if x["t"]]
    fresh = []
    for x in items:
        h = hashlib.md5(x["t"].lower().encode()).hexdigest()[:10]
        if h not in seen:
            seen.add(h)
            fresh.append(x)
    st["seen"] = list(seen)[-3000:]
    st["trend_at"] = NOW().isoformat()
    if not fresh:
        save(st, ['seen', 'trend_at'])
        return "OK", "không có tin AI mới"
    have = "; ".join(t[:70] for t in titles().values())
    ask = f"""Em là trợ lý tra xu hướng cho kênh YouTube Shorts tiếng Việt "Dev · AI Dùng Ngay": mỗi bài 1 mẹo dùng AI \
(ChatGPT, Gemini, Claude, Copilot, NotebookLM…) làm ngay được, cho người Việt bình thường (học sinh, dân văn phòng).
Từ các tin đánh số dưới đây, chọn 2 đến 4 tin nói về TÍNH NĂNG MỚI của app AI mà người dùng thường mở ra thử được \
(ưu tiên bản miễn phí). Bỏ tin tài chính, kiện tụng, nhân sự, nhận định chung chung, tính năng chỉ cho doanh nghiệp \
hoặc lập trình viên. Nhiều tin cùng nói 1 tính năng thì chỉ chọn 1. Tránh trùng các bài kênh đã có: {have[:2000]}
Trả JSON: {{"tin": [{{"so": <số thứ tự tin>, "ten": "<tên tính năng, ngắn>", "vi_sao": "<vì sao hợp kênh, 1 câu tiếng Việt>", \
"mien_phi_vn": "có|không|chưa rõ", "y_tuong": "<1 ý video Shorts cụ thể người xem làm theo được>"}}]}}. \
Chỉ dùng điều có trong tiêu đề, không bịa thêm.

TIN:
""" + "\n".join(f"{i}. {x['t'][:130]} ({x['d']})" for i, x in enumerate(fresh[:70], 1))
    try:
        text, model = llm(ask, want_json=True)
        picks = (parse_json(text) or {}).get("tin", [])
    except Exception as e:
        save(st, ['seen', 'trend_at'])
        return "OK", f"tra được {len(fresh)} tin mới nhưng model tóm tắt lỗi: {e}"
    ok = []
    for p in picks:                                        # số tin bịa → bỏ; link lấy từ tin thật, không để model chép
        try:
            p["link"] = fresh[int(p["so"]) - 1]["l"]
        except (KeyError, ValueError, TypeError, IndexError):
            continue
        if p.get("ten") and int(p["so"]) <= min(70, len(fresh)):
            ok.append(p)
    picks = ok[:4]
    OUT.mkdir(parents=True, exist_ok=True)
    md = [f"# Tin AI mới — script tra {NOW():%d/%m %H:%M} (Google News 7 ngày, tóm bằng {model}, 0 token Claude)", "",
          "Model rẻ chọn từ TIÊU ĐỀ tin, CHƯA kiểm: trước khi làm bài phải tự thử tính năng bằng Chrome.", ""]
    md += [f"- **{p['ten']}** ({p.get('mien_phi_vn', '?')} free VN) — {p.get('vi_sao', '')} Ý video: {p.get('y_tuong', '')} — {p['link']}"
           for p in picks] or ["- Không có tin nào hợp kênh."]
    md += ["", f"## Toàn bộ {len(fresh)} tiêu đề mới", ""] + [f"- {x['t'][:150]} ({x['d']})" for x in fresh[:70]]
    (OUT / "trend.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    if picks:
        set_section("Xu hướng đáng làm", [f"- [script {NOW():%d/%m %H:%M}, {model}, chưa kiểm] "
                                          + " · ".join(f"{p['ten']} ({p.get('mien_phi_vn', '?')} free VN)" for p in picks)
                                          + " — chi tiết `docs/scout/trend.md`"], mode="top")
    save(st, ['seen', 'trend_at'])
    return "OK", f"{len(fresh)} tin mới, chọn {len(picks)} xu hướng ({model})"


# ---------------------------------------------------------------- bình luận
def comments(force=False):
    import contextlib
    import io
    import upload as u
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        u.comments(50)
    got = [ln for ln in buf.getvalue().splitlines() if ln.strip()]
    st = load()
    st["comments_at"] = NOW().isoformat()
    save(st, ["comments_at"])
    if got:
        return "CLAUDE", f"{len(got)} bình luận YouTube chưa trả lời"
    return "OK", "YouTube không có bình luận mới chưa trả lời"


def checked(*nums):
    """Claude đã xử lý các bài THẮNG này → không gắn cờ lại tới khi số phản ứng gấp đôi."""
    st = load()
    for n in nums:
        n = f"{int(n):02d}"
        st.setdefault("won", {})[n] = st.get("reacts", {}).get(n, 0)
    save(st, ["won"])
    print("OK: đã ghi nhận bài " + ", ".join(nums))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if args[:1] == ["checked"]:
        return checked(*args[1:])
    force = "--force" in sys.argv
    fn = {"report": report, "trend": trend, "comments": comments}
    if not args or args[0] not in fn:
        sys.exit(__doc__)
    verdict, why = fn[args[0]](force)
    print(f"{verdict}: {why}")


if __name__ == "__main__":
    main()
