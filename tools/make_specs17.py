"""Batch 17 (Dec 20): Paycheck Decoded news/evergreen (Clark format, am_adam, sentence pauses).
Conversion: the final line teases the series and asks for names."""
import sys, json; sys.path.insert(0, 'tools')
from make_specs13 import mk, G, R, Y, BL, GOLD
NA = 'Not affiliated with any player, coach, team, school, league or brand. Before tax and fees. Not financial advice.'
def end(q, tease):
    return (f'{q} <b>Subscribe</b> for {tease}.', f'{q} | Subscribe for {tease}, | and comment who I should do next.',
            dict(text='WHO NEXT?', color=G, label='comment a name'))
S = [
 ('bsm90_pd_napier_paid_not_to_coach', [
  ('Florida <b>fired</b> Billy Napier in 2025. It still pays him <i>$7,260 a day</i>.',
   'Florida fired its football coach in 2025. | It still pays him over seven thousand dollars... | a day.',
   dict(text='$7,260/DAY', color=R, label='to NOT coach')),
  ('His buyout: about <b>$20 million</b>. No offset if he gets a new job.',
   'His buyout? About twenty million dollars. | And if he gets a new job, Florida still pays.',
   dict(text='$20M', color=GOLD, label='Napier buyout')),
  ('About $10.6M up front, then <i>$2.65M every July</i>, through 2029.',
   'About ten and a half million up front. | Then two point six five million, every July, through 2029.',
   dict(text='$2.65M/YR', color=BL, label='until July 2029')),
  ('That\'s <b>64 years</b> of a $41,600 job. Every year.',
   "That's sixty-four years of a twenty dollar an hour job. | Every single year.",
   dict(text='64 YEARS', color=R, label='$2.65M ÷ $41,600')),
  end('Fair deal?', 'more pay breakdowns')],
  'Napier fired Oct 2025; ~$20M buyout, ~$10.6M due Nov 2025, $2.65M each July 15 through 2029, no offset (On3, Saturday Down South, WRUF). $2.65M ÷ 365 = $7,260/day. $20/hr full time = $41,600/yr. ' + NA),
 ('bsm91_pd_skubal_per_pitch', [
  ('<b>Tarik Skubal</b> just got $450 million. What\'s <i>one pitch</i> worth?',
   'Tarik Skubal just signed for four hundred fifty million dollars. | So what is one pitch worth?',
   dict(text='SKUBAL', color=GOLD, label='Mets, 9 years, $450M')),
  ('That\'s <b>$50 million</b> a year. A record for any pitcher.',
   "That's fifty million dollars a year. | A record for any pitcher.",
   dict(text='$50M/YR', color=BL, label='record pitcher AAV')),
  ('At 30 starts a year: about <b>$1.67M</b> every start.',
   'At thirty starts a year, | that is about one point seven million... | every time he pitches.',
   dict(text='$1.67M', color=GOLD, label='per start (30 starts)')),
  ('At ~95 pitches a start: <b>$17,500 per pitch</b>. That\'s 5 months of a $20/hr job.',
   'At about ninety-five pitches a start, | one pitch is worth seventeen thousand five hundred dollars. | Five months of a twenty dollar an hour job.',
   dict(text='$17,500', color=R, label='per pitch (estimate)')),
  end('Worth it?', 'part 2 of the record contracts')],
  'Skubal 9 yr / $450M with the Mets ($50M AAV; $30M deferred), finalized Nov 2026 (AP, MLB.com). Per start assumes 30 starts; per pitch assumes ~95 pitches per start. ' + NA),
]
if __name__ == '__main__':
    for i, (n, items, foot) in enumerate(S):
        hook = items[0][0]
        for t in ('<b>', '</b>', '<i>', '</i>'): hook = hook.replace(t, '')
        mk(n, 31 + i, 'black-gold', hook, items, foot, i + 2)
        v = json.load(open(f'voice/{n}.json'))
        v.update(voice='am_adam', speed=1.08, gap=.5, pause=.62, stop=.45)
        json.dump(v, open(f'voice/{n}.json', 'w'), indent=1)
