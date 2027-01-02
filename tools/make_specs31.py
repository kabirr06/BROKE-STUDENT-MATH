"""Batch 31 (Jan 2 2027): Forbes Highest-Paid Musicians of 2026 (Jan 1): The Weeknd No. 2 $330M, Harry Styles No. 4 $220M."""
import sys, json; sys.path.insert(0, 'tools')
from make_specs13 import mk, G, R, Y, BL, GOLD
S = [
 ('bsm111_pd_weeknd_330m', [
  ("<b>The Weeknd</b> made <i>$330M</i> in Forbes' 2026 list. Forbes ranks him No. 2.",
   "The Weeknd made three hundred thirty million dollars in twenty twenty-six. | Forbes ranks him number two.",
   dict(text='$330M', color=GOLD, label='Forbes No. 2')),
  ("65 shows in 2026. Split all $330M evenly: ~<b>$5.1M</b> per show.",
   "He played sixty-five shows this year. | Split it all evenly, | that's about five point one million a show.",
   dict(text='$5.1M', color=G, label='$330M / 65, even split')),
  ("Those 65 shows sold about <b>$500M</b> in tickets.",
   "Those sixty-five shows sold about | five hundred million dollars | in tickets.",
   dict(text='$500M', color=Y, label='2026 ticket sales')),
  ("A median S&P 500 worker ($89,744) would need <b>3,677 years</b>.",
   "A median S and P five hundred worker would need | three thousand six hundred seventy-seven years.",
   dict(text='3,677 YRS', color=R, label='at $89,744 a year')),
  ("Bruno Mars beat him by <b>$15M</b>. <b>Subscribe</b> and comment who's next.",
   "And Bruno Mars beat him | by just fifteen million. | Subscribe, and comment who I decode next.",
   dict(text='$15M', color=BL, label='gap to No. 1 ($345M)'))],
  'Forbes Highest-Paid Musicians 2026 (Matt Craig, Jan 1 2027): pre-tax, Dec 1 2025-Dec 1 2026, after label cuts and fees; music income only. '
  'Per show: even split (est., incl. non-tour income). Median S&P 500 employee pay 2025: AP/Equilar, May 2026.'),
 ('bsm112_pd_harry_styles_220m', [
  ("<b>Harry Styles</b> made <i>$220M</i> in 2026 playing just <i>3 venues</i>.",
   "Harry Styles made two hundred twenty million dollars in twenty twenty-six. | And he played just three venues.",
   dict(text='$220M', color=GOLD, label='Forbes No. 4')),
  ("52 shows: <b>12</b> at Wembley, <b>10</b> in Amsterdam, <b>30</b> at Madison Square Garden.",
   "Fifty-two shows. | Twelve at Wembley, | ten in Amsterdam, | thirty at Madison Square Garden.",
   dict(text='52', color=G, label='shows, 3 venues')),
  ("Split all $220M evenly: ~<b>$4.2M</b> per show.",
   "Split it all evenly, | that's about four point two million a show.",
   dict(text='$4.2M', color=Y, label='$220M / 52, even split')),
  ("A median S&P 500 worker ($89,744) would need <b>2,451 years</b>.",
   "A median S and P five hundred worker would need | two thousand four hundred fifty-one years.",
   dict(text='2,451 YRS', color=R, label='at $89,744 a year')),
  ("Forbes says staying put let him keep <b>far more</b> of the gross. <b>Subscribe</b> for more.",
   "Forbes says staying put instead of touring | let him keep far more of the money. | Subscribe, and comment who I decode next.",
   dict(text='3 VENUES', color=BL, label='London, Amsterdam, NYC'))],
  'Forbes Highest-Paid Musicians 2026 (Matt Craig, Jan 1 2027): pre-tax, Dec 1 2025-Dec 1 2026, after label cuts and fees; music income only. '
  'Per show: even split (est., incl. non-tour income). Median S&P 500 employee pay 2025: AP/Equilar, May 2026.'),
]
if __name__ == '__main__':
    for i, (n, items, foot) in enumerate(S):
        hook = items[0][0]
        for t in ('<b>', '</b>', '<i>', '</i>'): hook = hook.replace(t, '')
        mk(n, 52 + i, 'black-gold', hook, items, foot, i + 13)
        v = json.load(open(f'voice/{n}.json')); v.update(voice='am_adam', speed=1.08, gap=.5, pause=.62, stop=.45)
        json.dump(v, open(f'voice/{n}.json', 'w'), indent=1)
