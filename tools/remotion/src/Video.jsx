import {
  AbsoluteFill, Audio, Easing, Img, OffthreadVideo, Series, interpolate, spring, staticFile,
  useCurrentFrame, useVideoConfig,
} from "remotion";

const FPS = 30;
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" };

// ---------- nền + đầu trang (liền mạch giữa các cảnh) ----------
const Background = ({ t }) => {
  const f = useCurrentFrame();
  const { width: W, height: H } = useVideoConfig();
  const blob = (col, x, y, r, k) => (
    <div style={{
      position: "absolute", width: r * 2, height: r * 2, borderRadius: "50%", background: col,
      left: x - r + Math.sin(f / 90 + k) * 60, top: y - r + Math.cos(f / 110 + k) * 80,
      opacity: t.dark ? 0.16 : 0.13, filter: "blur(120px)",
    }} />
  );
  return (
    <AbsoluteFill style={{ background: `linear-gradient(180deg, ${t.bg} 0%, ${t.bg2} 100%)`, overflow: "hidden" }}>
      {blob(t.a1, W * 0.05, H * 0.3, W * 0.45, 0)}
      {blob(t.a2, W * 0.95, H * 0.75, W * 0.4, 2)}
    </AbsoluteFill>
  );
};

const Header = ({ t, brand, starts, total, long }) => {
  const f = useCurrentFrame();
  const { width: W, durationInFrames } = useVideoConfig();
  const M = long ? 90 : 90, top = long ? 60 : 130;
  const idx = starts.filter((s) => s <= f).length - 1;
  const prog = f / durationInFrames;
  const center = t.align === "center";
  const label = { fontFamily: t.font, fontWeight: 700, fontSize: 40, letterSpacing: 2 };
  if (t.head === "pill") {
    return (
      <div style={{ position: "absolute", left: M, top, display: "flex", flexDirection: "column", gap: 18 }}>
        <div style={{ ...label, background: t.a1, color: t.bg, padding: "10px 28px", borderRadius: 40, alignSelf: "flex-start" }}>{brand}</div>
        <div style={{ display: "flex", gap: 14, marginLeft: 6 }}>
          {Array.from({ length: total }).map((_, i) => (
            <div key={i} style={{ width: 18, height: 18, borderRadius: 9, background: i <= idx ? t.a2 : t.box,
              transform: `scale(${i === idx ? 1.35 : 1})` }} />
          ))}
        </div>
      </div>
    );
  }
  const barW = W - 2 * M;
  return (
    <div style={{ position: "absolute", left: M, top, width: barW }}>
      <div style={{ ...label, color: t.a1, textAlign: center ? "center" : "left" }}>{brand}</div>
      {t.head === "line" ? (
        <div style={{ marginTop: 22, height: 8, borderRadius: 4, background: t.box }}>
          <div style={{ width: `${prog * 100}%`, height: 8, borderRadius: 4, background: t.a1 }} />
        </div>
      ) : (
        <div style={{ marginTop: 22, display: "flex", gap: 8 }}>
          {Array.from({ length: total }).map((_, i) => {
            const s = starts[i], e = starts[i + 1] ?? durationInFrames;
            const p = interpolate(f, [s, e], [0, 1], clamp);
            return (
              <div key={i} style={{ flex: 1, height: 8, background: t.box, borderRadius: 2 }}>
                <div style={{ width: `${p * 100}%`, height: 8, background: t.a1, borderRadius: 2 }} />
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
};

// ---------- hiệu ứng vào ----------
// first = cảnh mở đầu: KHÔNG được trống ở khung 0 (người lướt Shorts quyết định trong ~1 giây,
// khung đầu trống làm 91,6% lướt qua — bài 04, 10/12/2026). Hiện đủ ngay, chỉ "đập" nhẹ cho có chuyển động.
const useEnter = (delay, anim, first) => {
  const f = useCurrentFrame();
  if (first) {
    const k = interpolate(f, [0, 8, 16], [1.06, 0.98, 1], clamp);
    return { opacity: 1, transform: `scale(${k})` };
  }
  const s = spring({ frame: f - delay, fps: FPS, config: { damping: 14, mass: 0.7 } });
  const o = interpolate(f - delay, [0, 6], [0, 1], clamp);
  const tr = anim === "left" ? `translateX(${(1 - s) * -80}px)`
    : anim === "scale" ? `scale(${0.85 + 0.15 * s})`
    : `translateY(${(1 - s) * 60}px)`;
  return { opacity: o, transform: tr };
};

const Line = ({ ln, i, t, anim, first, last, at }) => {
  const st = useEnter(at != null ? 2 + Math.round(at * FPS) : last ? i * 2 : 4 + i * 5, anim, first);
  let size = 64, color = t.fg, weight = 700, s = ln;
  if (ln.startsWith("! ")) { size = 92; color = t.a2; s = ln.slice(2); }
  else if (ln.startsWith("> ")) { size = 110; color = t.a1; s = ln.slice(2); }
  if (first) size = Math.round(size * 1.3); // hook: chữ to chiếm nửa trên màn hình
  else if (last) size = Math.round(size * 1.15); // cảnh kết: chữ to, hiện gần như ngay
  else if (ln.startsWith('"')) weight = 400;
  return (
    <div style={{ ...st, fontFamily: t.font, fontWeight: weight, fontSize: size, color, lineHeight: 1.22,
      marginBottom: size * 0.45, textAlign: t.align }}>{s}</div>
  );
};

// ---------- cửa sổ trình duyệt chứa ảnh/clip màn hình ----------
const Window = ({ t, clip, isImage, anim, maxW, maxH, first }) => {
  const f = useCurrentFrame();
  const st = useEnter(10, anim === "scale" ? "scale" : "up", first);
  const zoom = isImage ? interpolate(f, [0, 300], [1, 1.07], clamp) : 1;
  const chrome = t.dark ? "#2A2D36" : "#E5E7EB";
  return (
    <div style={{ ...st, maxWidth: maxW, alignSelf: "center", borderRadius: 24, overflow: "hidden", background: chrome,
      boxShadow: `0 30px 60px rgba(0,0,0,${t.dark ? 0.55 : 0.25})` }}>
      <div style={{ height: 54, display: "flex", alignItems: "center", gap: 16, paddingLeft: 28 }}>
        {["#FF5F57", "#FEBC2E", "#28C840"].map((c) => (
          <div key={c} style={{ width: 18, height: 18, borderRadius: 9, background: c }} />
        ))}
      </div>
      <div style={{ overflow: "hidden", margin: "0 4px 4px", borderRadius: "0 0 20px 20px", lineHeight: 0 }}>
        {isImage ? (
          <Img src={staticFile(clip)} style={{ maxWidth: maxW - 8, maxHeight: maxH - 62, objectFit: "contain",
            transform: `scale(${zoom})`, transformOrigin: "50% 30%" }} />
        ) : (
          <OffthreadVideo src={staticFile(clip)} muted style={{ maxWidth: maxW - 8, maxHeight: maxH - 62 }} />
        )}
      </div>
    </div>
  );
};

// ---------- cửa sổ ảnh "sống": đổi góc nhìn mỗi ~4 giây (hoặc theo PHÓNG: trong kịch bản) ----------
const AUTO_FOCUS = [[0.5, 0, 1], [0.25, 0.35, 1.5], [0.7, 0.75, 1.5], [0.5, 0.5, 1.15]];

const textHeight = (lines, W) => lines.reduce((sum, ln) => {
  const size = ln.startsWith("> ") ? 110 : ln.startsWith("! ") ? 92 : 64;
  const rows = Math.ceil((ln.replace(/^[!>] /, "").length * size * 0.62) / W);
  return sum + rows * size * 1.22 + size * 0.45;
}, 0);

const LiveWindow = ({ t, sc, anim, maxW, maxH }) => {
  const f = useCurrentFrame();
  const st = useEnter(6, anim === "scale" ? "scale" : "up");
  const n = Math.max(2, Math.round(sc.dur / 4));
  const stops = sc.focus?.length ? sc.focus : Array.from({ length: n }, (_, i) => AUTO_FOCUS[i % AUTO_FOCUS.length]);
  const step = (sc.dur * FPS) / stops.length;
  const k = Math.min(Math.floor(f / step), stops.length - 1);
  const prev = stops[Math.max(k - 1, 0)], cur = stops[k];
  const mv = k === 0 ? 1 : interpolate(f - k * step, [0, 18], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const at = (j) => prev[j] + (cur[j] - prev[j]) * mv;
  // ảnh dọc/nhỏ: thu bề ngang khung để không phóng vỡ ảnh
  const bw = Math.min(maxW - 8, sc.imgW * 1.6), ih = (bw * sc.imgH) / sc.imgW, bh = Math.min(maxH - 62, ih);
  const z = at(2) * interpolate(f, [0, sc.dur * FPS], [1, 1.06], clamp);
  const tx = Math.min(0, Math.max(bw - bw * z, bw / 2 - at(0) * bw * z));
  const ty = Math.min(0, Math.max(bh - ih * z, bh / 2 - at(1) * ih * z));
  return (
    <div style={{ ...st, alignSelf: "center", borderRadius: 24, overflow: "hidden", background: t.dark ? "#2A2D36" : "#E5E7EB",
      boxShadow: `0 30px 60px rgba(0,0,0,${t.dark ? 0.55 : 0.25})` }}>
      <div style={{ height: 54, display: "flex", alignItems: "center", gap: 16, paddingLeft: 28 }}>
        {["#FF5F57", "#FEBC2E", "#28C840"].map((c) => (
          <div key={c} style={{ width: 18, height: 18, borderRadius: 9, background: c }} />
        ))}
      </div>
      <div style={{ position: "relative", width: bw, height: bh, overflow: "hidden", margin: "0 4px 4px", borderRadius: "0 0 20px 20px" }}>
        <Img src={staticFile(sc.clip)} style={{ position: "absolute", left: 0, top: 0, width: bw, height: ih,
          transformOrigin: "0 0", transform: `translate(${tx}px, ${ty}px) scale(${z})` }} />
      </div>
    </div>
  );
};

// ---------- câu lệnh mẫu: gõ chữ từng ký tự ----------
const Prompt = ({ t, text, anim, dur, label }) => {
  const f = useCurrentFrame();
  const head = useEnter(2, anim);
  const box = useEnter(8, "scale");
  const typeEnd = Math.min(14 + text.length * 0.6, dur * FPS * 0.4);
  const n = Math.round(interpolate(f, [14, typeEnd], [0, text.length], clamp));
  const caret = f < typeEnd + 20 && Math.floor(f / 8) % 2 === 0;
  return (
    <div>
      <div style={{ ...head, fontFamily: t.font, fontWeight: 700, fontSize: 52, color: t.a2, marginBottom: 40,
        textAlign: t.align }}>{label || "CÂU LỆNH MẪU · chụp lại"}</div>
      <div style={{ ...box, background: t.box, color: t.boxfg, border: `4px solid ${t.a1}`, borderRadius: 28,
        padding: 50, fontFamily: t.font, fontSize: 50, lineHeight: 1.36, whiteSpace: "pre-wrap",
        boxShadow: `14px 14px 0 ${t.bg2}` }}>
        {text.slice(0, n)}
        <span style={{ opacity: caret ? 1 : 0, color: t.a1 }}>▍</span>
      </div>
    </div>
  );
};

// ---------- phụ đề chạy theo lời đọc ----------
const chunks = (voice, speech) => {
  const words = voice.split(/\s+/).filter(Boolean);
  if (!words.length) return [];
  const w = words.map((x) => x.length + 2);
  const sum = w.reduce((a, b) => a + b, 0);
  let t0 = 0.15;
  const timed = words.map((x, i) => { const s = t0; t0 += ((speech - 0.15) * w[i]) / sum; return { x, s, e: t0 }; });
  const out = [];
  let cur = [];
  timed.forEach((wd) => {
    cur.push(wd);
    if (cur.length >= 4 || /[,.!?:;…]$/.test(wd.x)) { out.push(cur); cur = []; }
  });
  if (cur.length) out.push(cur);
  return out;
};

const Captions = ({ t, voice, speech, long }) => {
  const f = useCurrentFrame();
  const sec = f / FPS;
  const groups = chunks(voice, speech);
  // trước câu đầu (0–0,15 s) vẫn hiện sẵn cụm phụ đề đầu, không để trống
  const g = groups.find((c) => sec >= c[0].s && sec < c[c.length - 1].e + 0.05) || (sec < groups[0]?.[0].s ? groups[0] : null);
  if (!g) return null;
  const pop = spring({ frame: f - Math.round(g[0].s * FPS), fps: FPS, config: { damping: 12 } });
  return (
    <div style={{ position: "absolute", left: 0, right: 0, bottom: long ? 60 : 330, display: "flex",
      justifyContent: "center", transform: `scale(${0.9 + 0.1 * pop})` }}>
      <div style={{ background: t.dark ? "rgba(0,0,0,0.6)" : "rgba(255,255,255,0.88)", borderRadius: 22,
        padding: "14px 30px", fontFamily: t.font, fontWeight: 800, fontSize: long ? 46 : 58, maxWidth: "86%",
        textAlign: "center", lineHeight: 1.25 }}>
        {g.map((wd, i) => (
          <span key={i} style={{ color: sec >= wd.s ? (sec < wd.e ? t.a2 : t.fg) : (t.dark ? "#94A3B8" : "#6B7280") }}>
            {wd.x.replace(/[,.;:]$/, "")}{i < g.length - 1 ? " " : ""}
          </span>
        ))}
      </div>
    </div>
  );
};

// ---------- 1 cảnh ----------
// last + loopClip: cảnh kết không có clip → hiện lại ảnh kết quả của hook bên dưới chữ, để cảnh kết
// không trống nửa dưới và cuối video khớp với đầu (video tự lặp mượt) — anh góp ý 12/12/2026.
const Scene = ({ sc, t, anim, long, first, last, loopClip }) => {
  const { width: W, height: H } = useVideoConfig();
  const M = 90;
  const top = long ? 190 : 300;
  if (last && !sc.clip && !sc.prompt && loopClip) sc = { ...sc, clip: loopClip, clipIsImage: true };
  const hasClip = !!sc.clip;
  const side = long && hasClip;
  return (
    <AbsoluteFill>
      {sc.audio ? <Audio src={staticFile(sc.audio)} /> : null}
      <div style={{ position: "absolute", left: M, right: M, top, bottom: long ? 140 : 470, display: "flex",
        flexDirection: side ? "row" : "column", gap: side ? 60 : 30,
        justifyContent: hasClip || sc.prompt ? "flex-start" : "center", alignItems: side ? "center" : "stretch" }}>
        {sc.prompt ? (
          <Prompt t={t} text={sc.prompt} anim={anim} dur={sc.dur} label={sc.promptLabel} />
        ) : (
          <div style={{ flex: side ? "0 0 44%" : "0 0 auto" }}>
            {sc.text.map((ln, i) => <Line key={i} ln={ln} i={i} t={t} anim={anim} first={first} last={last}
              at={sc.lineAt?.[i]} />)}
          </div>
        )}
        {hasClip && sc.imgW ? (
          <LiveWindow t={t} sc={sc} anim={anim} maxW={W - 2 * M}
            maxH={Math.min(700, Math.max(300, H - top - 470 - 30 - textHeight(sc.text, W - 2 * M)))} />
        ) : hasClip ? (
          <Window t={t} clip={sc.clip} isImage={sc.clipIsImage} anim={anim} first={first}
            maxW={side ? W * 0.5 : W - 2 * M} maxH={side ? H - 360 : H - 1000} />
        ) : null}
      </div>
      {sc.voice ? <Captions t={t} voice={sc.voice} speech={sc.speech} long={long} /> : null}
    </AbsoluteFill>
  );
};

export const Video = (p) => {
  const t = p.theme;
  const frames = p.scenes.map((s) => Math.round(s.dur * FPS));
  const starts = frames.map((_, i) => frames.slice(0, i).reduce((a, b) => a + b, 0));
  const total = frames.reduce((a, b) => a + b, 0);
  const h = p.scenes[0];
  const loopClip = !p.long && h && h.clip && h.clipIsImage ? h.clip : "";
  return (
    <AbsoluteFill>
      <Background t={t} />
      <Header t={t} brand={p.brand} starts={starts} total={p.scenes.length} long={p.long} />
      <Series>
        {p.scenes.map((sc, i) => (
          <Series.Sequence key={i} durationInFrames={frames[i]}>
            <Scene sc={sc} t={t} anim={p.anim} long={p.long} first={i === 0 && !p.long}
              last={i === p.scenes.length - 1 && i > 0 && !p.long} loopClip={loopClip} />
          </Series.Sequence>
        ))}
      </Series>
      {p.music ? (
        <Audio src={staticFile(p.music)} loop
          volume={(f) => p.musicVol * interpolate(f, [total - 45, total], [1, 0], clamp)} />
      ) : null}
    </AbsoluteFill>
  );
};
