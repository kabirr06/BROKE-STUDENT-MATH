"""Batch 20 (Dec 22): Mariah Carey Christmas-song royalties (Billboard 2022 estimates via CNBC Dec 2024). Clark format."""
import sys, json; sys.path.insert(0, 'tools')
from make_specs13 import mk, G, R, Y, BL, GOLD
NA = 'Not affiliated with any person or company named. Before tax. Not financial advice.'
def end(q, tease):
    return (f'{q} <b>Subscribe</b> for {tease}.', f'{q} | Subscribe for {tease}, | and comment who I should do next.',
            dict(text='WHO NEXT?', color=G, label='comment a name'))
S = [
 ('bsm98_pd_mariah_christmas', [
  ('In 2022 alone, one song from <b>1994</b> paid Mariah Carey about <i>$3 million</i>.',
   'In 2022 alone, one Christmas song from 1994... | paid Mariah Carey about three million dollars.',
   dict(text='~$3M', color=R, label='her cut, 2022 (est.)')),
  ('That year the whole song made about <b>$8.5 million</b> worldwide.',
   'That year, the whole song made about eight and a half million dollars. | Worldwide.',
   dict(text='$8.5M', color=GOLD, label='song total, 2022 (est.)')),
  ('Sony kept about <b>$3.4M</b> of the recording money. Mariah got <i>$2.7M to $3.3M</i>.',
   'Her label kept about three point four million of the recording money. | Mariah got roughly two point seven to three point three.',
   dict(text='$3.4M', color=BL, label="Sony's recording share")),
  ('About $3M for one song = <b>33 years</b> of a typical big-company worker\'s pay.',
   "That's about three million dollars for one song. | Thirty-three years of pay for a typical worker at a big company.",
   dict(text='33 YEARS', color=R, label='$3.0M ÷ $89,744')),
  end('Best Christmas song ever?', 'more celebrity paychecks')],
  "Billboard 2022 estimates (CNBC, Dec 2024): song $8.5M; Sony $3.4M; Carey $2.7M-$3.3M. Contract terms not public. $3.0M / $89,744 median S&P 500 worker pay 2025 (AP/Equilar) = 33 yrs. " + NA),
]
if __name__ == '__main__':
    for i, (n, items, foot) in enumerate(S):
        hook = items[0][0]
        for t in ('<b>', '</b>', '<i>', '</i>'): hook = hook.replace(t, '')
        mk(n, 39 + i, 'black-gold', hook, items, foot, i + 10)
        v = json.load(open(f'voice/{n}.json'))
        v.update(voice='am_adam', speed=1.08, gap=.5, pause=.62, stop=.45)
        json.dump(v, open(f'voice/{n}.json', 'w'), indent=1)
