"""Batch 24 (Dec 26): Robert Downey Jr. reported $100M+ for Avengers: Doomsday + Secret Wars; Doomsday's record opening (Dec 18-20 2026)."""
import sys, json; sys.path.insert(0, 'tools')
from make_specs13 import mk, G, R, Y, BL, GOLD
S = [
 ('bsm104_pd_downey_doom', [
  ('Robert Downey Jr. is reportedly getting <b>$100 million+</b> to play <i>Doctor Doom</i>.',
   'Robert Downey Jr. is reportedly getting over one hundred million dollars | to play Doctor Doom.',
   dict(text='$100M+', color=R, label='reported, for 2 films')),
  ('That reportedly covers <b>two movies</b>: Doomsday and Secret Wars. About <i>$50M each</i>.',
   'That reportedly covers two movies, Doomsday and Secret Wars. | So about fifty million dollars each.',
   dict(text='$50M', color=GOLD, label='per film, on average')),
  ('A typical S&P 500 worker makes <b>$89,744</b> a year. To earn $100M? <i>1,114 years</i>.',
   "A typical big-company worker makes about ninety thousand a year. | To earn a hundred million? | Over eleven hundred years.",
   dict(text='1,114 YRS', color=BL, label='at $89,744 a year')),
  ('Worth it? Doomsday opened to <b>$365M</b> in the US & Canada in <i>3 days</i>.',
   'Worth it for Marvel? | Doomsday opened to three hundred sixty-five million in North America, | in three days.',
   dict(text='$365M', color=G, label='US+Canada opening weekend')),
  ('Who should I do next? <b>Subscribe</b> for more famous paychecks.',
   'Who should I do next? | Subscribe for more famous paychecks, | and comment a name.',
   dict(text='WHO NEXT?', color=G, label='comment a name'))],
  'Pay: reported $100M+ salary + bonuses for 2 films (Puck via others, Jul 2024; not confirmed by Marvel). $50M = average. '
  'S&P 500 median worker $89,744 (AP/Equilar, 2025 pay). Opening $365.3M US+Canada, Dec 18-20 (The Numbers/AP).'),
]
if __name__ == '__main__':
    for i, (n, items, foot) in enumerate(S):
        hook = items[0][0]
        for t in ('<b>', '</b>', '<i>', '</i>'): hook = hook.replace(t, '')
        mk(n, 45 + i, 'black-gold', hook, items, foot, i + 5)
        v = json.load(open(f'voice/{n}.json')); v.update(voice='am_adam', speed=1.08, gap=.5, pause=.62, stop=.45)
        json.dump(v, open(f'voice/{n}.json', 'w'), indent=1)
