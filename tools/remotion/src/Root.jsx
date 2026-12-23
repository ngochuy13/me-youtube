import { Composition, Still } from "remotion";
import { Thumb, Video } from "./Video";

const FPS = 30;
const sample = {
  width: 1080, height: 1920, long: false, anim: "up", brand: "MẸO AI DÙNG NGAY",
  theme: { bg: "#0F172A", bg2: "#020617", a1: "#22D3EE", a2: "#FACC15", fg: "#F8FAFC", box: "#1E293B",
           boxfg: "#F8FAFC", font: "Arial", align: "left", head: "bar", dark: true },
  music: null, musicVol: 0.1,
  scenes: [{ dur: 3, text: ["> Thử Remotion", "Chữ bay vào, phụ đề theo lời"], prompt: "", clip: "", clipIsImage: false,
             audio: "", voice: "Đây là cảnh thử để xem chữ chạy theo lời đọc", speech: 2.5 }],
};

export const Root = () => (
  <>
  <Composition
    id="Video"
    component={Video}
    fps={FPS}
    width={1080}
    height={1920}
    durationInFrames={90}
    defaultProps={sample}
    calculateMetadata={({ props }) => ({
      width: props.width,
      height: props.height,
      durationInFrames: Math.max(1, props.scenes.reduce((s, c) => s + Math.round(c.dur * FPS), 0)),
    })}
  />
  <Still id="Thumb" component={Thumb} width={1280} height={720}
    defaultProps={{ theme: sample.theme, lines: ["220 TRANG", "HỎI LÀ RA"], ask: "Hỏi?", reply: "Đáp" }} />
  </>
);
