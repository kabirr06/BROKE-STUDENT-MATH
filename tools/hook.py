"""Add a 2-second hook card (payoff number + question) to the start of a rendered Short.
usage: python3 tools/hook.py out/<name>.mp4 "<big line>" "<small line>" out_hook/<name>.mp4
The card is fully visible on frame 0 (what the feed shows first), pops in, then fades out by 2.0s."""
import asyncio, os, subprocess, sys, tempfile
from playwright.async_api import async_playwright

FPS, N = 30, 60  # 2.0 s

HTML = """<html><head><style>
html,body{margin:0;background:transparent}
#w{position:absolute;left:0;top:0;width:1080px;height:1920px}
#c{position:absolute;left:60px;right:60px;top:300px;height:600px;border-radius:44px;background:rgba(8,11,20,.94);
 box-shadow:0 0 0 6px #ffcf4a;display:flex;flex-direction:column;align-items:center;justify-content:center;transform-origin:50% 50%;
 font-family:Montserrat,Inter,sans-serif;color:#fff;text-align:center}
#p{font-weight:800;font-size:34px;letter-spacing:4px;background:#ffcf4a;color:#0e1424;padding:10px 26px;border-radius:40px;margin-bottom:34px}
#b{font-weight:900;font-size:BIGpx;line-height:1.02;color:#ffcf4a;letter-spacing:-2px;padding:0 30px}
#s{font-weight:800;font-size:60px;line-height:1.1;margin-top:30px;padding:0 40px}
</style></head><body><div id=w><div id=c><div id=p>DO THE MATH</div><div id=b>BIG</div><div id=s>SMALL</div></div></div></body></html>"""


async def frames(big, small, d):
    size = 150 if len(big) <= 14 else 118 if len(big) <= 20 else 96
    html = HTML.replace('BIGpx', f'{size}px').replace('>BIG<', f'>{big}<').replace('>SMALL<', f'>{small}<')
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.set_content(html); await pg.evaluate('document.fonts.ready')
        for i in range(N):
            t = i / FPS
            sc = 0.94 + 0.10 * min(1, t / .12) - 0.04 * min(1, max(0, t - .12) / .12)  # 0.94 -> 1.04 -> 1.0
            sc += 0.015 * __import__('math').sin(t * 9) * (t < 1.6)                       # subtle pulse
            op = 1 if t < 1.7 else max(0, 1 - (t - 1.7) / .3)
            await pg.evaluate(f"c.style.transform='scale({sc:.4f})';c.style.opacity='{op:.3f}'")
            await pg.screenshot(path=f'{d}/f{i:03d}.png', omit_background=True)
        await b.close()


def main(src, big, small, dst):
    with tempfile.TemporaryDirectory() as d:
        asyncio.run(frames(big, small, d))
        os.makedirs(os.path.dirname(dst) or '.', exist_ok=True)
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', src, '-framerate', str(FPS), '-i', f'{d}/f%03d.png',
                        '-filter_complex', '[1:v]format=rgba[o];[0:v][o]overlay=0:0:eof_action=pass[v]',
                        '-map', '[v]', '-map', '0:a?', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p',
                        '-c:a', 'copy', '-movflags', '+faststart', dst], check=True)


if __name__ == '__main__':
    main(*sys.argv[1:5])
