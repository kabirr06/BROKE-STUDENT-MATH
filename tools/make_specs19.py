"""Batch 19 (Dec 21): 5 viral Paycheck Decoded Shorts from verified CEO/athlete data (holiday angles)."""
import sys, json; sys.path.insert(0, 'tools')
from make_specs13 import mk, G, R, Y, BL, GOLD
NA = 'Not affiliated with any person or company named. Before tax. Not financial advice.'
CEO = 'Equilar | New York Times 100 Highest-Paid CEOs (Jun 2026), FY2025 total pay (stock at grant-date value). Median S&P 500 worker pay $89,744 (AP/Equilar 2026). '
def end(q, tease):
    return (f'{q} <b>Subscribe</b> for {tease}.', f'{q} | Subscribe for {tease}, | and comment who I should do next.',
            dict(text='WHO NEXT?', color=G, label='comment a name'))
S = [
 ('bsm93_pd_musk_21_seconds', [
  ('Elon Musk makes a typical worker\'s <b>whole year</b> of pay in <i>21 seconds</i>.',
   "Elon Musk makes a typical worker's whole year of pay... | in twenty-one seconds.",
   dict(text='21 SEC', color=R, label='to earn $89,744')),
  ('His 2025 pay package was valued at <b>$132.3 billion</b>. In stock.',
   'His 2025 pay package was valued at one hundred thirty-two billion dollars. | All in stock.',
   dict(text='$132.3B', color=GOLD, label='2025 pay (Equilar)')),
  ('Spread over a year, that\'s about <b>$4,195 every second</b>.',
   "Spread over a year, | that's about four thousand two hundred dollars... | every second.",
   dict(text='$4,195/SEC', color=BL, label='$132.3B ÷ 31.5M seconds')),
  ('The catch: he only gets it if Tesla hits <i>huge</i> targets. And his salary? <b>$0</b>.',
   'The catch? | He only gets it if Tesla hits huge targets. | And his salary? | Zero.',
   dict(text='$0 SALARY', color=R, label='stock award only')),
  end('Fair?', 'more CEO pay breakdowns')],
  CEO + '$132,298,849,867 / 31,536,000 s = $4,195/s; $89,744 / $4,195 = 21.4 s. Award vests only if targets are met. ' + NA),
 ('bsm94_pd_cook_new_years', [
  ('By <b>10:35am</b> on New Year\'s Day, Tim Cook has made your <i>whole year</i>.',
   "By ten thirty-five in the morning, on New Year's Day, | Tim Cook has already made a typical worker's whole year.",
   dict(text='10:35 AM', color=R, label='January 1')),
  ('Apple\'s CEO got <b>$74.3 million</b> for 2025.',
   "Apple's CEO got seventy-four point three million dollars for 2025.",
   dict(text='$74.3M', color=GOLD, label='2025 pay (Equilar)')),
  ('That\'s about <b>$8,481 an hour</b>. Every hour. Even asleep.',
   "That's about eight thousand five hundred dollars an hour. | Every hour of the year. | Even while he sleeps.",
   dict(text='$8,481/HR', color=BL, label='$74.3M ÷ 8,760 hrs')),
  ('A typical worker makes <b>$89,744</b>. He passes that in <i>10.6 hours</i>.',
   'A typical worker at a big company makes about ninety thousand. | He passes that in ten and a half hours.',
   dict(text='10.6 HRS', color=R, label='to earn $89,744')),
  end('Still getting up for work Jan 2?', 'more CEO pay math')],
  CEO + 'Tim Cook $74,294,811 / 8,760 h = $8,481/h; $89,744 / $8,481 = 10.58 h after midnight Jan 1 = 10:35am. ' + NA),
 ('bsm95_pd_200_years', [
  ('Your CEO makes in <b>one year</b> what you\'d make in <i>200 years</i>.',
   "Your CEO makes in one year | what you would make in two hundred.",
   dict(text='200 YEARS', color=R, label='typical pay gap')),
  ('That\'s the typical gap at America\'s <b>biggest companies</b>.',
   "That's the typical gap at America's biggest companies.",
   dict(text='200 : 1', color=GOLD, label='median CEO pay ratio, 2025')),
  ('Typical S&P 500 CEO: <b>$17.7 million</b>. Typical worker: <b>$89,744</b>.',
   'The typical CEO made seventeen point seven million dollars. | The typical worker? | About ninety thousand.',
   dict(text='$17.7M', color=BL, label='median CEO pay (AP)')),
  ('Start working in <b>1826</b> and you\'d <i>just</i> be catching up.',
   'Start working in eighteen twenty-six... | and you would just about be catching up today.',
   dict(text='1826', color=R, label='200 years ago')),
  end('Does that seem fair?', 'more pay gaps')],
  'AP/Equilar CEO Pay Study (May 2026): median S&P 500 CEO pay $17.7M; median worker $89,744; median pay ratio 200:1 (half of companies at 200 years or more). ' + NA),
 ('bsm96_pd_figma_ceo_per_hour', [
  ('This CEO made a typical worker\'s <b>yearly pay</b>... <i>every hour</i> of 2025.',
   "This CEO made a typical worker's yearly pay... | every single hour of 2025.",
   dict(text='EVERY HOUR', color=R, label='all of 2025')),
  ('Dylan Field, Figma\'s CEO: <b>$864.4 million</b>.',
   "Dylan Field, the CEO of Figma. | Eight hundred sixty-four million dollars.",
   dict(text='$864.4M', color=GOLD, label='2025 pay (Equilar)')),
  ('That\'s <b>$98,671 an hour</b>. A typical worker makes $89,744 a <i>year</i>.',
   "That's about ninety-nine thousand dollars an hour. | A typical worker makes ninety thousand... | a year.",
   dict(text='$98,671/HR', color=BL, label='$864.4M ÷ 8,760 hrs')),
  ('More than the CEOs of <b>Apple, Microsoft and Citi</b> combined. <i>Times three.</i>',
   'That is more than the CEOs of Apple, Microsoft and Citigroup combined. | Times three.',
   dict(text='3.2×', color=R, label='vs Cook + Nadella + Fraser')),
  end('Did you know his name?', 'more CEO paychecks')],
  CEO + 'Field $864,358,634 / 8,760 = $98,671/h. Cook $74.3M + Nadella $96.5M + Fraser $95.8M = $266.5M; 864.4/266.5 = 3.24. ' + NA),
 ('bsm97_pd_ronaldo_christmas', [
  ('While you open presents on <b>Christmas</b>, Ronaldo makes <i>$821,918</i>.',
   'While you open presents on Christmas, | Cristiano Ronaldo makes eight hundred twenty-one thousand dollars.',
   dict(text='$821,918', color=R, label='on Christmas Day')),
  ('He made <b>$300 million</b> in a year. The most of any athlete.',
   'He made three hundred million dollars in a year. | The most of any athlete on Earth.',
   dict(text='$300M', color=GOLD, label='Forbes 2026 No. 1')),
  ('That\'s <b>$34,247 an hour</b>. Even during Christmas dinner.',
   "That's about thirty-four thousand dollars an hour. | Even during Christmas dinner.",
   dict(text='$34,247/HR', color=BL, label='$300M ÷ 8,760 hrs')),
  ('One Christmas Day = <b>9 years</b> of a typical worker\'s pay.',
   "One Christmas Day for him | is nine years of pay for a typical worker.",
   dict(text='9 YEARS', color=R, label='$821,918 ÷ $89,744')),
  end('What did you get for Christmas?', 'more athlete paychecks')],
  "Forbes World's Highest-Paid Athletes 2026: Ronaldo $300M (May 2025-May 2026, pre-tax, pre-fees). $300M / 365 = $821,918/day; / 8,760 = $34,247/h. Median worker $89,744 (AP/Equilar). " + NA),
]
if __name__ == '__main__':
    for i, (n, items, foot) in enumerate(S):
        hook = items[0][0]
        for t in ('<b>', '</b>', '<i>', '</i>'): hook = hook.replace(t, '')
        mk(n, 34 + i, 'black-gold', hook, items, foot, i + 5)
        v = json.load(open(f'voice/{n}.json'))
        v.update(voice='am_adam', speed=1.08, gap=.5, pause=.62, stop=.45)
        json.dump(v, open(f'voice/{n}.json', 'w'), indent=1)
