"""Render the long-form video (1920x1080) from segments.json + narration timings.
Each segment: ~1s of animated frames, then a held frame (ffmpeg concat demuxer with durations).
usage: python3 render_lf.py NAME  (audio/NAME.wav + .timings.json must exist)"""
import json, os, sys, subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
from ceo_data import C, TOP1, WORKER, SECTOR, hrs, lab as clab
import scenery, random
random.seed(3); PARTS=[(random.uniform(0,1920),random.uniform(0,1080),random.uniform(6,22),random.uniform(-25,25),random.uniform(-40,-10)) for _ in range(45)]
W, H, FPS = 1920, 1080, 30
NAME = sys.argv[1]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = f'/home/claude/lf_frames/{NAME}'
SEGS = 'segments_ceo.json'; os.makedirs(OUT, exist_ok=True)
FONT = '/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
_fc = {}
def F(size, wt=800):
    k = (size, wt)
    if k not in _fc:
        f = ImageFont.truetype(FONT, size); f.set_variation_by_axes([wt]); _fc[k] = f
    return _fc[k]
GOLD, WHITE, GREY, BG, RED, GREEN, BLUE = '#f5c542', '#ffffff', '#9a9a9a', '#0c0c0e', '#ff5a5f', '#3ddc97', '#5aa9ff'
SPORT_C = {'Soccer': GREEN, 'Boxing': RED, 'Basketball': '#ff8c1a', 'Baseball': BLUE, 'Golf': '#7bd389', 'F1': '#e10600', 'NFL': '#a78bfa'}
eo = lambda x: 1 - (1 - max(0, min(1, x))) ** 3

def base():
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    for y in range(0, H, 6): d.line([(0, y), (W, y)], fill=(16, 16, 19))
    g = Image.new('L', (W, H), 0); ImageDraw.Draw(g).ellipse((500, -300, 1900, 900), fill=60)
    g = g.filter(ImageFilter.GaussianBlur(160)); im.paste(Image.new('RGB', (W, H), (60, 48, 10)), (0, 0), g)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((60, 46, 470, 96), 25, fill=GOLD); d.text((265, 71), 'PAYCHECK DECODED', font=F(26, 900), fill='#111', anchor='mm')
    d.text((500, 71), 'TOP 25 CEOs  vs  THE TOP 1%', font=F(26, 700), fill=GREY, anchor='lm')
    d.text((W - 60, 71), '@brokestudentmath', font=F(24, 600), fill=GREY, anchor='rm')
    d.text((W // 2, H - 30), 'Equilar | NYT 100 Highest-Paid CEOs (FY2025 total pay, stock at grant-date value) · Top 1% = $675,602 AGI (IRS SOI, tax year 2023) · Not financial advice',
           font=F(18, 500), fill='#6b6b6b', anchor='mm')
    return im
BASE = base()

def particles(im, T):
    d = ImageDraw.Draw(im, 'RGBA')
    for x, y, r, vx, vy in PARTS:
        px = (x + vx * T) % W; py = (y + vy * T) % H
        d.ellipse((px - r, py - r, px + r, py + r), outline=(245, 197, 66, 60), width=3); d.text((px, py), '$', font=F(int(r * 1.3), 900), fill=(245, 197, 66, 70), anchor='mm')
# --- market backdrop: original scrolling candlesticks + pay ticker tape ---
rng = random.Random(7); CANDLES = []; px_ = 500.0
for i in range(400):
    o = px_; c = o + rng.gauss(1.2, 14); hi = max(o, c) + abs(rng.gauss(0, 7)); lo = min(o, c) - abs(rng.gauss(0, 7)); CANDLES.append((o, c, hi, lo)); px_ = c
def market_bg(im, T):
    d = ImageDraw.Draw(im, 'RGBA'); step = 26; shift = (T * 40) % step; first = int(T * 40 // step)
    vis = CANDLES[first % 300: first % 300 + 80]; lo_ = min(c[3] for c in vis); hi_ = max(c[2] for c in vis)
    sy = lambda v: 1000 - (v - lo_) / (hi_ - lo_ + 1e-6) * 720
    for k, (o, c, hi, lo) in enumerate(vis):
        x = k * step - shift; col = (61, 220, 151, 34) if c >= o else (255, 90, 95, 30)
        d.line((x, sy(hi), x, sy(lo)), fill=col, width=2); d.rectangle((x - 8, sy(max(o, c)), x + 8, sy(min(o, c)) + 1), fill=col)
    for gy in range(200, 1000, 120): d.line((0, gy, W, gy), fill=(255, 255, 255, 8))
TAPE = '   ·   '.join(f'{t} ${v/1e9:.1f}B' if v >= 1e9 else f'{t} ${v/1e6:.1f}M' for _, _, _, t, v in C) + '   ·   '
def tape(im, T):
    d = ImageDraw.Draw(im); f = F(24, 700); y = H - 92
    d.rectangle((0, y - 22, W, y + 22), fill='#141416'); tw = d.textlength(TAPE, font=f); x = -((T * 90) % tw)
    while x < W: d.text((x, y), TAPE, font=f, fill='#3ddc97', anchor='lm'); x += tw
SECT_C = {'Tech': BLUE, 'Finance': GREEN, 'Fintech': '#2ee6b8', 'Chips': '#a78bfa', 'Cars': RED, 'Media': '#ff8c1a', 'Real estate': GOLD, 'Retail': '#f472b6', 'Health': '#7bd389', 'Aerospace': '#9ca3af'}
def mfmt(v, frac=1.0):
    x = v * frac
    return f'${x/1e9:,.1f}B' if v >= 1e9 else f'${x/1e6:,.1f}M'
SLOT = (1226, 156, 1694, 624)  # photo slot (inner), 468x468
def photo_slot(im, a, p):
    r, n, co, tk, v = a; d = ImageDraw.Draw(im); x0, y0, x1, y1 = SLOT; sc = SECT_C[SECTOR[tk]]
    g = Image.new('RGB', (x1 - x0, y1 - y0), '#17171b'); gd = ImageDraw.Draw(g)
    for i in range(0, 900, 36): gd.line((i, 0, i - 468, 468), fill='#1e1e24', width=14)
    gd.text((234, 210), tk, font=F(130 if len(tk) < 4 else 104, 900), fill=sc, anchor='mm'); gd.text((234, 320), co.upper()[:22], font=F(30, 800), fill=GREY, anchor='mm')
    o = int(60 * (1 - eo(p))); im.paste(g, (x0, y0 + o)); d.rounded_rectangle((x0 - 6, y0 - 6 + o, x1 + 6, y1 + 6 + o), 18, outline=sc, width=6)
def card(im, a, p, show_time=0.0, tp=1.0):
    r, n, co, tk, v = a; d = ImageDraw.Draw(im); sc = SECT_C[SECTOR[tk]]
    x0 = 110 - int(80 * (1 - eo(p)))
    d.text((x0, 300), f'#{r}', font=F(220, 900), fill=GOLD, anchor='ls')
    nf = F(96 if len(n) < 15 else 78 if len(n) < 19 else 66, 900); d.text((x0, 420), n, font=nf, fill=WHITE, anchor='ls')
    cl = f'{co.upper()}  ·  {tk}'; cf = F(28, 800); sw = d.textlength(cl, font=cf) + 50
    d.rounded_rectangle((x0, 455, x0 + sw, 507), 26, outline=sc, width=4); d.text((x0 + sw / 2, 481), cl, font=cf, fill=sc, anchor='mm')
    d.text((x0, 640), mfmt(v, eo(min(1, p * 1.3))), font=F(120, 900), fill=WHITE, anchor='ls')
    d.text((x0, 690), 'total pay for 2025 (Equilar)' if r != 1 else 'stock award value, paid only if targets hit (Equilar)', font=F(30, 600), fill=GREY, anchor='ls')
    photo_slot(im, a, p)
    if show_time > 0:
        h = hrs(v); q = eo(tp); cur = h * q
        if q >= .999: txt = clab(v)
        elif h >= 24: txt = f'{int(cur//24)}d {int(cur%24)}h'
        elif h >= 1: txt = f'{int(cur)}h {int(cur*60%60)}m'
        else: txt = f'{int(cur*60)}m {int(cur*3600%60)}s'
        cx = (SLOT[0] + SLOT[2]) // 2
        d.text((cx, 730), txt, font=F(104, 900), fill=WHITE, anchor='mm')
        d.text((cx, 800), 'to earn $675,602', font=F(32, 700), fill=GOLD, anchor='mm')
        bx0, bx1, by = SLOT[0] - 6, SLOT[2] + 6, 838
        d.rounded_rectangle((bx0, by, bx1, by + 22), 11, fill='#2a2a2e'); d.rounded_rectangle((bx0, by, bx0 + max(22, (bx1 - bx0) * min(1, h / 96) * q), by + 22), 11, fill=GOLD)
        d.text((bx1, by + 48), 'bar = 4 days', font=F(20, 500), fill='#666', anchor='rm')
        y = round(v / TOP1); d.text((cx, 925), f'= {y:,} years of top-1% pay', font=F(40, 800), fill=WHITE, anchor='mm')
        earned = v / 31536000 * max(0, LIVE_T)
        d.text((x0, 880), 'Earned while you watched this:', font=F(28, 600), fill=GREY, anchor='ls')
        d.text((x0, 945), f'${earned:,.2f}', font=F(60, 900), fill=GREEN, anchor='ls')

def center_text(d, y, txt, f, fill, alpha=1.0):
    d.text((W // 2, y), txt, font=f, fill=fill, anchor='mm')

LIVE_T = 0.0
def scene(kind, data, t, dur, T=0.0):
    global LIVE_T
    im = BASE.copy(); p = eo(t / 0.8)
    if kind in ('card', 'time'): market_bg(im, T); LIVE_T = data.get('_live', 0) + t
    else: particles(im, T)
    tape(im, T); d = ImageDraw.Draw(im)
    if kind == 'title':
        center_text(d, 330, 'A TOP 1% SALARY IN AMERICA', F(54, 800), GREY)
        center_text(d, 470, '$675,602', F(200, 900), GOLD)
        center_text(d, 640, "America's highest-paid CEO makes that", F(60, 800), WHITE)
        if t > dur * 0.45: center_text(d, 740, 'in under 3 minutes.', F(90, 900), RED)
    elif kind == 'bench':
        center_text(d, 380, f'${int(TOP1 * eo(t / 1.2)):,}', F(190, 900), GOLD)
        center_text(d, 520, "IRS cutoff for America's top 1% of tax returns", F(48, 700), WHITE)
        center_text(d, 590, '(adjusted gross income, tax year 2023, latest published)', F(32, 500), GREY)
    elif kind == 'bench2':
        center_text(d, 360, 'That is', F(60, 700), GREY)
        center_text(d, 490, '7.5 YEARS', F(180, 900), WHITE)
        center_text(d, 610, "of the median S&P 500 worker's pay ($89,744, AP/Equilar)", F(42, 700), GREY)
    elif kind in ('method', 'method2'):
        center_text(d, 330, 'HOW I DID THE MATH', F(48, 800), GREY)
        center_text(d, 470, '2025 total pay ÷ 8,760 hours', F(84, 900), WHITE)
        center_text(d, 570, 'every hour of the year, even while they sleep', F(40, 600), GOLD)
        if kind == 'method2': center_text(d, 720, 'Counting down: #25 → #1', F(60, 900), WHITE)
    elif kind == 'card':
        card(im, [x for x in C if x[0] == data['r']][0], p)
    elif kind == 'time':
        card(im, [x for x in C if x[0] == data['r']][0], 1.0, show_time=1, tp=t / 1.4)
    elif kind == 'check':
        center_text(d, 400, 'TOP 10 ONLY', F(70, 800), GREY)
        center_text(d, 540, '~$100M or more', F(160, 900), GOLD)
    elif kind == 'recap':
        rows = sorted(C); d.text((110, 150), 'Time to earn a top-1% salary ($675,602)', font=F(44, 800), fill=WHITE)
        x0, y0, bw, rh = 560, 215, 1160, 27
        for i, a in enumerate(rows):
            h = hrs(a[4]); y = y0 + i * rh; q = eo((t - i * 0.04) / 0.6); col = GOLD if a[0] == 1 else SECT_C[SECTOR[a[3]]]
            d.text((x0 - 20, y + 12), f'#{a[0]} {a[1]} ({a[3]})', font=F(20, 700), fill=GOLD if a[0] == 1 else WHITE, anchor='rm')
            d.rounded_rectangle((x0, y + 2, x0 + max(8, bw * h / 96 * q), y + 22), 10, fill=col)
            if q > .95: d.text((x0 + max(8, bw * h / 96) + 12, y + 12), clab(a[4]), font=F(20, 700), fill=GREY, anchor='lm')
    elif kind == 'outro':
        center_text(d, 420, 'All 25: under 4 days', F(110, 900), WHITE)
        center_text(d, 540, 'A top-1% earner: 365 days', F(70, 800), GOLD)
    elif kind == 'cta':
        center_text(d, 380, 'SUBSCRIBE', F(150, 900), GOLD)
        center_text(d, 500, 'Famous paychecks, decoded. New one every day.', F(52, 700), WHITE)
        center_text(d, 590, 'Comment who I should do next', F(44, 600), GREY)
        center_text(d, 700, 'YouTube @brokestudentmath · TikTok @br0kestudentmath · IG @brokestudentmath', F(34, 600), GREY)
    return im

if __name__ == '__main__':
    segs = json.load(open(os.path.join(os.path.dirname(__file__), SEGS)))
    tim = json.load(open(f'{ROOT}/audio/{NAME}.timings.json'))
    assert len(segs) == len(tim), (len(segs), len(tim))
    total = tim[-1]['end'] + 1.5
    lst = []; k = 0; prev_card = 0.0
    import glob
    for g in glob.glob(f'{OUT}/f*.jpg'): os.remove(g)
    for i, (sg, tm) in enumerate(zip(segs, tim)):
        a = 0.0 if i == 0 else tim[i]['start'] - 0.15
        b = tim[i + 1]['start'] - 0.15 if i + 1 < len(tim) else total
        dur = b - a; n = int(round(dur * FPS))
        if sg['kind'] == 'card': prev_card = dur
        if sg['kind'] == 'time': sg['data']['_live'] = prev_card
        for f in range(n):
            fn = f'{OUT}/f{k:05d}.jpg'; scene(sg['kind'], sg['data'], f / FPS, dur, a + f / FPS).save(fn, quality=88); lst.append((fn, 1 / FPS)); k += 1
    with open(f'{OUT}/list.txt', 'w') as f:
        for fn, du in lst: f.write(f"file '{fn}'\nduration {du:.4f}\n")
        f.write(f"file '{lst[-1][0]}'\n")
    print('frames', k, 'duration', round(total, 1))
