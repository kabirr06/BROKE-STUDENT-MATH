"""Batch 25 (Jan 1 2027): Togi x GoPro (urgent, Kabir request)."""
import sys, json; sys.path.insert(0, 'tools')
from make_specs13 import mk, G, R, Y, BL, GOLD
S = [('bsm109_pd_togi_gopro', [
  ('A YouTuber said he owns <b>1% of GoPro</b>. The stock jumped <i>56% in one day</i>.',
   'A YouTuber said he owns one percent of GoPro. | The stock jumped fifty-six percent in one day.',
   dict(text='+56%', color=G, label='GoPro, Dec 23')),
  ('Streamer <b>Togi</b> posted he holds about <b>2.2 million shares</b>, and asked for a <i>board seat</i>.',
   'Streamer Togi posted that he holds about two point two million shares, | and asked GoPro for a seat on its board.',
   dict(text='2.2M', color=GOLD, label='shares he says he owns')),
  ('GoPro went from about <b>47 cents</b> to <b>73 cents</b>. Trading hit <i>21x</i> a normal day.',
   'The stock went from about forty-seven cents to seventy-three cents. | Trading volume hit twenty-one times a normal day.',
   dict(text='21x', color=BL, label='volume vs average')),
  ('Then <b>Clavicular</b> posted he hadn\'t heard about GoPro <i>for years</i>, "until Togi put it on the timeline."',
   "Then streamer Clavicular posted that he hadn't heard about GoPro for years, | until Togi put it on the timeline.",
   dict(text='CLAVICULAR', color=Y, label='on X, Dec 23')),
  ('By Dec 28 it hit <b>90 cents</b>, almost double in 5 days. New Year\'s Eve? <i>69.5 cents</i>.',
   'By December twenty-eighth it hit ninety cents, | almost double in five days. | By New Year\'s Eve? | Sixty-nine and a half cents.',
   dict(text='69.5¢', color=R, label='close, Dec 31')),
  ('No filing confirms his stake, and the merger vote moved to <b>Feb 18</b>. <b>Subscribe</b> for more.',
   'No filing confirms his stake, | and the merger vote just moved to February eighteenth. | Subscribe, | and comment who I should do next.',
   dict(text='FEB 18', color=G, label='merger vote (SEC filing)'))],
  'Togi (Shane Stoffer) posts on X Dec 23 2026 (about 2,177,613 shares, ~1%; stake not confirmed by any filing). GPRO closed +56.1% at $0.73 Dec 23 (~$0.47 prior close), volume 189.5M, ~21x average (NY Post); +25.9% to $0.90 Dec 28; $0.695 Dec 31. Merger vote moved to Feb 18 2027 (GoPro 8-K, Dec 31). Not affiliated with any person or company named. Not financial advice.')]
if __name__ == '__main__':
    for n, items, foot in S:
        hook = items[0][0]
        for t in ('<b>', '</b>', '<i>', '</i>'): hook = hook.replace(t, '')
        mk(n, 50, 'black-gold', hook, items, foot, 3)
        v = json.load(open(f'voice/{n}.json')); v.update(voice='am_adam', speed=1.08, gap=.5, pause=.62, stop=.45)
        json.dump(v, open(f'voice/{n}.json', 'w'), indent=1)
