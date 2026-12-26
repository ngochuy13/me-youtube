"""Đăng / hẹn giờ Shorts và đọc số liệu qua YouTube Data API + Analytics API.

  login                       (ANH tự chạy 1 lần) mở trình duyệt để đăng nhập + cấp quyền → token.json
  check                       token còn hợp lệ? in tên kênh. Agent chạy lệnh này đầu mỗi lần.
  upload <kịch-bản.md> [now]  đăng output/<tên>.mp4: hẹn giờ theo content/calendar.md; `now` → công khai ngay
  publish <NN>                bài đã hẹn giờ → công khai ngay (cập nhật lịch)
  stats                       số liệu các bài đã đăng (lượt xem, chia sẻ, % xem, sub mới)
  comments [n]                bình luận mới chưa trả lời (mặc định 20)
  reply <comment_id> <nội dung>
  meta <video_id> [title|desc <nội dung | @tệp>]   xem / sửa tiêu đề, mô tả video đã đăng (tối ưu bài cũ)
  chrome <kịch-bản.md> [now]  token hỏng → kiểm tra như upload + in tiêu đề/mô tả/giờ để đăng qua YouTube Studio
                              trên Chrome (playbooks/dang-youtube-chrome.md). Không cần token.
  mark <NN> <link> [now]      ghi vào lịch bài vừa đăng qua Chrome

Agent KHÔNG BAO GIỜ chạy `login`. Token hỏng → báo anh, vẫn đăng tiếp qua Chrome (lệnh `chrome`).
"""
import datetime as dt
import json
import re
import sys
from pathlib import Path

from google.auth.exceptions import RefreshError
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from googleapiclient.http import MediaFileUpload

sys.path.insert(0, str(Path(__file__).parent))
from make_video import parse  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SECRET, TOKEN = ROOT / "client_secret.json", ROOT / "token.json"
CALENDAR = ROOT / "content/calendar.md"
SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube.force-ssl",      # đọc kênh + trả lời bình luận
    "https://www.googleapis.com/auth/yt-analytics.readonly",  # lượt chia sẻ, % xem
]
TZ = dt.timezone(dt.timedelta(hours=7))


def die(msg, code=2):
    print(f"DỪNG: {msg}")
    sys.exit(code)


def creds():
    if not TOKEN.exists():
        die("chưa có token.json — anh cần chạy `upload.py login`.")
    c = Credentials.from_authorized_user_file(str(TOKEN), SCOPES)
    if not c.valid:
        try:
            c.refresh(Request())
        except RefreshError:
            die("token hết hạn/bị thu hồi — anh cần chạy lại `upload.py login`.")
        TOKEN.write_text(c.to_json(), encoding="utf-8")
    return c


def yt():
    return build("youtube", "v3", credentials=creds(), cache_discovery=False)


def login():
    from google_auth_oauthlib.flow import InstalledAppFlow
    if not SECRET.exists():
        die("thiếu client_secret.json ở gốc repo (xem playbooks/upload-youtube.md).")
    c = InstalledAppFlow.from_client_secrets_file(str(SECRET), SCOPES).run_local_server(port=0)
    TOKEN.write_text(c.to_json(), encoding="utf-8")
    print("Đã lưu token.json")


def check():
    r = yt().channels().list(part="snippet,statistics", mine=True).execute()
    ch = r["items"][0]
    print(f"OK kênh: {ch['snippet']['title']} ({ch['id']}) · {ch['statistics'].get('subscriberCount', '?')} sub")


# ---------- lịch ----------
ROW = re.compile(r"^\| (\d+) \| (\d\d/\d\d/\d{4} \d\d:\d\d) \|(.*)\|([^|]*)\|([^|]*)\|$")


def calendar_rows():
    return CALENDAR.read_text(encoding="utf-8").splitlines()


def find_row(num):
    for i, ln in enumerate(calendar_rows()):
        m = ROW.match(ln)
        if m and m.group(1) == num:
            return i, m
    die(f"không thấy bài {num} trong lịch.")


def set_row(num, status, note, date=None):
    lines = calendar_rows()
    i, m = find_row(num)
    lines[i] = f"| {m.group(1)} | {date or m.group(2)} |{m.group(3)}| {status} | {note} |"
    CALENDAR.write_text("\n".join(lines) + "\n", encoding="utf-8")


# ---------- đăng ----------
def no_angle(s):
    """YouTube từ chối tiêu đề/mô tả có dấu < > (lỗi 400, bài 95 26/12/2026): <câu hỏi> → [câu hỏi], dấu lẻ → ‹ ›."""
    return re.sub(r"<([^<>\s][^<>\n]*)>", r"[\1]", s).replace("<", "‹").replace(">", "›")


def compose(script):
    """Tiêu đề + mô tả đúng như sẽ đăng (nghiệm thu trong pipeline.py đọc cùng bản này)."""
    script = Path(script)
    meta, scenes = parse(script.read_text(encoding="utf-8"))
    video = ROOT / "output" / f"{script.stem}.mp4"
    info_f = video.with_suffix(".json")
    info = json.loads(info_f.read_text(encoding="utf-8")) if info_f.exists() else {}
    ai_voice, long = info.get("ai_voice", True), info.get("long", False)
    prompt = next((s["prompt"] for s in scenes if s["prompt"]), "")
    title = meta["title"][:100]
    desc = meta.get("description", "")
    if long:                            # video dài: đủ mọi câu lệnh, không chỉ câu đầu
        prompt = "\n\n".join(s["prompt"] for s in scenes if s["prompt"])
    if prompt:
        desc += f"\n\nCâu lệnh mẫu:\n{prompt}"
    ch = info.get("chapters") or []
    if long and len(ch) >= 3:
        if ch[0][0] != 0:
            ch = [[0, "Mở đầu"]] + ch
        desc += "\n\n" + "\n".join(f"{t // 60}:{t % 60:02d} {n}" for t, n in ch)
    desc += f"\n\nCông cụ: {meta.get('tool', '')} · kiểm tra {meta['tested']}\n{meta.get('tags', '#Shorts')}"
    return dict(ai_voice=ai_voice, long=long, title=no_angle(title), desc=no_angle(desc),
                tags=[t.lstrip("#") for t in meta.get("tags", "").split()])


def prepare(script, now=""):
    """Mọi bước kiểm tra + soạn tiêu đề/mô tả, KHÔNG gọi API (dùng chung cho đăng qua API và qua Chrome)."""
    now = now == "now"
    script = Path(script)
    meta, _ = parse(script.read_text(encoding="utf-8"))
    num = script.stem.split("-", 1)[0]
    video = ROOT / "output" / f"{script.stem}.mp4"
    if not video.exists():
        die(f"chưa có {video.name} — chạy make_video.py trước.")
    from render import OLD_STYLE, style_ok
    if not style_ok(script):
        die(OLD_STYLE, 1)
    from qa_video import passed
    ok, why = passed(script)
    if not ok:
        die(f"chưa qua kiểm tra video: {why}.")
    from pipeline import approved            # 24/12/2026: mọi video phải qua nghiệm thu, kể cả đăng qua Chrome
    if not approved(script):
        die(f"bản này chưa nghiệm thu: chạy `pipeline.py add {script}` (tự nghiệm thu rồi tự đăng), "
            f"hoặc đã tự xem kỹ video thì `pipeline.py duyet {num}`.")
    if meta.get("tested", "").upper().startswith("CHƯA") or not meta.get("tested"):
        die("kịch bản chưa ghi ngày thử mẹo (tested:) — luật chất lượng: không đăng.")
    _, m = find_row(num)
    status = m.group(4).strip()
    if status in ("đã hẹn giờ", "đã đăng"):
        die(f"bài {num} đã ở trạng thái '{status}' — không đăng lại.", 0)
    when = dt.datetime.strptime(m.group(2), "%d/%m/%Y %H:%M").replace(tzinfo=TZ)
    if now:
        when = dt.datetime.now(TZ)
    elif when <= dt.datetime.now(TZ) + dt.timedelta(minutes=15):
        die(f"giờ đăng {m.group(2)} đã qua/quá sát — báo anh chọn giờ mới.")

    return dict(num=num, script=script, video=video, now=now, when=when, slot=m.group(2), **compose(script))


def chrome(script, now=""):
    """Token API hỏng → in sẵn mọi thứ để đăng tay qua YouTube Studio trên Chrome (playbooks/dang-youtube-chrome.md)."""
    p = prepare(script, now)
    thumb = p["video"].with_name(f"{p['script'].stem}-thumb.png")
    print(json.dumps({
        "bai": p["num"], "tep_video": str(p["video"]), "anh_bia": str(thumb) if p["long"] and thumb.exists() else None,
        "tieu_de": p["title"], "mo_ta": p["desc"], "the": ", ".join(p["tags"]),
        "che_do": "Công khai ngay" if p["now"] else "Lên lịch",
        "ngay": p["when"].strftime("%d/%m/%Y"), "gio": p["when"].strftime("%H:%M"),
        "nhan_noi_dung_thay_doi": "Có" if p["ai_voice"] else "Không",
        "danh_cho_tre_em": "Không", "danh_muc": "Giáo dục", "dang": "video dài" if p["long"] else "Shorts",
        "xong_thi_chay": f"upload.py mark {p['num']} <link video> {'now' if p['now'] else ''}".strip(),
    }, ensure_ascii=False, indent=1))


def mark(num, url, now=""):
    """Ghi vào lịch bài đã đăng qua Chrome (giống upload() ghi sau khi đăng qua API)."""
    _, m = find_row(num)
    if m.group(4).strip() in ("đã hẹn giờ", "đã đăng"):
        die(f"bài {num} đã ở trạng thái '{m.group(4).strip()}' — không ghi đè.", 0)
    if now == "now":
        set_row(num, "đã đăng", f"{url} · YT qua Chrome", dt.datetime.now(TZ).strftime("%d/%m/%Y %H:%M"))
    else:
        set_row(num, "đã hẹn giờ", f"{url} · YT qua Chrome")
    print(f"Đã ghi lịch bài {num}: {url}")


def upload(script, now=""):
    p = prepare(script, now)
    num, video, now, when, ai_voice, long = p["num"], p["video"], p["now"], p["when"], p["ai_voice"], p["long"]
    script = p["script"]
    body = {
        "snippet": {
            "title": p["title"], "description": p["desc"], "categoryId": "27",  # Education
            "defaultLanguage": "vi", "defaultAudioLanguage": "vi", "tags": p["tags"],
        },
        "status": {
            "privacyStatus": "public" if now else "private",
            **({} if now else {"publishAt": when.isoformat()}),
            "selfDeclaredMadeForKids": False,
            "containsSyntheticMedia": ai_voice,   # giọng AI → bật nhãn; giọng anh thu → tắt
        },
    }
    try:
        req = yt().videos().insert(part="snippet,status", body=body,
                                   media_body=MediaFileUpload(str(video), chunksize=-1, resumable=True))
        resp = None
        while resp is None:
            _, resp = req.next_chunk()
    except HttpError as e:
        die(f"API lỗi {e.status_code}: {e.reason} — ghi nhật ký, không thử lại liên tục.")
    url = f"https://youtube.com/{'watch?v=' if long else 'shorts/'}{resp['id']}"
    thumb = video.with_name(f"{script.stem}-thumb.png")
    if long and thumb.exists():
        try:
            yt().thumbnails().set(videoId=resp["id"], media_body=MediaFileUpload(str(thumb))).execute()
        except HttpError as e:
            print(f"CẢNH BÁO: chưa đặt được ảnh bìa ({e.status_code}) — kênh cần xác minh số điện thoại.")
    if now:
        set_row(num, "đã đăng", url, when.strftime("%d/%m/%Y %H:%M"))
        print(f"Đã đăng công khai: {url} · nhãn AI: {'bật' if ai_voice else 'tắt'}")
    else:
        set_row(num, "đã hẹn giờ", url)
        print(f"Đã hẹn giờ {p['slot']}: {url} · nhãn AI: {'bật' if ai_voice else 'tắt'}")


def publish(num):
    _, m = find_row(num)
    if m.group(4).strip() != "đã hẹn giờ":
        die(f"bài {num} đang '{m.group(4).strip()}', không phải 'đã hẹn giờ'.", 0)
    vid = re.search(r"(?:shorts/|v=)([\w-]{11})", m.group(5))
    if not vid:
        die(f"bài {num} không có link video trong lịch.")
    vid = vid.group(1)
    cur = yt().videos().list(part="status", id=vid).execute()["items"][0]["status"]
    st = {"privacyStatus": "public", "selfDeclaredMadeForKids": False,
          "containsSyntheticMedia": cur.get("containsSyntheticMedia", True)}
    yt().videos().update(part="status", body={"id": vid, "status": st}).execute()
    set_row(num, "đã đăng", m.group(5).strip(), dt.datetime.now(TZ).strftime("%d/%m/%Y %H:%M"))
    print(f"Đã công khai bài {num}: {m.group(5).strip()} · nhãn AI: {'bật' if st['containsSyntheticMedia'] else 'tắt'}")


# ---------- số liệu & bình luận ----------
def posted_ids():
    ids = {}
    for ln in calendar_rows():
        m = ROW.match(ln)
        if m:
            v = re.search(r"shorts/([\w-]{11})", m.group(5))
            if v:
                ids[v.group(1)] = m.group(1)
    return ids


MIN_VIEWS = 100     # dưới mức này không kết luận bài thắng/thua
# Chấm bài theo PHẢN ỨNG = like + người bình luận (anh chốt 23/12/2026: không chấm theo view).
WIN_REACT, RETRY_REACT = 3, 2


def reactions(y, vids):
    """{video: (view, like, số NGƯỜI XEM đã bình luận)} — số trực tiếp; bỏ bình luận của chính kênh (vd. bình luận ghim)."""
    ch = y.channels().list(part="id", mine=True).execute()["items"][0]["id"]
    fans, tok = {}, None
    while True:
        r = y.commentThreads().list(part="snippet", allThreadsRelatedToChannelId=ch, maxResults=100, pageToken=tok).execute()
        for t in r.get("items", []):
            s = t["snippet"]["topLevelComment"]["snippet"]
            who = s.get("authorChannelId", {}).get("value") or s.get("authorDisplayName")
            if who != ch:
                fans.setdefault(s.get("videoId"), set()).add(who)
        tok = r.get("nextPageToken")
        if not tok:
            break
    out, vids = {}, list(vids)
    for i in range(0, len(vids), 50):
        for it in y.videos().list(part="statistics", id=",".join(vids[i:i + 50])).execute().get("items", []):
            s = it["statistics"]
            out[it["id"]] = (int(s.get("viewCount", 0)), int(s.get("likeCount", 0)), len(fans.get(it["id"], ())))
    return out


def rate(views, react):
    """Tỉ lệ phản ứng: % người xem có like/bình luận."""
    return 100 * react / views if views else 0.0


def grade(views, react, avg):
    """Xếp loại 1 bài. avg = tỉ lệ phản ứng chung của kênh (tổng phản ứng / tổng view), để bài nhiều view không tự thắng."""
    if views < MIN_VIEWS:
        return "chưa đủ mẫu"
    if not react:
        return "KHÔNG PHẢN ỨNG"
    if rate(views, react) >= avg:
        if react >= WIN_REACT:
            return "THẮNG"
        if react >= RETRY_REACT:
            return "ĐÁNG THỬ LẠI"
    return "thường"


def stats():
    ids = posted_ids()
    if not ids:
        print("Chưa có bài nào đã đăng.")
        return
    ya = build("youtubeAnalytics", "v2", credentials=creds(), cache_discovery=False)
    r = ya.reports().query(
        ids="channel==MINE", startDate="2026-12-01", endDate=dt.date.today().isoformat(),
        metrics="views,shares,averageViewPercentage,subscribersGained",
        dimensions="video", filters="video==" + ",".join(ids),
    ).execute()
    an = {x[0]: x[1:] for x in r.get("rows", [])}      # Analytics trễ 1–2 ngày: bài mới chưa có → "-"
    live = reactions(yt(), ids)
    avg = rate(sum(x[0] for x in live.values()), sum(x[1] + x[2] for x in live.values()))
    rows = sorted(live.items(), key=lambda x: -(x[1][1] + x[1][2]))
    print("# | like | bình luận (người xem) | phản ứng% | xếp loại | xem | chia sẻ | %xem | sub+ | Shorts% | Tìm%")
    for v, (views, likes, fans) in rows:
        shorts = search = "-"
        a = an.get(v)
        if a and a[0] >= 50:    # ít view thì tỉ lệ nguồn không có nghĩa, khỏi hỏi API
            src = dict(ya.reports().query(
                ids="channel==MINE", startDate="2026-12-01", endDate=dt.date.today().isoformat(),
                metrics="views", dimensions="insightTrafficSourceType", filters="video==" + v,
            ).execute().get("rows", []))
            total = sum(src.values()) or 1
            shorts, search = (round(100 * src.get(k, 0) / total) for k in ("SHORTS", "YT_SEARCH"))
        more = " | ".join(str(round(x, 1)) for x in a[1:]) if a else "- | - | -"
        print(f"{ids[v]} | {likes} | {fans} | {rate(views, likes + fans):.1f} | {grade(views, likes + fans, avg)} | "
              f"{views} | {more} | {shorts} | {search}")
    print(f"Phản ứng chung của kênh: {avg:.2f}% người xem. THẮNG = ≥ {WIN_REACT} like+bình luận và tỉ lệ ≥ mức chung "
          f"(cần ≥ {MIN_VIEWS} view mới xếp loại).")


def comments(n=20):
    ch = yt().channels().list(part="id", mine=True).execute()["items"][0]["id"]
    r = yt().commentThreads().list(part="snippet", allThreadsRelatedToChannelId=ch,
                                   maxResults=min(int(n), 50), order="time").execute()
    for t in r.get("items", []):
        if t["snippet"]["totalReplyCount"]:
            continue
        c = t["snippet"]["topLevelComment"]
        s = c["snippet"]
        if s.get("authorChannelId", {}).get("value") == ch:
            continue  # bình luận kênh tự đăng (vd. ghim giới thiệu) — không tính là bình luận chờ trả lời
        print(f"{c['id']} | {s['videoId']} | {s['authorDisplayName']}: {s['textOriginal'][:200]}")


def reply(cid, *words):
    text = " ".join(words)
    yt().comments().insert(part="snippet", body={"snippet": {"parentId": cid, "textOriginal": text}}).execute()
    print("Đã trả lời", cid)


def meta(vid, field=None, *words):
    v = yt().videos().list(part="snippet", id=vid).execute()["items"]
    if not v:
        die(f"Không thấy video {vid}")
    sn = v[0]["snippet"]
    if not field:
        print(f"TIÊU ĐỀ: {sn['title']}" + chr(10) + "MÔ TẢ:" + chr(10) + sn['description'])
        return
    text = " ".join(words)
    if text.startswith("@"):
        text = Path(text[1:]).read_text(encoding="utf-8").strip()
    key = {"title": "title", "desc": "description"}[field]
    if key == "title" and len(text) > 100:
        die("Tiêu đề > 100 ký tự")
    sn[key] = text
    keep = {k: sn[k] for k in ("title", "description", "categoryId", "tags", "defaultLanguage") if k in sn}
    yt().videos().update(part="snippet", body={"id": vid, "snippet": keep}).execute()
    print(f"Đã sửa {field} của {vid}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    cmd, *args = sys.argv[1:] or ["-h"]
    fn = {"login": login, "check": check, "upload": upload, "publish": publish, "stats": stats,
          "comments": comments, "reply": reply, "meta": meta,
          "chrome": chrome, "mark": mark}.get(cmd)
    if not fn:
        sys.exit(__doc__)
    try:
        fn(*args)
    except HttpError as e:
        die(f"API lỗi {e.status_code}: {e.reason}")
