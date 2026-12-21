"""Original sport backdrops + icons (no likenesses, logos or footage)."""
from PIL import Image, ImageDraw, ImageFilter
import math
W, H = 1920, 1080
LINE = (245, 197, 66)
def _canvas(): return Image.new('RGBA', (2400, H), (0, 0, 0, 0))
def pitch(d):
    d.rectangle((150, 180, 2250, 980), outline=LINE + (70,), width=6); d.line((1200, 180, 1200, 980), fill=LINE + (70,), width=6)
    d.ellipse((1050, 430, 1350, 730), outline=LINE + (70,), width=6); d.rectangle((150, 380, 420, 780), outline=LINE + (60,), width=5)
    d.rectangle((1980, 380, 2250, 780), outline=LINE + (60,), width=5)
def court(d):
    d.rectangle((150, 180, 2250, 980), outline=LINE + (70,), width=6); d.line((1200, 180, 1200, 980), fill=LINE + (70,), width=6)
    d.ellipse((1080, 460, 1320, 700), outline=LINE + (70,), width=6)
    for x, s in ((150, 1), (2250, -1)):
        d.rectangle((min(x, x + s * 380), 450, max(x, x + s * 380), 710), outline=LINE + (60,), width=5)
        d.arc((x - 650, 130, x + 650, 1030), -70 if s == 1 else 110, 70 if s == 1 else 250, fill=LINE + (60,), width=5)
def gridiron(d):
    for i in range(0, 21):
        x = 150 + i * 105; d.line((x, 180, x, 980), fill=LINE + (70 if i % 2 == 0 else 35,), width=5 if i % 2 == 0 else 3)
    d.rectangle((150, 180, 2250, 980), outline=LINE + (70,), width=6)
def green(d):
    for r in range(8): d.ellipse((900 - r * 120, 300 - r * 40, 1700 + r * 120, 900 + r * 40), outline=LINE + (60 - r * 6,), width=4)
    d.line((1300, 600, 1300, 260), fill=LINE + (90,), width=8); d.polygon([(1300, 260), (1460, 310), (1300, 360)], fill=LINE + (90,))
def ring(d):
    for k in range(4): d.line((100, 300 + k * 160, 2300, 260 + k * 160), fill=LINE + (70,), width=10)
    for x in (300, 2100): d.rectangle((x - 20, 220, x + 20, 900), fill=LINE + (55,))
def track(d):
    d.arc((200, 200, 2200, 1500), 190, 350, fill=LINE + (70,), width=60); d.arc((350, 330, 2050, 1400), 190, 350, fill=(12, 12, 14, 255), width=50)
    for i in range(12):
        for j in range(2):
            if (i + j) % 2 == 0: d.rectangle((1900 + i * 30, 200 + j * 30, 1930 + i * 30, 230 + j * 30), fill=LINE + (80,))
def diamond(d):
    p = [(1200, 960), (1600, 580), (1200, 200), (800, 580)]
    d.polygon(p, outline=LINE + (70,), width=6); d.arc((600, -40, 1800, 1160), 200, 340, fill=LINE + (50,), width=5)
    for q in p[:3]: d.rectangle((q[0] - 18, q[1] - 18, q[0] + 18, q[1] + 18), fill=LINE + (80,))
DRAW = {'Soccer': pitch, 'Basketball': court, 'NFL': gridiron, 'Golf': green, 'Boxing': ring, 'F1': track, 'Baseball': diamond}
_cache = {}
def backdrop(sport):
    if sport not in _cache:
        c = _canvas(); DRAW[sport](ImageDraw.Draw(c, 'RGBA'))
        # perspective-ish squash + fade toward the left where text sits
        c = c.resize((2400, H)).filter(ImageFilter.GaussianBlur(1.2))
        m = Image.linear_gradient('L').rotate(90).resize((2400, H)); m = m.point(lambda v: int(v * 0.9))
        a = c.split()[3]; a = Image.composite(a, Image.new('L', a.size, 0), m) if False else Image.eval(a, lambda v: v)
        fade = Image.new('L', (2400, H)); fd = ImageDraw.Draw(fade)
        for x in range(2400): fd.line((x, 0, x, H), fill=int(255 * min(1, max(0.15, (x - 500) / 900))))
        a = Image.composite(a, Image.new('L', a.size, 0), fade); c.putalpha(a); _cache[sport] = c
    return _cache[sport]
def icon(d, sport, cx, cy, r, col):
    if sport == 'Soccer':
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=col, width=6)
        pts = [(cx + r * .45 * math.cos(a), cy + r * .45 * math.sin(a)) for a in [math.radians(-90 + 72 * k) for k in range(5)]]
        d.polygon(pts, fill=col)
        for x, y in pts: d.line((x, y, cx + (x - cx) * 2.15, cy + (y - cy) * 2.15), fill=col, width=5)
    elif sport == 'Basketball':
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=col, width=6); d.line((cx - r, cy, cx + r, cy), fill=col, width=5); d.line((cx, cy - r, cx, cy + r), fill=col, width=5)
        d.arc((cx - r * 1.6, cy - r, cx - r * .2, cy + r), -60, 60, fill=col, width=5); d.arc((cx + r * .2, cy - r, cx + r * 1.6, cy + r), 120, 240, fill=col, width=5)
    elif sport == 'NFL':
        d.ellipse((cx - r * 1.3, cy - r * .75, cx + r * 1.3, cy + r * .75), outline=col, width=6); d.line((cx - r * .5, cy, cx + r * .5, cy), fill=col, width=5)
        for k in range(-2, 3): d.line((cx + k * r * .2, cy - r * .15, cx + k * r * .2, cy + r * .15), fill=col, width=4)
    elif sport == 'Golf':
        d.ellipse((cx - r * .7, cy - r * .7, cx + r * .7, cy + r * .7), outline=col, width=6)
        for i in range(-1, 2):
            for j in range(-1, 2): d.ellipse((cx + i * 18 - 5, cy + j * 18 - 5, cx + i * 18 + 5, cy + j * 18 + 5), fill=col)
        d.polygon([(cx - r * .25, cy + r * .7), (cx + r * .25, cy + r * .7), (cx, cy + r * 1.2)], outline=col, width=5)
    elif sport == 'Boxing':
        d.rounded_rectangle((cx - r * .8, cy - r, cx + r * .8, cy + r * .5), int(r * .6), outline=col, width=6)
        d.rounded_rectangle((cx - r * .6, cy + r * .5, cx + r * .6, cy + r * 1.0), 10, outline=col, width=6)
        d.ellipse((cx - r * 1.05, cy - r * .3, cx - r * .45, cy + r * .3), outline=col, width=6)
    elif sport == 'F1':
        d.polygon([(cx - r * 1.4, cy + r * .2), (cx + r * 1.3, cy + r * .2), (cx + r * 1.4, cy - r * .05), (cx + r * .3, cy - r * .2), (cx - r * .2, cy - r * .45), (cx - r * 1.1, cy - r * .2)], outline=col, width=6)
        for x in (cx - r * .9, cx + r * .9): d.ellipse((x - r * .32, cy + r * .05, x + r * .32, cy + r * .69), outline=col, width=6)
    elif sport == 'Baseball':
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=col, width=6)
        d.arc((cx - r * 1.5, cy - r, cx - r * .3, cy + r), -55, 55, fill=col, width=5); d.arc((cx + r * .3, cy - r, cx + r * 1.5, cy + r), 125, 235, fill=col, width=5)
