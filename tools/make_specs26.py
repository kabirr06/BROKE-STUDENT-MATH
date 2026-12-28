"""Batch 26 (Dec 28): Arch Manning's NIL value drop before the Rose Bowl (Texas vs Wake Forest, Jan 1 2027)."""
import sys, json; sys.path.insert(0, 'tools')
from make_specs13 import mk, G, R, Y, BL, GOLD
S = [
 ('bsm106_pd_arch_manning', [
  ("<b>Arch Manning</b>'s NIL valuation dropped <i>$4.3 million</i> in one year.",
   "Arch Manning's NIL valuation dropped | four point three million dollars, in one year.",
   dict(text='-$4.3M', color=R, label='On3 NIL valuation')),
  ('He entered 2025 valued at <b>$6.8M</b>. For 2026: <i>$2.5M</i>.',
   'He entered twenty twenty-five valued at six point eight million. | For twenty twenty-six, two point five million.',
   dict(text='$2.5M', color=GOLD, label='On3, 2026 (July)')),
  ("Heisman winner <b>Jeremiah Smith</b>: <i>$5M</i>. Arch's last listed: $2.5M.",
   "Heisman winner Jeremiah Smith is valued at five million. | Double Arch's last listed two point five.",
   dict(text='2X', color=Y, label='Smith (Dec) vs Arch (Jul)')),
  ('But Arch just threw <b>3 TDs</b> in a 44-18 CFP win. Next: the <i>Rose Bowl</i>.',
   'But Arch just threw three touchdowns in a forty-four to eighteen playoff win. | Next, the Rose Bowl, on New Year\'s Day.',
   dict(text='JAN 1', color=G, label='Rose Bowl vs Wake Forest')),
  ('Comeback or not? <b>Subscribe</b> for more famous paychecks.',
   'Can the Rose Bowl boost his value? | Subscribe for more famous paychecks, | and comment a name.',
   dict(text='WHO NEXT?', color=G, label='comment a name'))],
  'NIL values are On3 estimates, not earnings. Arch: $6.8M entering 2025, $2.5M for 2026 (On3 via RoundtableSports, Jul 13 2026). '
  'Smith: $5M (On3 via Yahoo Sports, Dec 20 2026). CFP: Texas 44, Boise St 18 (Dec 19).'),
]
if __name__ == '__main__':
    for i, (n, items, foot) in enumerate(S):
        hook = items[0][0]
        for t in ('<b>', '</b>', '<i>', '</i>'): hook = hook.replace(t, '')
        mk(n, 47 + i, 'black-gold', hook, items, foot, i + 7)
        v = json.load(open(f'voice/{n}.json')); v.update(voice='am_adam', speed=1.08, gap=.5, pause=.62, stop=.45)
        json.dump(v, open(f'voice/{n}.json', 'w'), indent=1)
