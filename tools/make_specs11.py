"""Batch 11 (Dec 11): PAYCHECK DECODED champion format, S and A tier only.
Famous-paycheck Shorts open with recognisable names, then the maths. Each palette is tagged so palette vs
stayed-% can be compared later. Same 5-line framework as batch 10 (CTA = line 3)."""
import json
TONES = [['energetic', 'punchy'], ['clear', 'explainer'], ['deep', 'dramatic'], ['casual', 'relatable'], ['warm', 'story']]
T = [0, 3.2, 6.4, 9.4, 12.6, 15.8]
CTA = ('Quick: <b>like and subscribe</b>. The answer is next.', 'Quick, like and subscribe. The answer is next.')

PAL = {  # palette tag -> (theme, loop)
 'navy-yellow': (dict(acc='#ffd60a', bg1='#0b1f3a', bg2='#12305a', grid='#1c3d6e'), dict(kind='coins', bg='#0b1f3a')),
 'black-gold': (dict(acc='#f5c542', bg1='#0d0d0d', bg2='#1c1a14', grid='#2b2719'), dict(kind='stack', bg='#111008', bg2='#1c1a14', hue=45)),
 'blue-orange': (dict(acc='#ff8c1a', bg1='#0a1840', bg2='#10245e', grid='#1a3278'), dict(kind='wavebars', bg='#0a1840', hue=25, cycles=5)),
 'red-green': (dict(acc='#3ddc97', bg1='#1c0d10', bg2='#2a1418', grid='#3a1d22'), dict(kind='stack', bg='#1c0d10', bg2='#2a1418', hue=145)),
 'black-green': (dict(acc='#2ecc71', bg1='#0b0f0c', bg2='#132018', grid='#1c2e22'), dict(kind='coins', bg='#0b0f0c'))}
G, R, Y, BL, GOLD, OR = '#3ddc97', '#ff6b6b', '#ffd60a', '#5aa9ff', '#f5c542', '#ff8c1a'
END = "Comment your wage and I'll do yours."


def mk(name, n, pal, hook, items, foot, i):
    seq = items[:2] + [(CTA[0], CTA[1], dict(text='SUBSCRIBE', color=Y, label='answer next'))] + items[2:]
    beats = [dict(a=T[k], b=T[k + 1] - .2, html=h, size=54, hit=k in (0, 3)) for k, (h, _, _) in enumerate(seq)]
    states = [dict(st, at=T[k]) for k, (_, _, st) in enumerate(seq)]
    theme, loop = PAL[pal]
    sp = dict(name=name, theme=theme, tag=f'PAYCHECK DECODED #{n}', bpm=96 + (i % 3) * 4,
              chords=[[57, 60, 64], [55, 59, 62]], loop=dict(loop, seed=i + 5), states=states, beats=beats,
              foot=foot, scene='splitnum', layout='split', seamless=True, duration=16, hook=hook, palette=pal)
    json.dump(sp, open(f'specs/{name}.json', 'w'), indent=1)
    json.dump(dict(name=name, voice='auto', tone=TONES[i % 5], speed=1.1, gap=.35, lines=[s for _, s, _ in seq]),
              open(f'voice/{name}.json', 'w'), indent=1)
    print(name, pal, hook)


AVG = 'Contract average per year ÷ regular-season games, before tax & fees. Not affiliated with any player or league. Not financial advice.'
S = [
 ('bsm55_pd_20_an_hour', 'navy-yellow', 'instant_trick', [
   ('<b>$20 an hour</b>. How much is that a year?', 'Twenty dollars an hour. How much is that a year?', dict(text='$20/HR', color=Y, label='full time')),
   ('Double it, then add <i>three zeros</i>.', 'Double it, then add three zeros.', dict(text='×2 +000', color=BL, label='the shortcut')),
   ('$20 → 40 → <b>$40,000</b> a year.', 'Twenty, forty, forty thousand a year.', dict(text='$40,000', color=Y, label='exact: $41,600 at 2,080 hrs')),
   (f'Works for any wage. {END}', f'Works for any wage. {END} So,', dict(text='YOUR WAGE?', color=G, label='before tax'))],
  '40 h × 52 wk = 2,080 h; the ×2,000 shortcut is a quick estimate. Before tax. Not financial advice.'),
 ('bsm56_pd_mahomes_per_game', 'black-gold', 'famous', [
   ('<b>Patrick Mahomes</b> earns how much <i>per game</i>?', 'Patrick Mahomes earns how much per game?', dict(text='MAHOMES', color=GOLD, label='$450M over 10 years')),
   ('That\'s <i>$45 million</i> a year, on average. Divide by 17 games.', 'That is forty-five million a year, on average. Divide by seventeen games.', dict(text='$45M ÷ 17', color=BL, label='contract average per year')),
   ('About <b>$2.65 million</b> every game.', 'About two point six five million dollars, every game.', dict(text='$2.65M', color=GOLD, label='per regular-season game')),
   (f'At $20 an hour, one game = <u>64 years</u> of work. {END}', f'At twenty an hour, one of his games is sixty-four years of work. {END} So,', dict(text='64 YEARS', color=R, label='at $20/hr full time'))],
  'Mahomes 10 yr / $450M extension, $45M average (ESPN, Spotrac). ' + AVG),
 ('bsm57_pd_60k_to_hourly', 'blue-orange', 'instant_trick', [
   ('<b>$60K a year</b> sounds big. What is it an hour?', 'Sixty thousand a year sounds big. What is it an hour?', dict(text='$60K/YR', color=OR, label='full-time salary')),
   ('Divide by <i>2,080</i> work hours.', 'Divide by two thousand eighty work hours.', dict(text='÷ 2,080', color=BL, label='40 h × 52 weeks')),
   ('$60,000 ÷ 2,080 = <b>$28.85</b> an hour.', 'Sixty thousand divided by two thousand eighty is twenty-eight eighty-five an hour.', dict(text='$28.85/HR', color=OR, label='before tax')),
   (f'Quick version: halve it, drop three zeros. {END}', f'Quick version: halve it, and drop three zeros. {END} So,', dict(text='÷2 −000', color=G, label='≈ $30/hr'))],
  '40 h × 52 wk = 2,080 h. Before tax. Not financial advice.'),
 ('bsm58_pd_phone_work_hours', 'red-green', 'you_number', [
   ('A <b>$1,000 phone</b> costs how many hours of work?', 'A thousand dollar phone costs how many hours of work?', dict(text='$1,000', color=R, label='new phone')),
   ('At $15 an hour: divide the price by your wage.', 'At fifteen an hour, divide the price by your wage.', dict(text='÷ $15', color=BL, label='price ÷ hourly pay')),
   ('<b>67 hours</b>. That\'s 1.7 work weeks.', 'Sixty-seven hours. That is one point seven work weeks.', dict(text='67 HRS', color=G, label='before tax, longer after')),
   (f'Still worth it? {END}', f'Still worth it? {END} So,', dict(text='WORTH IT?', color=Y, label='your call'))],
  'Example price; $1,000 ÷ $15 = 66.7 h, before tax. Not financial advice.'),
 ('bsm59_pd_judge_vs_minimum', 'black-gold', 'famous', [
   ('<b>Aaron Judge</b> vs a rookie on the minimum: <i>per game</i>.', 'Aaron Judge, versus a rookie on the minimum. Per game.', dict(text='JUDGE', color=GOLD, label='$360M over 9 years')),
   ('Judge averages <i>$40 million</i> a year. The minimum is $780,000.', 'Judge averages forty million a year. The minimum is seven hundred eighty thousand.', dict(text='$40M vs $780K', color=BL, label='÷ 162 games each')),
   ('Judge: <b>$246,900</b> a game. Minimum: <b>$4,815</b>.', 'Judge makes two forty-six nine a game. The minimum is forty-eight fifteen.', dict(text='$246,900', color=GOLD, label='vs $4,815 per game')),
   (f'Same field, 51 times the pay. {END}', f'Same field, fifty-one times the pay. {END} So,', dict(text='51×', color=R, label='per game'))],
  'Judge 9 yr / $360M, $40M average (ESPN/AP); 2026 MLB minimum $780,000 (CBA). ' + AVG),
 ('bsm60_pd_two_dollar_raise', 'navy-yellow', 'before_after', [
   ('A <b>$2 raise</b> sounds tiny. It\'s worth <b>$4,160</b> a year.', 'A two dollar raise sounds tiny. It is worth four thousand one hundred sixty dollars a year.', dict(text='$2 → $4,160', color=Y, label='full time, per year')),
   ('$2 times <i>2,080</i> work hours.', 'Two dollars, times two thousand eighty work hours.', dict(text='× 2,080', color=BL, label='40 h × 52 weeks')),
   ('That\'s <b>$4,160</b>. Over 5 years: <u>$20,800</u>.', 'That is forty-one sixty. Over five years, twenty thousand eight hundred.', dict(text='$20,800', color=Y, label='5 years, before tax')),
   (f'Still too small to ask for? {END}', f'Still too small to ask for? {END} So,', dict(text='ASK', color=G, label='your call'))],
  '40 h × 52 wk = 2,080 h. Before tax, no compounding. Not financial advice.'),
 ('bsm61_pd_semester_job', 'black-green', 'you_number', [
   ('<b>$20 an hour</b>, 20 hours a week, one semester.', 'Twenty dollars an hour, twenty hours a week, for one semester.', dict(text='$20 × 20', color=G, label='part-time student job')),
   ('That\'s <i>$400</i> a week, for 15 weeks.', 'That is four hundred a week, for fifteen weeks.', dict(text='$400/WK', color=BL, label='15-week semester')),
   ('<b>$6,000</b> a semester, before tax.', 'Six thousand dollars a semester, before tax.', dict(text='$6,000', color=G, label='per semester')),
   (f'Rent, books or savings? {END}', f'Rent, books, or savings? {END} So,', dict(text='YOUR PLAN?', color=Y, label='before tax'))],
  'Example: 20 h × $20 × 15 weeks. Before tax. Not financial advice.'),
 ('bsm62_pd_messi_per_game', 'black-gold', 'famous', [
   ('<b>Lionel Messi</b> earns how much <i>per MLS game</i>?', 'Lionel Messi earns how much per MLS game?', dict(text='MESSI', color=GOLD, label='2026 guaranteed pay')),
   ('His 2026 MLS pay: <i>$28.3 million</i>. Divide by 34 games.', 'His twenty twenty-six MLS pay is twenty-eight point three million. Divide by thirty-four games.', dict(text='$28.3M ÷ 34', color=BL, label='MLSPA, playing pay only')),
   ('About <b>$833,000</b> a game. That\'s <b>$9,260</b> a minute.', 'About eight hundred thirty-three thousand a game. That is nine thousand two sixty a minute.', dict(text='$9,260/MIN', color=GOLD, label='per 90-minute game')),
   (f'Still 3× less than Mahomes per game. {END}', f'Still three times less than Mahomes, per game. {END} So,', dict(text='3× LESS', color=R, label='vs $2.65M a game'))],
  'Messi 2026 guaranteed comp $28,333,333 (MLSPA via ESPN/FOX); excludes endorsements. 34 regular-season games. Not affiliated with any player or league. Not financial advice.'),
 ('bsm63_pd_gift_budget_hours', 'red-green', 'you_number', [
   ('Your <b>$500</b> holiday gift budget = how many shifts?', 'Your five hundred dollar holiday gift budget equals how many shifts?', dict(text='$500', color=R, label='holiday gifts')),
   ('At $15 an hour, divide by your wage.', 'At fifteen an hour, divide by your wage.', dict(text='÷ $15', color=BL, label='price ÷ hourly pay')),
   ('<b>33 hours</b>. That\'s 4 full shifts.', 'Thirty-three hours. That is four full shifts.', dict(text='4 SHIFTS', color=G, label='8-hour shifts, before tax')),
   (f'Worth every one? {END}', f'Worth every one? {END} So,', dict(text='WORTH IT?', color=Y, label='your call'))],
  'Example budget; $500 ÷ $15 = 33.3 h, before tax. Not financial advice.'),
 ('bsm64_pd_min_wage_year', 'blue-orange', 'before_after', [
   ('<b>$7.25 an hour</b>, full time. How much a year?', 'Seven twenty-five an hour, full time. How much a year?', dict(text='$7.25/HR', color=OR, label='federal minimum wage')),
   ('Times <i>2,080</i> work hours.', 'Times two thousand eighty work hours.', dict(text='× 2,080', color=BL, label='40 h × 52 weeks')),
   ('<b>$15,080</b> a year. About <u>$1,257</u> a month.', 'Fifteen thousand and eighty a year. About twelve fifty-seven a month.', dict(text='$15,080', color=OR, label='before tax')),
   (f'Many states pay more. {END}', f'Many states pay more. {END} So,', dict(text='YOUR STATE?', color=G, label='check your state minimum'))],
  'Federal minimum wage $7.25 (US DOL); many states set higher minimums. Before tax. Not financial advice.'),
]
if __name__ == '__main__':
    for i, (n, pal, hook, items, foot) in enumerate(S):
        mk(n, i + 1, pal, hook, items, foot, i)
