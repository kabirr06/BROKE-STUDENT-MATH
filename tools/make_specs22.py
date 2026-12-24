"""Batch 22 (Dec 24): Wembanyama Christmas Day @ Knicks; rookie salary vs $252M discount extension. Clark format."""
import sys, json; sys.path.insert(0, 'tools')
from make_specs13 import mk, G, R, Y, BL, GOLD
NA = 'Not affiliated with any player, team or league. Before tax. Not financial advice.'
def end(q, tease):
    return (f'{q} <b>Subscribe</b> for {tease}.', f'{q} | Subscribe for {tease}, | and comment who I should do next.',
            dict(text='WHO NEXT?', color=G, label='comment a name'))
S = [
 ('bsm100_pd_wemby_christmas', [
  ('<b>Wembanyama</b> plays the Knicks on <i>Christmas</i>. His salary this season: $16.9M.',
   'Victor Wembanyama plays the Knicks on Christmas Day. | His salary this season? Sixteen point nine million.',
   dict(text='$16.9M', color=GOLD, label='rookie deal, last year')),
  ('That\'s about <b>$205,700 a game</b>. One game = <i>~5 years</i> of a $20/hr job.',
   "That's about two hundred five thousand dollars a game. | One game... | is about five years of a twenty dollar an hour job.",
   dict(text='$206K', color=R, label='per game, pre-tax')),
  ('Next season his reported new deal starts: <b>$252M</b> over 5 years.',
   'Next season, his new deal kicks in. | A reported two hundred fifty-two million, over five years.',
   dict(text='$252M', color=BL, label='5-yr extension')),
  ('With big awards, a bigger max could pay <i>~$303M</i>. He passed: <b>maybe $50M less</b>.',
   'Reports say a bigger max could have paid about three hundred million, | if he hit award goals. | He passed on it. | Maybe fifty million less.',
   dict(text='-$50M?', color=R, label='if eligible (est.)')),
  end('Smart or crazy?', 'more famous paychecks')],
  "Salary $16,868,246 (Hoops Rumors, Spotrac) / 82 games. Reported 5-yr $252M deal from 2027-28; ~$303M at 30% max only if Rose-rule eligible (ESPN, CBS, NBC). Before tax. Not affiliated. Not financial advice."),
]
if __name__ == '__main__':
    for i, (n, items, foot) in enumerate(S):
        hook = items[0][0]
        for t in ('<b>', '</b>', '<i>', '</i>'): hook = hook.replace(t, '')
        mk(n, 41 + i, 'black-gold', hook, items, foot, i + 12)
        v = json.load(open(f'voice/{n}.json'))
        v.update(voice='am_adam', speed=1.08, gap=.5, pause=.62, stop=.45)
        json.dump(v, open(f'voice/{n}.json', 'w'), indent=1)
