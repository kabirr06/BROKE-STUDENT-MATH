"""Render a Broke Student Math Short: frames from engine/page.html via headless Chrome into ffmpeg, plus original audio.
usage: python3 tools/render.py specs/<name>.json [outdir]        -> out/<name>.mp4
       python3 tools/render.py specs/<name>.json --preview 0 5 12 -> out/<name>_preview.jpg (contact sheet)
Optional narration: if audio/<name>.wav exists (from tools/tts.py), it is mixed over the music, which ducks under it."""
import asyncio, json, os, subprocess, sys, wave
import numpy as np
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS, SR = 30, 44100
FACTS = json.load(open(os.path.join(ROOT, 'specs/facts.json')))['facts']


def synth(spec, path, voice=None):
    D = spec['duration']; n = int(D * SR); seam = spec.get('seamless'); pad = int(2.5 * SR) if seam else 0
    if seam:  # fit a whole, even number of bars into the video so the music loops cleanly
        bar0 = 240 / spec['bpm']; nb = max(2, int(round(D / bar0 / 2)) * 2); spec = dict(spec, bpm=240 * nb / D)
    n_out = n; n = n + pad; out = np.zeros(n)
    rng = np.random.default_rng(abs(hash(spec['name'])) % 2**32)
    def add(at, sig, g=1.0):
        i = int(at * SR)
        if i >= n or i < 0: return
        sig = sig[: n - i]; out[i:i + len(sig)] += sig * g
    def env(L, a=.004, d=.2):
        x = np.arange(int(L * SR)) / SR; return np.minimum(1, x / a) * np.exp(-x / d)
    def osc(f, L, kind='sin', a=.004, d=.2):
        x = np.arange(int(L * SR)) / SR
        w = {'saw': 2 * ((x * f) % 1) - 1, 'tri': 2 * np.abs(2 * ((x * f) % 1) - 1) - 1}.get(kind, np.sin(2 * np.pi * f * x))
        return w * env(L, a, d)
    def noise(L, d=.03): s = rng.standard_normal(int(L * SR)) * env(L, .001, d); return np.diff(s, prepend=0)
    mid = lambda m: 440 * 2 ** ((m - 69) / 12)
    beat = 60 / spec['bpm']; bar = beat * 4
    for b in range(int(D / bar) + 2):
        t0 = b * bar; ch = spec['chords'][b % len(spec['chords'])]
        for m in ch:  # soft pad
            add(t0, osc(mid(m), bar, 'saw', a=.3, d=bar) * np.hanning(int(bar * SR)) ** .4, .022)
        for k in range(8):  # plucked arpeggio
            add(t0 + k * beat / 2, osc(mid(ch[k % 3] + 12), .3, 'tri', d=.12), .06)
        for k in range(4):
            x = np.arange(int(.3 * SR)) / SR
            add(t0 + k * beat, np.sin(2 * np.pi * (48 + 90 * np.exp(-x * 30)) * x) * np.exp(-x * 10), .45)  # kick
            if k % 2: add(t0 + k * beat, noise(.16, .05), .16)  # snare
            add(t0 + k * beat + beat / 2, noise(.04, .01), .07)  # hat
        add(t0, osc(mid(ch[0] - 24), bar * .9, 'tri', d=bar * .5), .18)  # bass
    music = out.copy(); out[:] = 0
    if spec.get('music'):  # newer original styles (tools/music.py), matched to the old track's loudness
        import importlib.util; mspec = importlib.util.spec_from_file_location('music', os.path.join(ROOT, 'tools/music.py'))
        M = importlib.util.module_from_spec(mspec); mspec.loader.exec_module(M)
        alt = M.STYLES[spec['music']](n / SR, spec['bpm'], rng)[:n]
        alt = np.pad(alt, (0, n - len(alt)))
        music = alt * (np.sqrt(np.mean(music ** 2)) / (np.sqrt(np.mean(alt ** 2)) + 1e-9))
    for B in spec['beats']:  # whoosh into each line, ding on payoff lines
        if B['a'] > 0:
            x = np.arange(int(.3 * SR)) / SR
            add(B['a'] - .12, rng.standard_normal(len(x)) * np.sin(np.pi * x / .3) ** 2, .09)
        if B.get('hit'):
            add(B['a'] + .05, osc(1046.5, .9, d=.35) + osc(1568, .9, d=.25) * .5, .16)
    for a, b in spec.get('counters', []):  # ticking while numbers count up
        k = a
        while k < b: add(k, osc(2200, .03, d=.008), .05); k += .07
    sfx = out.copy()
    duck = np.ones(n)
    if voice is not None:
        v = np.zeros(n); m_ = min(n, len(voice)); v[:m_] = voice[:m_]
        lvl = np.convolve(np.abs(v), np.ones(4410) / 4410, mode='same')
        duck = 1 - .6 * np.clip(lvl / (lvl.max() + 1e-9) * 4, 0, 1)
        mix = music * duck * .8 + sfx * .7 + v * 1.0
    else:
        mix = music + sfx
    if seam:  # wrap the tail that runs past the end back onto the start, then cut to length
        mix[:pad] += mix[n_out:n_out + pad]; mix = mix[:n_out]
    mix = mix / max(1e-9, np.max(np.abs(mix))) * .9
    if not seam:
        fade = int(.3 * SR); mix[:int(.02 * SR)] *= np.linspace(0, 1, int(.02 * SR)); mix[-fade:] *= np.linspace(1, .2, fade)
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())


async def page_for(p, spec):
    b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
    await pg.goto('file://' + os.path.join(ROOT, 'engine/page.html'))
    clean = {k: v for k, v in spec.items()}
    await pg.evaluate(f'SPEC={json.dumps(clean)};F={json.dumps(FACTS)}')
    await pg.evaluate('document.fonts.ready'); await pg.evaluate('preload()')
    return b, pg


async def frames(spec, tmp):
    N = int(round(spec['duration'] * FPS))
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp], stdin=subprocess.PIPE)
    async with async_playwright() as p:
        b, pg = await page_for(p, spec)
        for f in range(N):
            await pg.evaluate(f'render({f / FPS})')
            ff.stdin.write(await pg.screenshot(type='jpeg', quality=90))
        await b.close()
    ff.stdin.close()
    if ff.wait() != 0: raise SystemExit('ffmpeg failed')


async def preview(spec, times, path):
    from PIL import Image
    import io
    async with async_playwright() as p:
        b, pg = await page_for(p, spec)
        ims = []
        for t in times:
            await pg.evaluate(f'render({t})')
            ims.append(Image.open(io.BytesIO(await pg.screenshot(type='png'))).convert('RGB').resize((360, 640)))
        await b.close()
    sheet = Image.new('RGB', (370 * len(ims), 650), '#000')
    for i, im in enumerate(ims): sheet.paste(im, (5 + 370 * i, 5))
    sheet.save(path, quality=88)


def main():
    spec = json.load(open(sys.argv[1]))
    outdir = os.path.join(ROOT, 'out'); os.makedirs(outdir, exist_ok=True)
    if '--preview' in sys.argv:
        times = [float(x) for x in sys.argv[sys.argv.index('--preview') + 1:]]
        path = os.path.join(outdir, spec['name'] + '_preview.jpg'); asyncio.run(preview(spec, times, path)); print(path); return
    final = os.path.join(outdir, spec['name'] + '.mp4'); vid = final[:-4] + '.v.mp4'; wav = final[:-4] + '.wav'
    asyncio.run(frames(spec, vid))
    vpath = os.path.join(ROOT, 'audio', spec['name'] + '.wav'); voice = None
    if os.path.exists(vpath):
        with wave.open(vpath) as wf:
            sr = wf.getframerate(); v = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(float) / 32768
        voice = np.interp(np.arange(0, len(v) / sr, 1 / SR), np.arange(len(v)) / sr, v)
    synth(spec, wav, voice)
    N = int(round(spec['duration'] * FPS)); exact = f'{N / FPS:.6f}'
    af = ['-af', f'apad,atrim=end={exact},loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '44100', '-t', exact] if spec.get('seamless') else ['-shortest']
    r = subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', vid, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                        '-c:a', 'aac', '-b:a', '160k', *af, '-movflags', '+faststart', final])
    if r.returncode == 0: os.remove(vid); os.remove(wav); print(final)


if __name__ == '__main__':
    main()
