"""Render the long-form video (1920x1080) from segments.json + narration timings.
Each segment: ~1s of animated frames, then a held frame (ffmpeg concat demuxer with durations).
usage: python3 render_lf.py NAME  (audio/NAME.wav + .timings.json must exist)"""
import json, os, sys, subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
from data import A, TOP1
import scenery, random
random.seed(3); PARTS=[(random.uniform(0,1920),random.uniform(0,1080),random.uniform(6,22),random.uniform(-25,25),random.uniform(-40,-10)) for _ in range(45)]
W, H, FPS = 1920, 1080, 30
NAME = sys.argv[1]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = f'/home/claude/lf_frames/{NAME}'; os.makedirs(OUT, exist_ok=True)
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
    d.text((500, 71), 'TOP 25 ATHLETES  vs  THE TOP 1%', font=F(26, 700), fill=GREY, anchor='lm')
    d.text((W - 60, 71), '@brokestudentmath', font=F(24, 600), fill=GREY, anchor='rm')
    d.text((W // 2, H - 34), 'Forbes World\'s Highest-Paid Athletes 2026 (May 2025–May 2026, pre-tax, pre-fees) · Top 1% = $675,602 AGI (IRS SOI, tax year 2023) · Not financial advice',
           font=F(18, 500), fill='#6b6b6b', anchor='mm')
    return im
BASE = base()

def particles(im, T):
    d = ImageDraw.Draw(im, 'RGBA')
    for x, y, r, vx, vy in PARTS:
        px = (x + vx * T) % W; py = (y + vy * T) % H
        d.ellipse((px - r, py - r, px + r, py + r), outline=(245, 197, 66, 60), width=3); d.text((px, py), '$', font=F(int(r * 1.3), 900), fill=(245, 197, 66, 70), anchor='mm')
def sport_bg(im, sport, T):
    bg = scenery.backdrop(sport); off = int(80 + (T * 9) % 360)
    cr = bg.crop((off, 0, off + W, H)); im.paste(cr, (0, 0), cr)
def money(m): return f'${m:g}M'
def tlab(m):
    mins = round(TOP1 / (m * 1e6 / 8760) * 60); d, r = divmod(mins, 1440); h, mi = divmod(r, 60)
    return f'{d}d {h}h' if d else f'{h}h {mi}m', mins / 60

def center_text(d, y, txt, f, fill, alpha=1.0):
    d.text((W // 2, y), txt, font=f, fill=fill, anchor='mm')

def card(im, a, p, show_time=0.0, tp=1.0):
    r, n, s, m, on, off = a; d = ImageDraw.Draw(im)
    x0 = 110 - int(80 * (1 - eo(p)))
    d.text((x0, 300), f'#{r}', font=F(220, 900), fill=GOLD, anchor='ls')
    nf = F(96 if len(n) < 16 else 78 if len(n) < 20 else 64, 900)
    d.text((x0, 420), n, font=nf, fill=WHITE, anchor='ls')
    sc = SPORT_C.get(s, GREY); sw = d.textlength(s.upper(), font=F(30, 800)) + 50
    d.rounded_rectangle((x0, 455, x0 + sw, 507), 26, outline=sc, width=4); d.text((x0 + sw / 2, 481), s.upper(), font=F(30, 800), fill=sc, anchor='mm')
    scenery.icon(d, s, int(x0 + sw + 70), 481, 30, sc)
    mv = m * eo(min(1, p * 1.3))
    d.text((x0, 640), f'${mv:,.1f}M' if m != int(m) else f'${mv:,.0f}M', font=F(120, 900), fill=WHITE, anchor='ls')
    d.text((x0, 690), 'earned in 12 months (Forbes)', font=F(30, 600), fill=GREY, anchor='ls')
    if on is not None:  # on/off split bar
        bw = 640; f1 = on / m; y = 740
        d.rounded_rectangle((x0, y, x0 + bw, y + 34), 17, fill='#2a2a2e')
        d.rounded_rectangle((x0, y, x0 + max(34, bw * f1 * eo(p)), y + 34), 17, fill=sc)
        d.text((x0, y + 70), f'{money(on)} playing', font=F(28, 700), fill=sc, anchor='ls')
        d.text((x0 + bw, y + 70), f'{money(off)} off the field', font=F(28, 700), fill=GREY, anchor='rs')
    if show_time > 0:
        lab, hrs = tlab(m); q = eo(tp)
        cx, cy, R = 1440, 470, 250
        d.ellipse((cx - R, cy - R, cx + R, cy + R), outline='#2a2a2e', width=30)
        frac = min(1, hrs / 96)  # dial = 4 days
        d.arc((cx - R, cy - R, cx + R, cy + R), -90, -90 + 360 * frac * q, fill=GOLD, width=30)
        cur = hrs * q; dd, hh = int(cur // 24), int(cur % 24); mi = int((cur * 60) % 60)
        txt = lab if q >= 0.999 else (f'{dd}d {hh}h' if hrs >= 24 else f'{hh}h {mi}m')
        d.text((cx, cy - 10), txt, font=F(110, 900), fill=WHITE, anchor='mm')
        d.text((cx, cy + 75), 'to earn $675,602', font=F(32, 700), fill=GOLD, anchor='mm')
        d.text((cx, cy + R + 70), 'dial = 4 days', font=F(22, 500), fill='#666', anchor='mm')
        y = round(m * 1e6 / TOP1)
        d.text((cx, cy + R + 140), f'= {y} years of top-1% pay', font=F(44, 800), fill=WHITE, anchor='mm')
        rate = m * 1e6 / 31536000; earned = rate * max(0, LIVE_T)
        d.text((x0, 905), 'Earned while you watched this:', font=F(28, 600), fill=GREY, anchor='ls')
        d.text((x0, 965), f'${earned:,.2f}', font=F(56, 900), fill=GREEN, anchor='ls')

LIVE_T = 0.0
def scene(kind, data, t, dur, T=0.0):
    global LIVE_T
    im = BASE.copy(); p = eo(t / 0.8)
    if kind in ('card', 'time'):
        a0 = [x for x in A if x[0] == data['r']][0]; sport_bg(im, a0[2], T); LIVE_T = data.get('_live', 0) + t
    else: particles(im, T)
    d = ImageDraw.Draw(im)
    if kind == 'title':
        center_text(d, 330, 'A TOP 1% SALARY IN AMERICA', F(54, 800), GREY)
        center_text(d, 470, '$675,602', F(200, 900), GOLD)
        center_text(d, 640, 'Every athlete here makes that', F(64, 800), WHITE)
        if t > dur * 0.45: center_text(d, 740, 'in under 4 days.', F(90, 900), RED)
    elif kind == 'bench':
        center_text(d, 380, f'${int(TOP1 * eo(t / 1.2)):,}', F(190, 900), GOLD)
        center_text(d, 520, "IRS cutoff for America's top 1% of tax returns", F(48, 700), WHITE)
        center_text(d, 590, '(adjusted gross income, tax year 2023, latest published)', F(32, 500), GREY)
    elif kind == 'bench2':
        center_text(d, 360, 'More than', F(60, 700), GREY)
        center_text(d, 490, '10 YEARS', F(180, 900), WHITE)
        center_text(d, 610, "of a median US worker's pay ($50,980/yr, BLS)", F(44, 700), GREY)
    elif kind in ('method', 'method2'):
        center_text(d, 330, 'HOW I DID THE MATH', F(48, 800), GREY)
        center_text(d, 470, 'yearly earnings ÷ 8,760 hours', F(84, 900), WHITE)
        center_text(d, 570, 'every hour of the year, even while they sleep', F(40, 600), GOLD)
        if kind == 'method2': center_text(d, 720, 'Counting down: #25 → #1', F(60, 900), WHITE)
    elif kind == 'card':
        a = [x for x in A if x[0] == data['r']][0]; card(im, a, p)
    elif kind == 'time':
        a = [x for x in A if x[0] == data['r']][0]; card(im, a, 1.0, show_time=1, tp=t / 1.4)
    elif kind == 'check':
        center_text(d, 400, 'TOP 10 ONLY', F(70, 800), GREY)
        center_text(d, 540, '$100M+ each', F(170, 900), GOLD)
    elif kind == 'recap':
        rows = sorted(A, key=lambda x: x[0])
        d.text((110, 170), 'Time to earn a top-1% salary ($675,602)', font=F(44, 800), fill=WHITE)
        x0, y0, bw, rh = 520, 240, 1200, 30
        for i, a in enumerate(rows):
            lab, hrs = tlab(a[3]); y = y0 + i * rh; q = eo((t - i * 0.04) / 0.6)
            d.text((x0 - 20, y + 12), f'#{a[0]} {a[1]}', font=F(20, 700), fill=GOLD if a[0] == 1 else WHITE, anchor='rm')
            d.rounded_rectangle((x0, y + 2, x0 + max(8, bw * hrs / 96 * q), y + 22), 10, fill=GOLD if a[0] == 1 else SPORT_C.get(a[2], GREY))
            if q > .95: d.text((x0 + bw * hrs / 96 + 12, y + 12), lab, font=F(20, 700), fill=GREY, anchor='lm')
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
    segs = json.load(open(os.path.join(os.path.dirname(__file__), 'segments.json')))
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
