"""Batch 25 (Dec 27): Heisman winner Jeremiah Smith: $5M NIL vs NFL No. 2 pick money (Ohio State retention talk, Dec 19 2026)."""
import sys, json; sys.path.insert(0, 'tools')
from make_specs13 import mk, G, R, Y, BL, GOLD
S = [
 ('bsm105_pd_jeremiah_smith', [
  ('Heisman winner <b>Jeremiah Smith</b> has an NIL value of <i>$5 million</i>.',
   "Heisman winner Jeremiah Smith has an NIL value of | five million dollars.",
   dict(text='$5M', color=GOLD, label='On3 NIL valuation')),
  ('Ohio State backers are reportedly exploring a package to <b>keep him</b> one more year.',
   'And Ohio State backers are reportedly exploring a package | to keep him one more year.',
   dict(text='STAY?', color=Y, label='reported, no figure yet')),
  ("ESPN's Field Yates mocks him at <b>No. 2</b>. The 2026 No. 2 pick got <i>$54.6M</i>.",
   "But ESPN's Field Yates mocks him at number two. | Last April's number two pick got fifty-four point six million.",
   dict(text='$54.6M', color=G, label='2026 No. 2 pick, 4 years')),
  ('That averages <b>$13.65M a year</b>. About <i>2.7x</i> his NIL value.',
   'That averages about thirteen point seven million a year. | Nearly two point seven times his NIL value.',
   dict(text='2.7X', color=R, label='per year vs NIL value')),
  ('Stay or go? <b>Subscribe</b> for more famous paychecks.',
   'Would you stay, or go? | Subscribe for more famous paychecks, | and comment a name.',
   dict(text='STAY/GO?', color=G, label='comment a name'))],
  'NIL: On3 est. $5M (Dec 18, via EssentiallySports), not earnings. Package: Tim May report, no figure. '
  'Mock: Field Yates, ESPN, Dec 16. 2026 No. 2 pick D. Bailey: 4 yrs, $54.6M (B/R). Avg = $54.6M/4.'),
]
if __name__ == '__main__':
    for i, (n, items, foot) in enumerate(S):
        hook = items[0][0]
        for t in ('<b>', '</b>', '<i>', '</i>'): hook = hook.replace(t, '')
        mk(n, 46 + i, 'black-gold', hook, items, foot, i + 6)
        v = json.load(open(f'voice/{n}.json')); v.update(voice='am_adam', speed=1.08, gap=.5, pause=.62, stop=.45)
        json.dump(v, open(f'voice/{n}.json', 'w'), indent=1)
