"""Tighten narration while keeping punctuation audible.
usage: python3 tools/tighten.py <name>
Needs timings with "segs" (one per sentence, from tools/tts.py). Trims dead air at the edges of each sentence,
caps long silences inside a sentence (commas) at COMMA, then rebuilds with fixed pauses:
  reveal ("|") = REVEAL, full stop = STOP, between on-screen lines = GAP.
Rewrites audio/<name>.wav + .timings.json (original kept as .raw.wav / .timings.json.raw)."""
import json, sys, os, shutil
import numpy as np, wave
REVEAL, STOP, COMMA, GAP = .62, .45, .24, .5

def rd(p):
    with wave.open(p) as f: return np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(float) / 32768, f.getframerate()
def wr(p, a, sr):
    with wave.open(p, 'wb') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(sr); f.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes())

name = sys.argv[1]
w, raw, tj = f'audio/{name}.wav', f'audio/{name}.raw.wav', f'audio/{name}.timings.json'
for a_, b_ in ((w, raw), (tj, tj + '.raw')):
    if not os.path.exists(b_): shutil.copy(a_, b_)
a, sr = rd(raw); T = json.load(open(tj + '.raw'))
hop = int(.01 * sr)
fr = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a), hop)])
loud = fr > max(.012, np.percentile(fr, 95) * .08)

def sentence(s0, s1):
    i0, i1 = int(s0 / .01), min(len(loud), int(s1 / .01) + 1)
    idx = np.where(loud[i0:i1])[0]
    if not len(idx): return np.zeros(0)
    i0, i1 = i0 + idx[0], i0 + idx[-1] + 1
    out, cur, j = [], i0, i0
    while j < i1:  # cap internal silences (commas) at COMMA
        if not loud[j]:
            e = j
            while e < i1 and not loud[e]: e += 1
            if (e - j) * .01 > COMMA:
                out.append(a[cur * hop:(j + 2) * hop]); out.append(np.zeros(int((COMMA - .04) * sr))); cur = e - 2
            j = e
        else: j += 1
    out.append(a[max(0, cur * hop - int(.015 * sr)):i1 * hop + int(.06 * sr)])
    return np.concatenate(out)

clips, newT, t = [], [], 0.0
for L in T:
    parts = []
    for s0, s1, kind in L['segs']:
        seg = sentence(s0, s1)
        if parts: parts.append(np.zeros(int((REVEAL if kind == 'reveal' else STOP) * sr)))
        parts.append(seg)
    line = np.concatenate(parts); d = len(line) / sr
    newT.append(dict(text=L['text'], start=round(t, 3), end=round(t + d, 3)))
    clips += [line, np.zeros(int(GAP * sr))]; t += d + GAP
wr(w, np.concatenate(clips), sr); json.dump(newT, open(tj, 'w'), indent=1)
print(name, f'{T[-1]["end"]:.1f}s ->', f'{newT[-1]["end"]:.1f}s')
