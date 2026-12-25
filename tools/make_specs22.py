"""Batch 22 (Dec 25): Ronaldo -> long-form funnel; Haaland Boxing Day."""
import sys, json; sys.path.insert(0, 'tools')
from make_specs13 import mk, G, R, Y, BL, GOLD
NA = 'Not affiliated with any person, club or brand named. Before tax. Not financial advice.'
FB = "Forbes World's Highest-Paid Athletes 2026 (May 2025-May 2026, pre-tax, pre-fees). "
S = [
 ('bsm101_pd_ronaldo_top1pct_funnel', [
  ('A <b>top 1%</b> earner needs a whole year. Ronaldo needs <i>19 hours</i>.',
   'A top one percent earner in America needs a whole year to make their money. | Cristiano Ronaldo needs nineteen hours.',
   dict(text='19H 44M', color=R, label='to earn $675,602')),
  ('The IRS line for the top 1%: <b>$675,602</b> a year.',
   'To be in the top one percent, the IRS says you need six hundred seventy-five thousand dollars a year.',
   dict(text='$675,602', color=GOLD, label='top 1% cutoff (IRS)')),
  ('Ronaldo made <b>$300 million</b>. About <i>$34,247 an hour</i>.',
   'Ronaldo made three hundred million dollars. | That is about thirty-four thousand dollars an hour.',
   dict(text='$34,247/HR', color=BL, label='$300M / 8,760 hrs')),
  ('All <b>25</b> of the highest-paid athletes do it in <i>under 4 days</i>.',
   'And all twenty-five of the highest-paid athletes do it in under four days.',
   dict(text='< 4 DAYS', color=R, label='all top 25')),
  ('Full ranking of all 25 is on my channel. <b>Subscribe</b> for more.',
   'The full ranking of all twenty-five is on my channel. | Subscribe, | and comment who surprised you.',
   dict(text='ALL 25', color=G, label='full video on the channel'))],
  FB + 'Top 1% AGI cutoff $675,602 (IRS SOI, tax year 2023). $300M / 8,760 h = $34,247/h; $675,602 / $34,247 = 19.7 h. ' + NA),
 ('bsm102_pd_haaland_boxing_day', [
  ('On <b>Boxing Day</b>, Erling Haaland makes about <i>$219,178</i>.',
   'On Boxing Day, Erling Haaland makes about two hundred nineteen thousand dollars.',
   dict(text='$219,178', color=R, label='one day of his pay')),
  ('He made <b>$80 million</b> in a year. Salary plus sponsors.',
   'He made eighty million dollars in a year. | Salary, plus sponsors.',
   dict(text='$80M', color=GOLD, label='Forbes 2026')),
  ('That\'s about <b>$9,132 an hour</b>. Even while he sleeps.',
   "That's about nine thousand dollars an hour. | Even while he sleeps.",
   dict(text='$9,132/HR', color=BL, label='$80M / 8,760 hrs')),
  ('A typical worker\'s <b>whole year</b> ($89,744)? He makes it in <i>under 10 hours</i>.',
   "A typical worker's whole year of pay? | He makes it in under ten hours.",
   dict(text='9.8 HRS', color=R, label='to earn $89,744')),
  ('Who should I do next? <b>Subscribe</b> for more athlete paychecks.',
   'Who should I do next? | Subscribe for more athlete paychecks, | and comment a name.',
   dict(text='WHO NEXT?', color=G, label='comment a name'))],
  FB + 'Haaland $80M / 365 = $219,178/day; / 8,760 = $9,132/h. Median S&P 500 worker pay $89,744 (AP/Equilar 2026). ' + NA),
]
if __name__ == '__main__':
    for i, (n, items, foot) in enumerate(S):
        hook = items[0][0]
        for t in ('<b>', '</b>', '<i>', '</i>'): hook = hook.replace(t, '')
        mk(n, 42 + i, 'black-gold', hook, items, foot, i + 2)
        v = json.load(open(f'voice/{n}.json')); v.update(voice='am_adam', speed=1.08, gap=.5, pause=.62, stop=.45)
        json.dump(v, open(f'voice/{n}.json', 'w'), indent=1)
