"""Batch 30 (Jan 1 2027): Forbes Highest-Paid Musicians of 2026 (out Jan 1): Bruno Mars No. 1 at $345M."""
import sys, json; sys.path.insert(0, 'tools')
from make_specs13 import mk, G, R, Y, BL, GOLD
S = [
 ('bsm110_pd_bruno_mars_345m', [
  ("<b>Bruno Mars</b> tops Forbes' highest-paid musicians of 2026: <i>$345M</i>.",
   "Forbes ranks Bruno Mars the highest-paid musician of twenty twenty-six. | Three hundred forty-five million dollars.",
   dict(text='$345M', color=GOLD, label='Forbes No. 1')),
  ("77 stadium shows since April. Split all $345M evenly: ~<b>$4.5M</b> per show.",
   "He played seventy-seven stadium shows since April. | Split his whole haul evenly, | that's about four and a half million a show.",
   dict(text='$4.5M', color=G, label='$345M / 77 shows')),
  ("That's about <b>$945K</b> every single day of the year.",
   "That's about | nine hundred forty-five thousand dollars | every day.",
   dict(text='$945K', color=Y, label='per day, $345M / 365')),
  ("A median S&P 500 worker ($89,744) would need <b>3,844 years</b>.",
   "A median S&P 500 worker would need | three thousand eight hundred forty-four years.",
   dict(text='3,844 YRS', color=R, label='at $89,744 a year')),
  ("Taylor Swift? No. 18 at <b>$72M</b>. <b>Subscribe</b> and comment who's next.",
   "And Taylor Swift? | Number eighteen, at seventy-two million. | Subscribe, and comment who I decode next.",
   dict(text='$72M', color=BL, label='Taylor Swift, No. 18'))],
  'Forbes Highest-Paid Musicians 2026 (Jan 1 2027): pre-tax, Dec 1 2025-Dec 1 2026, after label cuts and fees; music income only. '
  'Per show/day = $345M split evenly (est.; includes non-tour income). Median S&P 500 worker 2025: AP/Equilar.'),
]
if __name__ == '__main__':
    for i, (n, items, foot) in enumerate(S):
        hook = items[0][0]
        for t in ('<b>', '</b>', '<i>', '</i>'): hook = hook.replace(t, '')
        mk(n, 51 + i, 'black-gold', hook, items, foot, i + 11)
        v = json.load(open(f'voice/{n}.json')); v.update(voice='am_adam', speed=1.08, gap=.5, pause=.62, stop=.45)
        json.dump(v, open(f'voice/{n}.json', 'w'), indent=1)
