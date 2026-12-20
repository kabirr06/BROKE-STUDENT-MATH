"""Batch 16 (Dec 20): follow-ups to the Clark breakout (874 views in a day).
Same format as bsm80 Clark (black-gold coin-jar split, 5 beats, CTA at end), with the single voice (am_adam)
and sentence-level pauses ("|" = reveal pause) used since batch 15."""
import sys, json; sys.path.insert(0, 'tools')
from make_specs13 import mk, end, G, R, Y, BL, GOLD
NA = 'Not affiliated with any player, team, league or brand. Before tax and fees. Not financial advice.'
S = [
 ('bsm87_pd_reese_salary_share', [
  ('<b>Angel Reese</b> made about $14M in 2026. Her WNBA pay?',
   'Angel Reese made about fourteen million dollars this year. | Her WNBA pay?',
   dict(text='REESE', color=GOLD, label='about $14M in 2026')),
  ('On the court: about <i>$446K</i>.',
   'From basketball? | About four hundred forty-six thousand.',
   dict(text='$446K', color=BL, label='WNBA pay, 2026')),
  ('That\'s about <b>3%</b> of what she made.',
   "That's about three percent. | Of everything she made.",
   dict(text='3%', color=GOLD, label='WNBA pay ÷ total')),
  ('The other <b>97%</b>? Endorsements, including her own Reebok shoe.',
   'The other ninety-seven percent? | Endorsements. | Including her own Reebok shoe.',
   dict(text='97% OFF-COURT', color=R, label='brand deals > salary')),
  end('Clark or Reese?')],
  'Sportico highest-paid female athletes 2026 (via Bleacher Report): Reese ~$445,700 WNBA pay + ~$14M endorsements. Reebok signature shoe (Black Enterprise). ' + NA),
 ('bsm88_pd_serena_offcourt', [
  ('<b>Serena Williams</b> is the highest-paid woman athlete of 2026.',
   'Serena Williams is the highest-paid woman athlete of 2026. | And she barely played.',
   dict(text='SERENA', color=GOLD, label='No. 1, Forbes 2026')),
  ('She made <i>$40.2M</i>. From tennis? Just <b>$200K</b>.',
   'She made forty point two million dollars. | From tennis? | Just two hundred thousand.',
   dict(text='$40.2M', color=BL, label='total, Forbes estimate')),
  ('That\'s <b>0.5%</b>. The other 99.5% came off the court.',
   "That's half of one percent. | The rest came off the court.",
   dict(text='0.5%', color=GOLD, label='$200K ÷ $40.2M')),
  ('Off the court alone: about <b>$4,566 an hour</b>. Day and night.',
   'Off the court alone, that is about four thousand, five hundred dollars an hour. | Day and night.',
   dict(text='$4,566/HR', color=R, label='$40M ÷ 8,760 hours')),
  end('Smart move?')],
  "Forbes World's Highest-Paid Female Athletes 2026 (published Dec 17): Serena Williams ~$40.2M = ~$40M off-court + ~$200K competition. Hourly = $40M ÷ 8,760 h. " + NA),
 ('bsm89_pd_bueckers_unrivaled', [
  ('<b>Paige Bueckers</b> went No. 1. Her 4-year WNBA deal: <i>$348,198</i>.',
   'Paige Bueckers went number one. | Her four-year WNBA rookie deal? | Three hundred forty-eight thousand. Total.',
   dict(text='BUECKERS', color=GOLD, label='No. 1 pick, 2025')),
  ('Then <b>Unrivaled</b>, a 3-on-3 league, paid her <i>$350K+</i>. One season.',
   'Then Unrivaled, a three-on-three league, paid her over three hundred fifty thousand. | For one season.',
   dict(text='$350K+', color=BL, label='Unrivaled, year 1')),
  ('One winter beat <b>four years</b> of her WNBA contract.',
   'One winter. | More than four years of her WNBA contract.',
   dict(text='1 WINTER > 4 YRS', color=R, label='$350K+ vs $348,198')),
  ('Now the new WNBA deal pays her about <b>$500K</b>, up from $80K.',
   'Now the new WNBA deal pays her about five hundred thousand. | Up from eighty.',
   dict(text='$500K', color=GOLD, label='2026 WNBA salary')),
  end('Fair?')],
  'Rookie deal $348,198 over 4 years (Spotrac via NBC). Unrivaled first-year pay $350K+ (Front Office Sports). 2026 salary ~$500K under new CBA, up from $80,408 (Spotrac via Pro Football Network). ' + NA),
]
if __name__ == '__main__':
    for i, (n, items, foot) in enumerate(S):
        mk(n, 28 + i, 'black-gold', items[0][0].replace('<b>', '').replace('</b>', '').replace('<i>', '').replace('</i>', ''), items, foot, i + 5)
        v = json.load(open(f'voice/{n}.json'))
        v.update(voice='am_adam', speed=1.08, gap=.5, pause=.62, stop=.45)
        v['lines'][-1] = v['lines'][-1].replace('? Subscribe', '? | Subscribe')
        json.dump(v, open(f'voice/{n}.json', 'w'), indent=1)
