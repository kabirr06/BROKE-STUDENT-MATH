"""Tighten narration timing: trim dead air, keep deliberate pauses short and even.
usage: python3 tools/tighten.py <name> [reveal_pause=.38] [comma_pause=.16] [line_gap=.22]
Rewrites audio/<name>.wav and audio/<name>.timings.json (keeps the original as audio/<name>.raw.wav)."""
import json, sys, os, shutil
import numpy as np, wave
def rd(p):
    with wave.open(p) as f: return np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(float) / 32768, f.getframerate()
def wr(p, a, sr):
    with wave.open(p, 'wb') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(sr); f.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes())
name = sys.argv[1]; RP, CP, LG = [float(x) for x in (sys.argv[2:5] + ['.38', '.16', '.22'][len(sys.argv[2:5]):])]
w, raw, tj = f'audio/{name}.wav', f'audio/{name}.raw.wav', f'audio/{name}.timings.json'
if not os.path.exists(raw): shutil.copy(w, raw)
a, sr = rd(raw); PIPES = [l.count('|') for l in json.load(open(f'voice/{name}.json'))['lines']]; T = json.load(open(tj)) if not os.path.exists(tj + '.raw') else json.load(open(tj + '.raw'))
if not os.path.exists(tj + '.raw'): shutil.copy(tj, tj + '.raw')
hop = int(.01 * sr); fr = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a), hop)])
thr = max(.014, np.percentile(fr, 95) * .1); loud = fr > thr
out, newT, t = [], [], 0.0
for k, L in enumerate(T):
    s0, s1 = int(L['start'] / .01), min(len(fr), int(L['end'] / .01))
    idx = np.where(loud[s0:s1])[0]
    if not len(idx): continue
    s0, s1 = s0 + idx[0], s0 + idx[-1] + 1
    n_pipes = PIPES[k]
    # walk the line; silent runs >= 120 ms are pauses: the longest ones (count = pipes) become reveal pauses
    runs = []; j = s0
    while j < s1:
        if not loud[j]:
            e = j
            while e < s1 and not loud[e]: e += 1
            if e - j >= 12: runs.append((j, e))
            j = e
        else: j += 1
    order = sorted(runs, key=lambda r: r[1] - r[0], reverse=True)
    reveal = set(order[:n_pipes])
    cur = s0; pieces = []
    for (rj, re) in runs:
        pieces.append(a[cur * hop:(rj + 3) * hop])
        keep = RP if (rj, re) in reveal else min(CP, (re - rj) * .01)
        pieces.append(np.zeros(int(keep * sr)))
        cur = re - 2
    pieces.append(a[cur * hop:s1 * hop + int(.04 * sr)])
    line = np.concatenate(pieces); d = len(line) / sr
    newT.append(dict(text=L['text'], start=round(t, 3), end=round(t + d, 3)))
    out += [line, np.zeros(int(LG * sr))]; t += d + LG
wr(w, np.concatenate(out), sr); json.dump(newT, open(tj, 'w'), indent=1)
print(name, f'{T[-1]["end"]:.1f}s ->', f'{newT[-1]["end"]:.1f}s')
