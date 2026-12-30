"""Batch 28 (Dec 30): DeMar DeRozan gave back $2.27M to leave the Nuggets (waived Dec 28 2026)."""
import sys, json; sys.path.insert(0, 'tools')
from make_specs13 import mk, G, R, Y, BL, GOLD
S = [
 ('bsm108_pd_derozan_gave_back', [
  ("<b>DeMar DeRozan</b> just gave up <i>$2.27M</i> to get out of his contract.",
   "DeMar DeRozan just gave up | two point two seven million dollars | to get out of his contract.",
   dict(text='$2.27M', color=GOLD, label='given up')),
  ("His Nuggets deal: one year at the minimum, <b>$3.88M</b>.",
   "His Nuggets deal was one year, at the veteran minimum. | Three point eight eight million.",
   dict(text='$3.88M', color=G, label='1-yr minimum')),
  ("Waived Dec 28. Paid through waivers: <b>72 of 174 days</b>. He <i>gave up</i> the rest.",
   "Denver waived him on December twenty-eighth. | Counting his days on waivers, he gets paid for seventy-two of a hundred seventy-four. | He gave up the rest.",
   dict(text='72 DAYS', color=R, label='of 174 paid')),
  ("The median S&P 500 employee made <b>$89,744</b> in 2025. That's <i>25 years</i> of pay.",
   "A typical big-company worker made about ninety thousand a year. | DeRozan gave up twenty-five years of that.",
   dict(text='25 YEARS', color=BL, label='vs $89,744 a year')),
  ("Would you? <b>Subscribe</b> for more famous paychecks.",
   "Would you walk away from that? | Subscribe for more famous paychecks, | and comment a name.",
   dict(text='WOULD YOU?', color=G, label='comment a name'))],
  'Report: Jake Fischer via Hoops Rumors, Dec 29. 1-yr min. $3,876,529; paid 72/174 days, gave up $2,272,448 (if unclaimed on waivers). '
  '$2,272,448 / $89,744 = 25.3 yrs. Median S&P 500 employee pay 2025: AP/Equilar.'),
]
if __name__ == '__main__':
    for i, (n, items, foot) in enumerate(S):
        hook = items[0][0]
        for t in ('<b>', '</b>', '<i>', '</i>'): hook = hook.replace(t, '')
        mk(n, 49 + i, 'black-gold', hook, items, foot, i + 9)
        v = json.load(open(f'voice/{n}.json')); v.update(voice='am_adam', speed=1.08, gap=.5, pause=.62, stop=.45)
        json.dump(v, open(f'voice/{n}.json', 'w'), indent=1)
