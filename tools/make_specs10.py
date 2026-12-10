"""Batch 10 (new framework, Dec 10): 5 lines, ~15-22 s, payoff number in line 1, like/subscribe line right
before the answer, rotating bottom visuals (coins / stack / wavebars) and voice tones. Each Short records which
hook type it tests, so results can be compared after 2 days."""
import json
STYLE = {  # topic-matched bottom halves, rotated so no two neighbours look the same
 'coins': lambda s: dict(kind='coins', seed=s, bg='#0f1b2e'),
 'stack': lambda s: dict(kind='stack', seed=s, bg='#1a1222', bg2='#211629', hue=330),
 'wave': lambda s: dict(kind='wavebars', bg='#130f24', hue=250, cycles=5)}
THEME = {'coins': dict(acc='#3ddc97', bg1='#0e1424', bg2='#14233f', grid='#1f2e50'),
         'stack': dict(acc='#ff6b6b', bg1='#160f1c', bg2='#2a1426', grid='#3a1f33'),
         'wave': dict(acc='#b48cff', bg1='#130f24', bg2='#211741', grid='#2e2357')}
TONES = [['energetic', 'punchy'], ['clear', 'explainer'], ['deep', 'dramatic'], ['casual', 'relatable'], ['warm', 'story']]
G, R, Y, BL = '#3ddc97', '#ff6b6b', '#ffcf4a', '#5aa9ff'
T = [0, 3.2, 6.4, 9.4, 12.6, 15.8]
CTA = ('Quick: <b>like and subscribe</b>. The answer is next.', 'Quick, like and subscribe. The answer is next.')

def mk(name, tag, style, hook, items, foot, i):
    """items: 4 tuples (html, spoken, state) for lines 1,2,4,5; the CTA is inserted as line 3."""
    seq = items[:2] + [(CTA[0], CTA[1], dict(text='SUBSCRIBE', color=Y, label='answer next'))] + items[2:]
    beats = [dict(a=T[k], b=T[k + 1] - .2, html=h, size=54, hit=k in (0, 3)) for k, (h, _, _) in enumerate(seq)]
    states = [dict(st, at=T[k]) for k, (_, _, st) in enumerate(seq)]
    sp = dict(name=name, theme=THEME[style], tag=tag, bpm=96 + (i % 3) * 4, chords=[[57, 60, 64], [55, 59, 62]],
              loop=STYLE[style](i + 3), states=states, beats=beats, foot=foot, scene='splitnum', layout='split',
              seamless=True, duration=16, hook=hook)
    json.dump(sp, open(f'specs/{name}.json', 'w'), indent=1)
    json.dump(dict(name=name, voice='auto', tone=TONES[i % 5], speed=1.1, gap=.35, lines=[s for _, s, _ in seq]),
              open(f'voice/{name}.json', 'w'), indent=1)
    print(name, hook)

S = [
 ('bsm39_tip_trick', 'QUICK TRICK #1', 'coins', 'instant_trick', [
   ('A 15% tip in <b>2 seconds</b>. Watch.', 'Here is a fifteen percent tip in two seconds. Watch.', dict(text='15% TIP', color=G, label='in 2 seconds')),
   ('$48 bill. Move the decimal: <i>$4.80</i>.', 'Forty-eight dollar bill. Move the decimal: four eighty.', dict(text='$4.80', color=Y, label='10% = move the decimal')),
   ('Add half of it: $2.40. Tip = <b>$7.20</b>.', 'Add half of that, two forty. Your tip is seven twenty.', dict(text='$7.20', color=G, label='10% + half of 10% = 15%')),
   ('10% plus half of 10% is 15%. Every time. So...', 'Ten percent, plus half of ten percent, is fifteen. Every time. So,', dict(text='10% + 5%', color=BL, label='works on any bill'))],
  'Example bill. 15% = 10% + 5%. Not financial advice.'),
 ('bsm40_work_minutes_trick', 'QUICK TRICK #2', 'stack', 'instant_trick', [
   ('How many <b>minutes of work</b> is that $25 thing?', 'How many minutes of your life is that twenty-five dollar thing?', dict(text='$25', color=Y, label='= how much of your time?')),
   ('Divide the price by your hourly pay, times 60.', 'Divide the price by your hourly pay, then times sixty.', dict(text='÷ PAY × 60', color=BL, label='the formula')),
   ('At $15 an hour: <u>100 minutes</u> of work.', 'At fifteen dollars an hour, that is one hundred minutes of work.', dict(text='100 MIN', color=R, label='$25 ÷ $15 × 60, before tax')),
   ('Still worth it? Now you know. Next time you see a price...', 'Still worth it? Now you know. Next time you see a price,', dict(text='WORTH IT?', color=G, label='your call'))],
  'Before tax; after tax it takes longer. Not financial advice.'),
 ('bsm41_sales_tax_trick', 'QUICK TRICK #3', 'wave', 'wrong_answer', [
   ('Most people can\'t do <b>8% sales tax</b> in their head.', 'Most people can not do eight percent sales tax in their head.', dict(text='8% TAX', color=Y, label='on a $35 item')),
   ('Take 10%: $35 becomes <i>$3.50</i>.', 'Take ten percent. Thirty-five becomes three fifty.', dict(text='$3.50', color=BL, label='10% of $35')),
   ('Subtract a fifth of that, 70¢. Tax = <b>$2.80</b>.', 'Subtract a fifth of that, seventy cents. The tax is two eighty.', dict(text='$2.80', color=G, label='8% = 10% minus a fifth')),
   ('Total: <b>$37.80</b>. Works for any price, so...', 'Total, thirty-seven eighty. It works for any price, so', dict(text='$37.80', color=G, label='price + tax'))],
  'Example 8% rate; your local rate may differ. Not tax advice.'),
 ('bsm42_monthly_to_hourly', 'QUICK TRICK #4', 'coins', 'instant_trick', [
   ('Job offer says <b>$3,000 a month</b>. What\'s that an hour?', 'A job offer says three thousand dollars a month. What is that an hour?', dict(text='$3,000/MO', color=Y, label='monthly pay')),
   ('Divide by <i>173</i>. That\'s it.', 'Divide by one seventy-three. That is it.', dict(text='÷ 173', color=BL, label='2,080 work hours ÷ 12 months')),
   ('$3,000 ÷ 173 = about <b>$17.34</b> an hour.', 'Three thousand divided by one seventy-three is about seventeen thirty-four an hour.', dict(text='$17.34/HR', color=G, label='before tax, full time')),
   ('Now you can compare any two offers. Next time...', 'Now you can compare any two offers. Next time', dict(text='COMPARE', color=G, label='monthly vs hourly'))],
  '40 h × 52 wk = 2,080 h a year ÷ 12 ≈ 173 h a month. Before tax. Not financial advice.'),
 ('bsm43_unit_price_trick', 'QUICK TRICK #5', 'stack', 'wrong_answer', [
   ('12 oz for $3.49 or 20 oz for $5.29? <b>Most people guess wrong.</b>', 'Twelve ounces for three forty-nine, or twenty for five twenty-nine? Most people guess wrong.', dict(text='12 vs 20 OZ', color=Y, label='which is cheaper?')),
   ('Divide price by size. Small: <i>29.1¢</i> an ounce.', 'Divide price by size. The small one is twenty-nine cents an ounce.', dict(text='29.1¢/OZ', color=R, label='$3.49 ÷ 12')),
   ('Big: <b>26.5¢</b> an ounce. Big wins, by 9%.', 'The big one is twenty-six and a half cents an ounce. Big wins, by nine percent.', dict(text='26.5¢/OZ', color=G, label='$5.29 ÷ 20')),
   ('But only if you use it all. So next time...', 'But only if you actually use it all. So next time', dict(text='USE IT ALL', color=BL, label='or it\'s not cheaper'))],
  'Example prices. Check the unit price label on the shelf. Not financial advice.'),
 ('bsm44_side_hustle_tax', 'REAL MONEY #3', 'wave', 'comment_starter', [
   ('Got a side hustle? <b>$1,000</b> of costs can save you about <b>$261</b>.', 'Got a side hustle? A thousand dollars of business costs can save you about two sixty-one in tax.', dict(text='$261', color=G, label='saved per $1,000 of costs')),
   ('Business costs come off your profit before tax.', 'Business costs come off your profit, before tax.', dict(text='PROFIT − COSTS', color=BL, label='what gets taxed')),
   ('In the 12% bracket: 12% income tax plus about <u>14.1%</u> self-employment tax.', 'In the twelve percent bracket, that is twelve percent income tax, plus about fourteen percent self-employment tax.', dict(text='26.1%', color=Y, label='12% + 15.3% × 92.35%')),
   ('Only real business costs, keep receipts. Comment your hustle and...', 'Only real business costs count, so keep receipts. Comment your side hustle, and', dict(text='RECEIPTS', color=G, label='ordinary & necessary costs only'))],
  'Federal only; 12% bracket; SE tax 15.3% on 92.35% of profit (IRS). Simplified. Not tax advice.'),
 ('bsm45_billion_min_wage', 'REAL MONEY #4', 'coins', 'before_after', [
   ('$1 billion = <u>66,313 years</u> of minimum wage work.', 'One billion dollars equals sixty-six thousand years of minimum wage work.', dict(text='66,313 YRS', color=R, label='full time at $7.25')),
   ('At $7.25 an hour that\'s <i>138 million</i> hours.', 'At seven twenty-five an hour, that is a hundred thirty-eight million hours.', dict(text='138M HRS', color=Y, label='$1B ÷ $7.25')),
   ('Full time is 2,080 hours a year. So: <b>66,313 years</b>.', 'Full time is two thousand eighty hours a year. So, sixty-six thousand, three hundred years.', dict(text='66,313', color=R, label='years, no days off for holidays counted')),
   ('Start before the pyramids, you\'d still be working. That\'s how big...', 'Start before the pyramids were built, and you would still be working. That is how big', dict(text='STILL WORKING', color=BL, label='since ~64,000 BC'))],
  'Federal minimum wage $7.25 (DOL). Before tax, no raises. Not financial advice.'),
 ('bsm46_nfl_rookie_take_home', 'REAL MONEY #5', 'stack', 'famous', [
   ('An NFL rookie minimum is <i>$885,000</i>. What actually hits his bank?', 'An NFL rookie on the minimum makes eight hundred eighty-five thousand. What actually hits his bank?', dict(text='$885K', color=Y, label='2026 rookie minimum salary')),
   ('Federal tax takes about <u>$277,000</u>.', 'Federal income tax takes about two hundred seventy-seven thousand.', dict(text='−$277K', color=R, label='2026 brackets, single')),
   ('Plus FICA ~$30K and a 3% agent fee ~$27K. He keeps about <b>$551K</b>.', 'Plus about thirty thousand in payroll tax, and a three percent agent fee. He keeps about five fifty-one.', dict(text='$551K', color=G, label='in a no-income-tax state')),
   ('That\'s about $30,600 per game check, if he stays on the team. Because...', 'That is about thirty thousand six hundred per game check, if he stays on the roster. Because', dict(text='$30.6K/CHECK', color=BL, label='paid over 18 weekly checks'))],
  '2026 rookie min $885,000 (CBA). Estimate: IRS 2026 brackets, FICA (SSA), 3% agent cap; ignores state & jock tax. Not tax advice.'),
 ('bsm47_first_paycheck_smaller', 'REAL MONEY #6', 'wave', 'you_number', [
   ('Your first paycheck will be about <u>$230 smaller</u> than you think.', 'Your first paycheck will be about two hundred thirty dollars smaller than you think.', dict(text='−$230', color=R, label='per 2-week check')),
   ('$20 an hour, 80 hours: <i>$1,600</i>, right?', 'Twenty an hour, eighty hours. Sixteen hundred, right?', dict(text='$1,600', color=Y, label='gross pay, 2 weeks')),
   ('After federal tax and FICA: about <b>$1,369</b>.', 'After federal tax and payroll tax, about thirteen sixty-nine.', dict(text='$1,369', color=G, label='before state tax & benefits')),
   ('Plan your rent on the small number, not the big one. Because...', 'Plan your rent on the small number, not the big one. Because', dict(text='PLAN ON NET', color=BL, label='take-home pay'))],
  '2026 single filer, standard deduction, federal + FICA (IRS, SSA), annual ÷ 26. Excludes state tax. Not tax advice.'),
 ('bsm48_401k_match', 'REAL MONEY #7', 'coins', 'you_number', [
   ('You might be skipping <b>$1,248</b> a year of free money.', 'You might be skipping twelve hundred forty-eight dollars a year of free money.', dict(text='$1,248/YR', color=G, label='employer 401(k) match')),
   ('Common match: 50% of what you put in, up to 6% of pay.', 'A common match is fifty percent of what you put in, up to six percent of your pay.', dict(text='50% UP TO 6%', color=BL, label='example plan')),
   ('$41,600 pay, you put in $2,496, they add <b>$1,248</b>. Instant 50%.', 'On forty-one six, you put in twenty-four ninety-six, and they add twelve forty-eight. An instant fifty percent.', dict(text='+50%', color=G, label='before any investment growth')),
   ('Hypothetically, at 7% for 40 years that match alone grows to about <u>$249K</u>. So...', 'Hypothetically, at seven percent for forty years, the match alone grows to about two forty-nine thousand. So', dict(text='~$249K', color=Y, label='hypothetical, not a prediction'))],
  'Example plan; check yours. Matches can vest. Returns hypothetical and can be negative. Not financial advice.'),
 ('bsm49_unclaimed_money', 'RARE MONEY #1', 'stack', 'insider', [
   ('States are holding about <b>$70 billion</b> that belongs to people.', 'States are holding about seventy billion dollars that belongs to regular people.', dict(text='$70B', color=G, label='unclaimed property, per NAUPA')),
   ('About <i>1 in 7</i> Americans has some.', 'About one in seven Americans has some.', dict(text='1 IN 7', color=Y, label='old paychecks, deposits, refunds')),
   ('Average claim: about <b>$2,080</b>. Free to search at unclaimed.org.', 'The average claim is about two thousand eighty dollars, and it is free to search at unclaimed dot org.', dict(text='$2,080', color=G, label='average claim, NAUPA')),
   ('Never pay a site to find it. Search your name, your parents\', and...', 'Never pay a site to find it. Search your name, your parents names, and', dict(text='FREE', color=BL, label='official state search is free'))],
  'NAUPA estimates via CNBC/NBC. Search via unclaimed.org or missingmoney.com. Not financial advice.'),
 ('bsm50_scholarship_tax', 'RARE MONEY #2', 'wave', 'insider', [
   ('Your scholarship can be <u>taxable</u>. Most students don\'t know.', 'Your scholarship can be taxable. Most students do not know this.', dict(text='TAXABLE?', color=R, label='scholarship money')),
   ('Tuition and books: tax-free. Housing and food: <i>taxable income</i>.', 'Tuition and books are tax-free. Money for housing and food counts as taxable income.', dict(text='ROOM & BOARD', color=Y, label='IRS Pub 970')),
   ('$15K job + $10K housing scholarship: about <b>$890</b> more federal tax.', 'Fifteen thousand from a job, plus a ten thousand housing scholarship, is about eight ninety more federal tax.', dict(text='+$890', color=R, label='2026, single, not a dependent')),
   ('Check your 1098-T before you file. Because...', 'Check your ten ninety-eight T before you file. Because', dict(text='1098-T', color=BL, label='your school sends it'))],
  'IRS Pub 970: qualified scholarships cover tuition, fees, books, supplies only. Example, 2026 brackets. Not tax advice.'),
 ('bsm51_coinstar_fee', 'RARE MONEY #3', 'coins', 'insider', [
   ('That coin machine keeps about <u>$12</u> of every $100.', 'That coin machine keeps about twelve dollars of every hundred.', dict(text='−$12', color=R, label='per $100 of coins, cash option')),
   ('Coinstar\'s cash fee is around <i>12%</i>, depending on location.', 'The Coinstar cash fee is around twelve percent, depending on location.', dict(text='~12%', color=Y, label='plus a transaction fee at some kiosks')),
   ('Pick the eGift card option and the fee is usually <b>$0</b>.', 'Pick the eGift card option, and the fee is usually zero.', dict(text='$0', color=G, label='or roll coins, deposit at your bank')),
   ('Same coins, $12 more. Before you dump that jar...', 'Same coins, twelve dollars more. Before you dump that jar,', dict(text='+$12', color=G, label='kept'))],
  'Fees vary by kiosk (about 11.9-12.9% reported in 2026); check the screen before you confirm. Not financial advice.'),
 ('bsm52_twelve_days_cost', 'MONEY ADVENT #1', 'stack', 'before_after', [
   ('<i>12 Days of Christmas</i> gifts now cost <b>$52,983</b>.', 'The twelve days of Christmas gifts now cost fifty-two thousand nine hundred eighty-three dollars.', dict(text='$52,983', color=G, label="PNC Christmas Price Index 2026")),
   ('That\'s up <u>2.7%</u> from last year. The drummers got a raise.', 'That is up two point seven percent from last year. The drummers got a raise.', dict(text='+2.7%', color=R, label='12 drummers: +8.4%')),
   ('Count every repeat in the song: <b>$223,603</b>.', 'Count every repeat in the song, and it is two hundred twenty-three thousand, six hundred.', dict(text='$223,603', color=Y, label='all 364 gifts')),
   ('At $15 an hour that\'s 3,532 hours for one set. So true love...', 'At fifteen an hour, that is thirty-five hundred hours for one set. So true love', dict(text='3,532 HRS', color=BL, label='before tax'))],
  'PNC Christmas Price Index 2026. Hours before tax. Just for fun, not financial advice.'),
 ('bsm53_gift_card_deal_math', 'MONEY ADVENT #2', 'coins', 'wrong_answer', [
   ('"Spend $100, get a $20 gift card" is <u>not</u> 20% off.', 'Spend a hundred, get a twenty dollar gift card. That is not twenty percent off.', dict(text='NOT 20%', color=R, label='the holiday deal')),
   ('You paid $100 for <i>$120</i> of stuff.', 'You paid a hundred dollars for a hundred twenty of stuff.', dict(text='$100 → $120', color=Y, label='if you use the card')),
   ('$20 ÷ $120 = <b>16.7% off</b>. And only if you use the card.', 'Twenty divided by one twenty is sixteen point seven percent off. And only if you use the card.', dict(text='16.7%', color=G, label='real discount')),
   ('Forget it in a drawer and it\'s 0%. So before you chase that deal...', 'Forget it in a drawer, and it is zero percent. So before you chase that deal,', dict(text='0%', color=R, label='if unused'))],
  'Example promo math. Not financial advice.'),
 ('bsm54_unused_gift_cards', 'MONEY ADVENT #3', 'wave', 'you_number', [
   ('You might have <b>$244</b> sitting in a drawer right now.', 'You might have two hundred forty-four dollars sitting in a drawer right now.', dict(text='$244', color=G, label='average unused gift card value')),
   ('<i>43%</i> of Americans have an unused gift card.', 'Forty-three percent of Americans have an unused gift card.', dict(text='43%', color=Y, label='Bankrate survey')),
   ('Nationwide that\'s about <u>$27 billion</u> unspent.', 'Nationwide, that is about twenty-seven billion dollars unspent.', dict(text='$27B', color=R, label='unused gift cards & store credit')),
   ('Stores count unused cards as profit. Go check that drawer, because...', 'Stores can count the unused part as profit. Go check that drawer, because', dict(text='CHECK IT', color=BL, label='before it expires'))],
  'Bankrate gift card survey (YouGov, 2,373 adults). Not financial advice.'),
]
for i, (n, tag, style, hook, items, foot) in enumerate(S):
    mk(n, tag, style, hook, items, foot, i)
