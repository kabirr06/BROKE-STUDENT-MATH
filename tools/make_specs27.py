"""Batch 27 (Dec 29): Kirby Smart's pay before the Peach Bowl (Georgia vs BYU, CFP quarterfinal, Jan 1 2027)."""
import sys, json; sys.path.insert(0, 'tools')
from make_specs13 import mk, G, R, Y, BL, GOLD
S = [
 ('bsm107_pd_kirby_smart', [
  ("<b>Kirby Smart</b> makes about <i>$36,438 a day</i>. New Year's Day included.",
   "Kirby Smart makes about | thirty-six thousand dollars a day. | New Year's Day included.",
   dict(text='$36,438', color=GOLD, label='per day, avg')),
  ('Georgia pays him <b>$13.3M</b> a year: <i>No. 1</i> on On3\'s coach salary list.',
   'Georgia pays him thirteen point three million a year. | Number one on On three\'s coach salary list.',
   dict(text='$13.3M', color=G, label='a year (On3)')),
  ('The median S&P 500 worker made <b>$89,744</b> in 2025. Kirby: <i>2.5 days</i>.',
   'A typical big-company worker makes eighty-nine thousand a year. | Kirby makes that in two and a half days.',
   dict(text='2.5 DAYS', color=BL, label='vs $89,744 a year')),
  ('His 2024 deal: <b>10 years, $130M</b>. Next: <i>BYU</i>, Peach Bowl, Jan 1.',
   'His twenty twenty-four deal is ten years, a hundred thirty million. | Next up, BYU, in the Peach Bowl, on New Year\'s Day.',
   dict(text='JAN 1', color=Y, label='Peach Bowl vs BYU')),
  ('Worth it? <b>Subscribe</b> for more famous paychecks.',
   'Is he worth it? | Subscribe for more famous paychecks, | and comment a name.',
   dict(text='WHO NEXT?', color=G, label='comment a name'))],
  'Assumes $13.3M/yr (On3 2026 coach salaries) / 365 days. Deal: 10 yrs, $130M (ESPN, May 2024). '
  'Median S&P 500 worker, 2025: $89,744 (AP/Equilar). Peach Bowl vs BYU Jan 1, 4pm ET (Roundtable).'),
]
if __name__ == '__main__':
    for i, (n, items, foot) in enumerate(S):
        hook = items[0][0]
        for t in ('<b>', '</b>', '<i>', '</i>'): hook = hook.replace(t, '')
        mk(n, 48 + i, 'black-gold', hook, items, foot, i + 8)
        v = json.load(open(f'voice/{n}.json')); v.update(voice='am_adam', speed=1.08, gap=.5, pause=.62, stop=.45)
        json.dump(v, open(f'voice/{n}.json', 'w'), indent=1)
