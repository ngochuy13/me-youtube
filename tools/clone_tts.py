"""Đọc lời bằng giọng nhân bản của anh (VieNeu-TTS v3 Turbo, Apache-2.0, chạy CPU).

Chạy trong .venv-tts (make_video.py tự gọi):
  .venv-tts/Scripts/python tools/clone_tts.py <ref.wav> <jobs.json>
jobs.json: [{"text": "...", "out": "đường/dẫn.wav"}, ...] → ghi từng tệp wav.
Nạp mô hình 1 lần cho cả video (nạp mất ~45 giây, mỗi câu ~3–5 giây).
"""
import json
import sys

from vieneu import Vieneu


def main(ref, jobs_path):
    jobs = json.loads(open(jobs_path, encoding="utf-8").read())
    tts = Vieneu()
    # Mẫu đã sạch: khử ồn làm giọng kém giống anh hơn (so mẫu, anh chọn 19/12/2026)
    tts.add_voice("anh", ref, denoise=False)
    for j in jobs:
        tts.save(tts.infer(j["text"], voice="anh"), j["out"])
        print("ok", j["out"], flush=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
