"""Render sentences separately, trim each to speech, join with exact gaps (seconds).
Usage: line.py VOICE OUT.wav "s1" GAP "s2" GAP "s3" ...   (speed 0.92)"""
import sys, numpy as np, soundfile as sf
from kokoro import KPipeline
voice, out, items = sys.argv[1], sys.argv[2], sys.argv[3:]
p, sr = KPipeline(lang_code=voice[0]), 24000
def speech(text):
    a = np.concatenate([np.asarray(x, dtype=np.float32) for _, _, x in p(text, voice=voice, speed=0.92)])
    env = np.convolve(np.abs(a), np.ones(240) / 240, mode="same")
    idx = np.where(env > 10 ** (-40 / 20))[0]
    return a[max(idx[0] - 240, 0): idx[-1] + 480]
parts = []
for i, it in enumerate(items):
    parts.append(np.zeros(int(float(it) * sr), np.float32) if i % 2 else speech(it))
sf.write(out, np.concatenate([np.zeros(int(0.15 * sr), np.float32)] + parts + [np.zeros(int(0.4 * sr), np.float32)]), sr)
