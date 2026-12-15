"""Batch 12 (Dec 15): hero format "Paycheck X-ray".
Data (Windsor, Dec 7-12): the most-viewed Shorts were take-home breakdowns (Curry 150 views, $20/hr paycheck
126 views at 102% viewed, hourly-to-salary 150). Shorts with the mid-video "like and subscribe" line averaged
~38% viewed vs ~60%+ before, so the promo moves to the last line (follow + comment), and the loop stays."""
import json
from make_specs11 import PAL, TONES, G, R, Y, BL, GOLD, OR

T = [0, 3.6, 7.2, 10.8, 14.4, 18.0]
END = 'Follow for the next paycheck. Comment yours.'


def mk(name, n, pal, hook, items, foot, i):
    beats = [dict(a=T[k], b=T[k + 1] - .2, html=h, size=54, hit=k in (0, 3)) for k, (h, _, _) in enumerate(items)]
    states = [dict(st, at=T[k]) for k, (_, _, st) in enumerate(items)]
    theme, loop = PAL[pal]
    sp = dict(name=name, theme=theme, tag=f'PAYCHECK DECODED #{n}', bpm=96 + (i % 3) * 4,
              chords=[[57, 60, 64], [55, 59, 62]], loop=dict(loop, seed=i + 21), states=states, beats=beats,
              foot=foot, scene='splitnum', layout='split', seamless=True, duration=18, hook=hook, palette=pal)
    json.dump(sp, open(f'specs/{name}.json', 'w'), indent=1)
    json.dump(dict(name=name, voice='auto', tone=TONES[(i + 2) % 5], speed=1.1, gap=.3, lines=[s for _, s, _ in items]),
              open(f'voice/{name}.json', 'w'), indent=1)
    print(name)


NA = 'Not affiliated with any player, team or league. Not financial advice.'
TAX = '2026 single filer, $16,100 standard deduction, federal tax + FICA (IRS, SSA). State tax not included. Not tax advice.'
S = [
 ('bsm65_px_lebron_vs_bronny', 'black-gold', 'famous', [
   ('<b>LeBron</b> and <b>Bronny James</b>. Same team. Guess the pay gap.', 'LeBron and Bronny James. Same team. Guess the pay gap.', dict(text='LEBRON vs BRONNY', color=GOLD, label='Lakers, 2025-26')),
   ('LeBron: <i>$52.6 million</i> this season.', 'LeBron makes fifty-two point six million this season.', dict(text='$52.6M', color=GOLD, label='2025-26 salary')),
   ('Bronny: about <i>$1.96 million</i>.', 'Bronny makes about one point nine six million.', dict(text='$1.96M', color=BL, label='2025-26 salary')),
   ('Dad earns <b>27×</b> more. Per game: $641,800 vs $23,800.', 'Dad earns twenty-seven times more. Per game, six forty-one thousand versus twenty-three thousand.', dict(text='27×', color=R, label='per game, 82 games')),
   (f'Bronny still makes 47× a $20-an-hour job. {END}', f'Bronny still makes forty-seven times a twenty-dollar-an-hour job. {END} So,', dict(text='YOUR PAY?', color=G, label='vs $41,600 at $20/hr'))],
  'Salaries: LeBron $52,627,153, Bronny $1,955,377 (Spotrac, AP). Before tax. ' + NA),
 ('bsm66_px_ohtani_deferral', 'blue-orange', 'famous', [
   ('<b>Shohei Ohtani</b> signed for <i>$700 million</i>. He gets paid $2 million a year.', 'Shohei Ohtani signed for seven hundred million. He gets paid two million a year.', dict(text='$700M → $2M', color=OR, label='10-year Dodgers deal')),
   ('He deferred <i>$68 million</i> of every $70 million.', 'He deferred sixty-eight million of every seventy million.', dict(text='97% LATER', color=BL, label='his own idea, per reports')),
   ('The $680 million comes from 2034 to 2043.', 'The six hundred eighty million gets paid from 2034 to 2043.', dict(text='2034-2043', color=OR, label='no interest on deferrals')),
   ('That\'s <b>$68 million a year</b> after the contract ends.', 'That is sixty-eight million a year after the contract ends.', dict(text='$68M/YR', color=Y, label='for 10 years')),
   (f'Paid the most after he stops playing for them. {END}', f'Paid the most after he stops playing for them. {END} So,', dict(text='DEFERRED', color=G, label='would you wait?'))],
  'Deal reported by MLB.com, CBS Sports, NBC Sports: $2M a year 2024-2033, $68M a year 2034-2043. ' + NA),
 ('bsm67_px_15_an_hour', 'red-green', 'you_number', [
   ('<b>$15 an hour</b>, full time. What do you actually keep?', 'Fifteen dollars an hour, full time. What do you actually keep?', dict(text='$15/HR', color=R, label='$31,200 a year')),
   ('Federal income tax: about <i>$1,564</i>.', 'Federal income tax takes about fifteen sixty-four.', dict(text='−$1,564', color=R, label='after standard deduction')),
   ('Social Security and Medicare: <i>$2,387</i>.', 'Social Security and Medicare take twenty-three eighty-seven.', dict(text='−$2,387', color=R, label='7.65% FICA')),
   ('You keep <b>$27,249</b>. That\'s <b>$13.10</b> an hour.', 'You keep twenty-seven thousand two forty-nine. That is thirteen ten an hour.', dict(text='$13.10/HR', color=G, label='$2,271 a month')),
   (f'Before state tax. {END}', f'Before state tax. {END} So,', dict(text='YOUR WAGE?', color=Y, label='comment it'))],
  'Example: $15 × 2,080 h. ' + TAX),
 ('bsm68_px_double_salary', 'navy-yellow', 'wrong_answer', [
   ('Double your salary, double your paycheck? <b>Not quite.</b>', 'Double your salary, double your paycheck? Not quite.', dict(text='$50K → $100K', color=Y, label='full-time salary')),
   ('<i>$50,000</i> a year: you keep about <b>$42,355</b>.', 'Fifty thousand a year, you keep about forty-two three fifty-five.', dict(text='$42,355', color=G, label='$3,530 a month')),
   ('<i>$100,000</i> a year: you keep about <b>$79,180</b>.', 'A hundred thousand a year, you keep about seventy-nine one eighty.', dict(text='$79,180', color=G, label='$6,598 a month')),
   ('Double the salary = <b>1.87×</b> the take-home.', 'Double the salary is one point eight seven times the take-home.', dict(text='1.87×', color=R, label='higher bracket on the extra')),
   (f'Still worth it. Just not 2×. {END}', f'Still worth it. Just not two times. {END} So,', dict(text='NOT 2×', color=Y, label='federal + FICA'))],
  TAX),
 ('bsm69_px_overtime', 'black-green', 'before_after', [
   ('<b>$20 an hour</b>. You work 50 hours instead of 40.', 'Twenty dollars an hour. You work fifty hours instead of forty.', dict(text='40 → 50 HRS', color=G, label='one week')),
   ('First 40 hours: <i>$800</i>.', 'The first forty hours pay eight hundred.', dict(text='$800', color=BL, label='40 × $20')),
   ('Overtime is time and a half: 10 × $30 = <i>$300</i>.', 'Overtime is time and a half. Ten times thirty is three hundred.', dict(text='+$300', color=G, label='10 hrs × $30')),
   ('<b>$1,100</b>. 25% more hours, <b>37.5%</b> more pay.', 'Eleven hundred. Twenty-five percent more hours, thirty-seven and a half percent more pay.', dict(text='+37.5%', color=Y, label='before tax')),
   (f'If your job qualifies. {END}', f'If your job qualifies. {END} So,', dict(text='OT?', color=G, label='non-exempt hourly jobs'))],
  'FLSA: covered non-exempt employees get 1.5× pay over 40 hours a week (US DOL). Some states add daily overtime. Before tax. Not financial advice.'),
]
if __name__ == '__main__':
    for i, (n, pal, hook, items, foot) in enumerate(S):
        mk(n, 11 + i, pal, hook, items, foot, i)
