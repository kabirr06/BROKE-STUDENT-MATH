"""Batch 23 (Dec 25): Karl-Anthony Towns $220M Knicks extension (reported Dec 24 2026)."""
import sys, json; sys.path.insert(0, 'tools')
from make_specs13 import mk, G, R, Y, BL, GOLD
NA = 'Not affiliated with any person, team or league. Before tax. Not financial advice.'
S = [
 ('bsm103_pd_towns_220m', [
  ('Karl-Anthony Towns just agreed to <b>$220 million</b>. He could have asked for <i>$50M more</i>.',
   'Karl-Anthony Towns just agreed to two hundred twenty million dollars. | He could have asked for fifty million more.',
   dict(text='$220M', color=R, label='4-year Knicks extension')),
  ('That\'s <b>$55M a year</b> on average. About <i>$6,279 an hour</i>.',
   "That's fifty-five million dollars a year, on average. | About sixty-three hundred dollars an hour, every hour.",
   dict(text='$6,279/HR', color=GOLD, label='$55M / 8,760 hrs')),
  ('A typical S&P 500 worker\'s <b>whole year</b> ($89,744)? He makes it in about <i>14 hours</i>.',
   "A typical big-company worker's whole year of pay? | He makes it in about fourteen hours.",
   dict(text='14.3 HRS', color=BL, label='to earn $89,744')),
  ('His max was reported at up to <b>$272M</b>. Why take less? Reports say <i>Brunson</i>.',
   'His max was reported at up to two hundred seventy-two million. | Why take less? | Reports say the Knicks want room to pay Jalen Brunson.',
   dict(text='$50M+', color=R, label='less than his max')),
  ('Who should I do next? <b>Subscribe</b> for more athlete paychecks.',
   'Who should I do next? | Subscribe for more athlete paychecks, | and comment a name.',
   dict(text='WHO NEXT?', color=G, label='comment a name'))],
  'Reported 4-yr $220M deal (Yahoo Sports, Reuters/FLM, Dec 24 2026); $55M avg/yr / 8,760 h (24/7). S&P 500 median worker $89,744 (AP/Equilar, 2025 pay). '
  'Max reported $272M-$276M. Before tax. Not affiliated. Not financial advice.'),
]
if __name__ == '__main__':
    for i, (n, items, foot) in enumerate(S):
        hook = items[0][0]
        for t in ('<b>', '</b>', '<i>', '</i>'): hook = hook.replace(t, '')
        mk(n, 44 + i, 'black-gold', hook, items, foot, i + 4)
        v = json.load(open(f'voice/{n}.json')); v.update(voice='am_adam', speed=1.08, gap=.5, pause=.62, stop=.45)
        json.dump(v, open(f'voice/{n}.json', 'w'), indent=1)
