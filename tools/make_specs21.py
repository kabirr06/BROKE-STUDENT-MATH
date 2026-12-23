"""Batch 21 (Dec 23): Kane Parsons (Backrooms) reported $20M A24 deal (Puck, Dec 4 2026). Clark format."""
import sys, json; sys.path.insert(0, 'tools')
from make_specs13 import mk, G, R, Y, BL, GOLD
NA = 'Not affiliated with any person or company named. Before tax. Not financial advice.'
def end(q, tease):
    return (f'{q} <b>Subscribe</b> for {tease}.', f'{q} | Subscribe for {tease}, | and comment who I should do next.',
            dict(text='WHO NEXT?', color=G, label='comment a name'))
S = [
 ('bsm99_pd_kane_parsons_a24', [
  ('He started <b>The Backrooms</b> on YouTube at 16. Now he reportedly has a <i>$20M</i> A24 deal.',
   'He started The Backrooms on YouTube at sixteen. | Now he reportedly has a twenty million dollar deal with A24.',
   dict(text='$20M', color=R, label='3-yr deal value (reported)')),
  ('His movie cost about <b>$10M</b> to make. It made about <i>$400 million</i> worldwide.',
   'His movie cost about ten million to make. | It made about four hundred million worldwide.',
   dict(text='40x', color=GOLD, label='~$400M ÷ ~$10M budget')),
  ('$20M over 3 years averages about <b>$18K a day</b>.',
   'Twenty million over three years... | averages about eighteen thousand dollars a day.',
   dict(text='$18K/DAY', color=Y, label='$20M ÷ 3 yrs ÷ 365')),
  ('Directing the sequel could reportedly pay him <i>$30M</i> more.',
   'And directing the sequel could reportedly pay him thirty million more. | It is still being negotiated.',
   dict(text='+$30M', color=BL, label='sequel fee, not final')),
  end('Could you do it?', 'more famous paychecks')],
  "Puck via Fangoria, Dec 4 2026: reported $20M 3-yr A24 first-look deal; $30M sequel fee reported, in talks. A24 has not confirmed. Backrooms: ~$400M gross, ~$10M budget. " + NA),
]
if __name__ == '__main__':
    for i, (n, items, foot) in enumerate(S):
        hook = items[0][0]
        for t in ('<b>', '</b>', '<i>', '</i>'): hook = hook.replace(t, '')
        mk(n, 40 + i, 'black-gold', hook, items, foot, i + 11)
        v = json.load(open(f'voice/{n}.json'))
        v.update(voice='am_adam', speed=1.08, gap=.5, pause=.62, stop=.45)
        json.dump(v, open(f'voice/{n}.json', 'w'), indent=1)
