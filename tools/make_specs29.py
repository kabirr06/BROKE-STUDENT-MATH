"""Batch 29 (Dec 31): MrBeast's Squid Game video hit 1B views; he posted $3.7M ad revenue vs ~$3.5M cost."""
import sys, json; sys.path.insert(0, 'tools')
from make_specs13 import mk, G, R, Y, BL, GOLD
S = [
 ('bsm109_pd_mrbeast_squid_game', [
  ("<b>MrBeast's</b> Squid Game video hit 1 billion views. YouTube paid <i>$3.7M</i>.",
   "MrBeast's Squid Game video just hit one billion views. | YouTube paid out about three point seven million dollars for it.",
   dict(text='$3.7M', color=GOLD, label='YouTube revenue')),
  ("That's about <b>$3.70</b> for every 1,000 views.",
   "That's about | three dollars seventy | for every thousand views.",
   dict(text='$3.70', color=G, label='per 1,000 views')),
  ("It cost ~<b>$3.5M</b>: ~$2M to build, ~$1.5M in prizes (incl. the <i>$456K</i> winner).",
   "But he said it cost about three and a half million to make. | Two million to build, | one and a half million in prizes, | including the winner's four hundred fifty-six thousand.",
   dict(text='$3.5M', color=R, label='cost to make')),
  ("YouTube money minus cost: about <b>$200K</b>, before sponsor money.",
   "So YouTube money alone covered the cost, | with about two hundred thousand to spare, | before sponsor money.",
   dict(text='~$200K', color=BL, label='revenue - cost')),
  ("Worth it? <b>Subscribe</b> for more famous paychecks.",
   "Would you spend three and a half million on one video? | Subscribe for more famous paychecks, | and comment a name.",
   dict(text='WORTH IT?', color=G, label='comment a name'))],
  'YouTube revenue $3,700,115.55 since Nov 24 2021 (MrBeast X post, Dec 26 2026, via Tubefilter). Cost ~$2M + ~$1.5M prizes incl. $456K (his 2021 post). '
  'Est.: before tax; excludes Brawl Stars sponsorship.'),
]
if __name__ == '__main__':
    for i, (n, items, foot) in enumerate(S):
        hook = items[0][0]
        for t in ('<b>', '</b>', '<i>', '</i>'): hook = hook.replace(t, '')
        mk(n, 50 + i, 'black-gold', hook, items, foot, i + 10)
        v = json.load(open(f'voice/{n}.json')); v.update(voice='am_adam', speed=1.08, gap=.5, pause=.62, stop=.45)
        json.dump(v, open(f'voice/{n}.json', 'w'), indent=1)
