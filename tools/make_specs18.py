"""Batch 18 (Dec 21): Whittingham / Michigan buyout, pegged to Congress passing the Protect College Sports Act (Dec 20)."""
import sys, json; sys.path.insert(0, 'tools')
from make_specs13 import mk, G, R, Y, BL, GOLD
from make_specs17 import NA, end
S = [
 ('bsm92_pd_whittingham_buyout', [
  ('Michigan <b>fired</b> Kyle Whittingham after 12 games. It still owes him about <i>$24.75 million</i>.',
   "Michigan fired Kyle Whittingham after just twelve games. | It still owes him almost twenty-five million dollars.",
   dict(text='$24.75M', color=R, label='to NOT coach')),
  ('Paid monthly over 4 years. That\'s up to about <b>$17,000 a day</b>.',
   'It gets paid monthly, over four years. | That is up to about seventeen thousand dollars... | a day.',
   dict(text='$17K/DAY', color=GOLD, label='$24.75M ÷ 4 years')),
  ('Add salary and signing bonus: up to <b>$35 million</b> for a 6-6 season. About <i>$2.9M a game</i>.',
   'Add his salary and signing bonus, | and one six and six season could cost thirty-five million. | That is about two point nine million a game.',
   dict(text='$2.9M', color=BL, label='per game (12 games)')),
  ('Congress just voted to <b>cap</b> buyouts in <i>new</i> contracts at about one year\'s base pay. His doesn\'t change.',
   "Congress just voted to cap buyouts in new coaching contracts, | at about one year of base salary. | His doesn't change.",
   dict(text='NEW CAP', color=R, label='passed Congress, not yet signed')),
  end('Fair deal?', 'more pay breakdowns')],
  'Whittingham fired Dec 6, 2026 (6-6). ~$24.75M buyout, monthly over 4 years; + $8M salary + $2.3M signing bonus = $35.05M (FootballScoop, Front Office Sports; USA Today lists $25.75M). A new football job could reduce it (Yahoo Sports). ÷ 1,460 days = $16,952/day. ÷ 12 games = $2.92M. Bill: Protect College Sports Act (CBS Sports, Axios): new contracts only, schools with $80M+ athletics revenue. ' + NA),
]
if __name__ == '__main__':
    for i, (n, items, foot) in enumerate(S):
        hook = items[0][0]
        for t in ('<b>', '</b>', '<i>', '</i>'): hook = hook.replace(t, '')
        mk(n, 33 + i, 'black-gold', hook, items, foot, i + 4)
        v = json.load(open(f'voice/{n}.json'))
        v.update(voice='am_adam', speed=1.08, gap=.5, pause=.62, stop=.45)
        json.dump(v, open(f'voice/{n}.json', 'w'), indent=1)
