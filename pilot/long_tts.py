import json, os, subprocess as sp
from pathlib import Path
import numpy as np
import soundfile as sf
import sherpa_onnx as so

BASE = Path(__file__).resolve().parent
MODEL = BASE / 'work' / 'kokoro-multi-lang-v1_1'
lines = json.loads((BASE / 'long_lines.json').read_text())
rate = 24000
duration = 1500
cfg = so.OfflineTtsKokoroModelConfig(
    model=str(MODEL / 'model.onnx'), voices=str(MODEL / 'voices.bin'), tokens=str(MODEL / 'tokens.txt'),
    lexicon=str(MODEL / 'lexicon-zh.txt') + ',' + str(MODEL / 'lexicon-us-en.txt'),
    data_dir=str(MODEL / 'espeak-ng-data'), dict_dir=str(MODEL / 'dict'))
tts = so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=cfg, num_threads=4, provider='cpu')))
sid = int(os.getenv('SPEAKER', '3'))
track = np.zeros(rate * duration, dtype=np.float32)
srt = []

def stamp(seconds):
    ms = round(seconds * 1000)
    return f'00:{ms // 60000:02d}:{(ms // 1000) % 60:02d},{ms % 1000:03d}'

for i, (a, b, text) in enumerate(lines):
    result = tts.generate(text, sid=sid, speed=1.0)
    x = np.asarray(result.samples, dtype=np.float32)
    nz = np.where(np.abs(x) > 0.007)[0]
    if len(nz):
        x = x[max(0, nz[0] - 700): min(len(x), nz[-1] + 1200)]
    start = int(round(float(a) * rate))
    end = min(len(track), start + len(x))
    if end > start:
        peak = max(float(np.max(np.abs(x))), 1e-6)
        track[start:end] = x[:end-start] * min(0.92, 0.18 / max(float(np.sqrt(np.mean(x*x))), 1e-6), 0.92 / peak)
        track[max(start, end-500):end] *= np.linspace(1, 0, end-max(start, end-500), dtype=np.float32)
    srt.append(f'{i+1}\n{stamp(a)} --> {stamp(b)}\n{text}\n')
    print(i, f'{a:.1f}-{b:.1f}', flush=True)

sf.write(BASE / 'audio' / 'long_voice.wav', track, rate)
(BASE.parent / 'previews' / 'long.zh-CN.srt').write_text('\n'.join(srt) + '\n')
print('saved audio/long_voice.wav')
