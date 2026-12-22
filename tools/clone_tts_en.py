"""Đọc lời TIẾNG ANH bằng giọng nhân bản của anh (Chatterbox, MIT, chạy GPU nếu có) — kênh Copy This Prompt AI.

Chạy trong .venv-en-tts (make_video.py tự gọi khi kịch bản có `lang: en`):
  .venv-en-tts/Scripts/python tools/clone_tts_en.py <ref.wav> <jobs.json>
jobs.json: [{"text": "...", "out": "đường/dẫn.wav"}, ...] — cùng định dạng với clone_tts.py.
"""
import json
import sys

import torch
import torchaudio as ta
from chatterbox.tts import ChatterboxTTS


def main(ref, jobs_path):
    jobs = json.loads(open(jobs_path, encoding="utf-8").read())
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    model = ChatterboxTTS.from_pretrained(device=dev)
    for j in jobs:
        # exaggeration 0.5 = giọng tự nhiên; cfg 0.5 = nhịp vừa (hạ xuống ~0.3 nếu đọc quá nhanh)
        wav = model.generate(j["text"], audio_prompt_path=ref, exaggeration=0.5, cfg_weight=0.5)
        ta.save(j["out"], wav, model.sr)
        print("ok", j["out"], flush=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
