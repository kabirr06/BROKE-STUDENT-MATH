"""Original synthesized background music styles (no samples, no licensing issues).
style(name, D, bpm, rng) -> mono float array at 44.1 kHz, length covers D seconds; loops on whole bars."""
import numpy as np
SR = 44100
mid = lambda m: 440 * 2 ** ((m - 69) / 12)

def _tools(n, rng):
    out = np.zeros(n)
    def add(at, sig, g=1.0):
        i = int(at * SR)
        if i >= n or i < 0: return
        sig = sig[: n - i]; out[i:i + len(sig)] += sig * g
    def env(L, a=.004, d=.2):
        x = np.arange(int(L * SR)) / SR; return np.minimum(1, x / a) * np.exp(-x / d)
    def tone(f, L, a=.005, d=.3, harm=((1, 1),), trem=0):
        x = np.arange(int(L * SR)) / SR
        w = sum(g * np.sin(2 * np.pi * f * h * x) for h, g in harm)
        if trem: w = w * (1 - .25 * (1 + np.sin(2 * np.pi * trem * x)) / 2)
        return w * env(L, a, d)
    def noise(L, d=.03, smooth=1):
        s = rng.standard_normal(int(L * SR))
        if smooth > 1: s = np.convolve(s, np.ones(smooth) / smooth, 'same')
        else: s = np.diff(s, prepend=0)
        return s * env(L, .001, d)
    def kick(f0=50, f1=110, d=.35, L=.45):
        x = np.arange(int(L * SR)) / SR; return np.sin(2 * np.pi * (f0 * x + f1 / 30 * (1 - np.exp(-x * 30)))) * np.exp(-x / d * 3)
    return out, add, env, tone, noise, kick

RHODES = ((1, 1), (2, .28), (3, .06), (7, .02))
MARIMBA = ((1, 1), (3.93, .35), (9.2, .05))
BELL = ((1, 1), (2.76, .4), (5.4, .15))

def lofi(D, bpm, rng):
    n = int(D * SR); out, add, env, tone, noise, kick = _tools(n, rng)
    beat = 60 / bpm; bar = 4 * beat; sw = beat / 2 * .62
    prog = [[53, 57, 60, 64], [52, 55, 59, 62], [50, 53, 57, 60], [48, 52, 55, 59]]
    for b in range(int(D / bar) + 2):
        t0 = b * bar; ch = prog[b % 4]
        for at in (0, beat * 1.5 + .02, beat * 3):
            for k, m in enumerate(ch): add(t0 + at + k * .012, tone(mid(m), beat * 1.6, a=.01, d=.7, harm=RHODES, trem=4.5), .05)
        add(t0, tone(mid(ch[0] - 24), bar * .95, a=.02, d=1.2), .22)
        add(t0 + beat * 2.5, tone(mid(ch[0] - 24 + 7), beat * 1.2, a=.02, d=.5), .14)
        for at in (0, beat * 1.75, beat * 2.5): add(t0 + at, kick(45, 70, .3), .38)
        for at in (beat, beat * 3): add(t0 + at, noise(.18, .06, smooth=9), .2)
        for k in range(8): add(t0 + (k // 2) * beat + (k % 2) * sw, noise(.05, .012), .05 if k % 2 else .08)
        if b % 2 == 1:  # little melody answer
            for j, m in enumerate([ch[3] + 12, ch[2] + 12, ch[1] + 12]): add(t0 + beat * (2 + j * .5), tone(mid(m), .5, d=.25, harm=RHODES), .035)
    crack = np.zeros(n); idx = rng.integers(0, n, int(D * 14)); crack[idx] = rng.standard_normal(len(idx)) * .12
    hiss = np.convolve(rng.standard_normal(n), np.ones(30) / 30, 'same') * .012
    return out + crack + hiss

def cafe(D, bpm, rng):
    n = int(D * SR); out, add, env, tone, noise, kick = _tools(n, rng)
    beat = 60 / bpm; bar = 4 * beat; sw = beat * .66
    prog = [([48, 51, 55, 58, 62], 36), ([53, 57, 60, 63, 67], 41), ([46, 50, 53, 57, 60], 34), ([43, 47, 50, 53, 56], 31)]
    for b in range(int(D / bar) + 2):
        t0 = b * bar; ch, root = prog[b % 4]; nxt = prog[(b + 1) % 4][1]
        for at, L in ((0, beat * 1.2), (beat * 1 + sw, beat * .8), (beat * 3 + sw, beat * .6)):
            for k, m in enumerate(ch): add(t0 + at + k * .008, tone(mid(m), L + .3, a=.008, d=.5, harm=RHODES, trem=5), .038)
        walk = [root, root + 4 if b % 2 else root + 3, root + 7, nxt + (1 if (nxt - root) % 12 > 6 else -1)]
        for k, m in enumerate(walk): add(t0 + k * beat, tone(mid(m), beat * .95, a=.006, d=.45, harm=((1, 1), (2, .3))), .2)
        for k in range(4):  # ride: ding, ding-da
            add(t0 + k * beat, noise(.35, .2), .042); add(t0 + k * beat, tone(3300, .35, d=.15), .007)
            if k % 2: add(t0 + k * beat + sw, noise(.25, .12) * .6, .05)
        for at in (beat, 3 * beat): add(t0 + at, noise(.3, .1, smooth=12), .09)  # brush
        add(t0, kick(48, 60, .25), .2)
    room = np.convolve(rng.standard_normal(n), np.ones(60) / 60, 'same') * .008
    return out + room

def trap(D, bpm, rng):
    n = int(D * SR); out, add, env, tone, noise, kick = _tools(n, rng)
    beat = 60 / bpm; bar = 4 * beat
    prog = [57, 53, 55, 52]  # A minor: Am F G Em roots
    mel = [[69, 72, 76, 72, 71, 72, 69, 67], [69, 72, 77, 72, 76, 72, 69, 72], [71, 74, 79, 74, 76, 74, 71, 74], [67, 71, 76, 71, 74, 71, 67, 64]]
    for b in range(int(D / bar) + 2):
        t0 = b * bar; r = prog[b % 4]
        for k, m in enumerate(mel[b % 4]): add(t0 + k * beat / 2, tone(mid(m), .6, a=.003, d=.22, harm=BELL), .05)
        for k, m in enumerate([r - 12, r - 5, r]): add(t0, tone(mid(m), bar, a=.4, d=bar, harm=((1, 1), (2, .2))), .018)
        x = np.arange(int(bar * .9 * SR)) / SR; f = mid(r - 24) * (1 + .5 * np.exp(-x * 25))
        sub = np.tanh(2.2 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.exp(-x / 1.4) * np.minimum(1, x / .005)
        add(t0, sub, .3); add(t0 + beat * 2.5, sub[: int(beat * 1.3 * SR)], .22)
        for at in (0, beat * 2.5): add(t0 + at, kick(42, 100, .22, .3), .42)
        add(t0 + beat * 2, noise(.2, .06, smooth=2), .28)  # clap (half-time)
        for k in range(8):
            if b % 2 == 1 and k == 7:
                for j in range(6): add(t0 + k * beat / 2 + j * beat / 12, noise(.03, .008), .05)  # roll
            else: add(t0 + k * beat / 2, noise(.04, .01), .075 if k % 2 == 0 else .05)
    return out

def marimba(D, bpm, rng):
    n = int(D * SR); out, add, env, tone, noise, kick = _tools(n, rng)
    beat = 60 / bpm; bar = 4 * beat
    prog = [[60, 64, 67, 72], [55, 59, 62, 67], [57, 60, 64, 69], [53, 57, 60, 65]]
    pat = [0, 2, 1, 3, 2, 1, 3, 2]
    for b in range(int(D / bar) + 2):
        t0 = b * bar; ch = prog[b % 4]
        for k in range(8): add(t0 + k * beat / 2, tone(mid(ch[pat[k]]), .5, a=.002, d=.18, harm=MARIMBA), .07)
        for k in (0, 3): add(t0 + k * beat / 2 * 2 + (beat / 2 if k else 0), tone(mid(ch[0] - 24), beat * 1.4, a=.004, d=.35, harm=((1, 1), (2, .25))), .2)
        add(t0, tone(mid(ch[2] + 12), bar, a=.3, d=bar, harm=((1, 1),)), .015)
        for at in (0, 2 * beat): add(t0 + at, kick(50, 90, .25, .35), .33)
        for at in (beat, 3 * beat): add(t0 + at, noise(.08, .02), .08); add(t0 + at, tone(1700, .05, d=.012), .06)  # rim
        for k in range(16): add(t0 + k * beat / 4, noise(.04, .015), .035 if k % 2 else .05)  # shaker
    return out

STYLES = dict(lofi=lofi, cafe=cafe, trap=trap, marimba=marimba)
