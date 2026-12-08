"""Batch 3: seamless-loop split-screen Shorts. The last line runs into the first, the top half rolls
back to its opening state, and the bottom animation completes whole cycles over the exact duration."""
import json
F = json.load(open('specs/facts.json'))['facts']
TH = {'gold': dict(acc='#ffcf4a', bg1='#14130c', bg2='#2a2410', grid='#3a3218'), 'red': dict(acc='#ff6b6b', bg1='#160f1c', bg2='#2a1426', grid='#3a1f33'),
      'mint': dict(acc='#3ddc97', bg1='#0e1424', bg2='#14233f', grid='#1f2e50'), 'blue': dict(acc='#5aa9ff', bg1='#0b1426', bg2='#102544', grid='#1a3156'),
      'teal': dict(acc='#3ddc97', bg1='#0a1a1d', bg2='#0f2d30', grid='#18403f'), 'violet': dict(acc='#b48cff', bg1='#130f24', bg2='#211741', grid='#2e2357')}
B = lambda a, b, h, size=58, hit=False: dict(a=a, b=b, html=h, size=size, hit=hit)
G, R, Y, BL = '#3ddc97', '#ff6b6b', '#ffcf4a', '#5aa9ff'
h, d, car, lu, ins, er = F['hourly'], F['double'], F['car'], F['lunch'], F['inschool'], F['earn']
S = []
S.append(dict(name='bsm13_hourly_to_salary_trick', theme=TH['mint'], tag='QUICK MATH #2', bpm=96, chords=[[57, 60, 64], [55, 59, 62]],
  loop=dict(kind='pendulum', bg='#0b1220', hue=150, k=8),
  states=[dict(at=0, text='× 2, + 000', label='hourly pay → yearly salary'), dict(at=3.4, num=25, fmt='money', suffix='/hr', label='for example'),
          dict(at=6.6, num=h['quick'], fmt='money', color=G, label='about, per year'), dict(at=10.0, num=h['exact'], fmt='money', color=Y, label='exact: $25 × 2,080 hours', max=52000,
               bars=[dict(name='Quick trick', val=50000, color=G), dict(name='Exact', val=52000, color=Y)])],
  beats=[B(0, 3.2, 'Double it, and add three zeros.', 62), B(3.4, 6.4, "That's how you turn an hourly wage into a yearly salary.", 52),
         B(6.6, 9.8, '<b>$25</b> an hour? About <b>$50,000</b> a year.', 58, True), B(10.0, 13.6, 'Full time is 2,080 hours, so it\'s really <i>$52,000</i>.', 52, True),
         B(13.8, 17, 'Before tax. Next time you see an hourly wage, just...', 54)],
  foot='Full time = 40 hrs × 52 weeks = 2,080 hours, before tax. Not financial advice.',
  voice=['clear', 'confident'], lines=["Double it, and add three zeros.", "That's how you turn an hourly wage into a yearly salary.",
         "Twenty-five dollars an hour? About fifty thousand a year.", "Full time is two thousand eighty hours, so it's really fifty-two thousand.",
         "That's before tax. So next time you see an hourly wage, just"]))
S.append(dict(name='bsm14_credit_card_debt_doubles', theme=TH['red'], tag='MYTH VS MATH #4', bpm=84, chords=[[52, 55, 59], [48, 52, 55]],
  loop=dict(kind='squares', steps=8, pal=['#2a1426', '#ff6b6b', '#160f1c', '#ffcf4a']),
  states=[dict(at=0, num=d['exact_years'], fmt='raw1', suffix=' years', color=R, label='for card debt to double at 22.36%'),
          dict(at=3.6, text='72 ÷ 22.36', label='the rule of 72 ≈ 3.2 years'),
          dict(at=7.2, num=d['x2'], fmt='money', color=R, label='$1,000 becomes...', max=4000, bars=[dict(name='Start', val=1000, color=BL), dict(name='~3 years', val=2000, color=R)]),
          dict(at=10.6, num=d['x4'], fmt='money', color=R, label=f"...in about {d['x4_years']} years", max=4000,
               bars=[dict(name='Start', val=1000, color=BL), dict(name='~3 years', val=2000, color=R), dict(name='~6 years', val=4000, color=R)])],
  beats=[B(0, 3.4, 'At 22% interest, card debt <u>doubles</u> in about 3 years.', 54, True), B(3.6, 7.0, "That's the rule of 72: 72 divided by the rate.", 54),
         B(7.2, 10.4, '<b>$1,000</b> becomes <u>$2,000</u>...', 62), B(10.6, 14.0, f"...then <u>$4,000</u>, in about {d['x4_years']} years.", 58, True),
         B(14.2, 17.6, "If the balance just sits there, it keeps going, because...", 52)],
  foot='Avg APR 22.36% (Federal Reserve G.19, Q3 2026), monthly compounding, no payments or fees. Hypothetical. Not financial advice.',
  voice=['warning', 'deep'], lines=["At twenty-two percent interest, credit card debt doubles in about three years.",
         "That's the rule of seventy-two. Seventy-two, divided by the interest rate.", "A thousand dollars becomes two thousand.",
         f"Then four thousand, in about six years.", "If the balance just sits there, it keeps going. Because"]))
S.append(dict(name='bsm15_car_loan_real_cost', theme=TH['blue'], tag='WHERE IT GOES #5', bpm=92, chords=[[55, 59, 62], [52, 55, 59]],
  loop=dict(kind='gears', turns=2, bg='#0b1426', cols=['#5aa9ff', '#3ddc97', '#ffcf4a', '#ff6b6b']),
  states=[dict(at=0, num=car['P'], fmt='money', label='car loan'), dict(at=3.2, num=car['pay'], fmt='cents', suffix='/mo', color=BL, label='7.54% for 60 months'),
          dict(at=6.8, num=car['total'], fmt='money', color=Y, label='total paid back', max=36103,
               bars=[dict(name='Borrowed', val=30000, color=BL), dict(name='Interest', val=car['interest'], color=R)]),
          dict(at=10.4, num=car['interest'], fmt='money', color=R, label='just interest')],
  beats=[B(0, 3.0, 'A <b>$30,000</b> car loan.', 66), B(3.2, 6.6, f"At 7.54% for 5 years: <b>${car['pay']:,.2f}</b> a month.", 54),
         B(6.8, 10.2, f"You pay back <i>${car['total']:,}</i>.", 60, True), B(10.4, 13.8, f"<u>${car['interest']:,}</u> of that is interest.", 60, True),
         B(14.0, 17.4, "And that's before insurance, gas and repairs, on top of...", 52)],
  foot='Avg 60-month new car rate 7.54% at commercial banks (Federal Reserve G.19, Q3 2026). Example loan. Not financial advice.',
  voice=['explainer', 'calm'], lines=["A thirty-thousand-dollar car loan.", "At seven point five four percent for five years, that's about six hundred and two dollars a month.",
         "You pay back around thirty-six thousand, one hundred.", "Over six thousand dollars of that is interest.",
         "And that's before insurance, gas and repairs. All on top of"]))
S.append(dict(name='bsm16_lunch_out_vs_packed', theme=TH['gold'], tag='REAL COST #5', bpm=100, chords=[[60, 64, 67], [57, 60, 64]],
  loop=dict(kind='rollcircle', bg='#14130c', hue=30, n=14, cycles=6),
  states=[dict(at=0, num=15, fmt='money', suffix=' × 5', label='lunch out, every work day'), dict(at=3.0, num=lu['week'], fmt='money', label='per week'),
          dict(at=6.2, num=lu['year'], fmt='money', color=Y, label='per year (50 work weeks)'),
          dict(at=9.6, num=lu['home_year'], fmt='money', color=G, label='packed at ~$5 a day', max=3750,
               bars=[dict(name='Eating out', val=3750, color=Y), dict(name='Packed', val=1250, color=G)]),
          dict(at=13.0, num=lu['diff'], fmt='money', color=G, label='the difference')],
  beats=[B(0, 2.8, '<b>$15</b>, five days a week.', 64), B(3.0, 6.0, "That's <b>$75</b> a week on lunch.", 62),
         B(6.2, 9.4, "About <i>$3,750</i> a year.", 62, True), B(9.6, 12.8, 'Pack it for about $5, and it\'s <b>$1,250</b>.', 56),
         B(13.0, 16.6, "That's a <b>$2,500</b> difference, just from...", 58, True)],
  foot='Example prices: $15 lunch out vs ~$5 packed, 5 days a week, 50 weeks. Not financial advice.',
  voice=['relatable', 'casual'], lines=["Fifteen dollars, five days a week.", "That's seventy-five dollars a week on lunch.",
         "About three thousand, seven hundred fifty a year.", "Pack it for about five dollars, and it's twelve fifty.",
         "That's a twenty-five-hundred-dollar difference, just from"]))
S.append(dict(name='bsm17_interest_while_in_school', theme=TH['teal'], tag='WHERE IT GOES #6', bpm=90, chords=[[57, 60, 64], [53, 57, 60]],
  loop=dict(kind='runloop', seed=61, sky1='#0d2a33', sky2='#1d5a5a', hill='#123f44', lava='#ff6b6b', plat='#1c2f3e', top='#3ddc97', body='#5aa9ff'),
  states=[dict(at=0, num=0, fmt='cents', label='payments made so far'), dict(at=3.6, num=ins['P'], fmt='money', label='unsubsidized loan at 6.52%'),
          dict(at=7.2, num=ins['years'], fmt='raw1', suffix=' years', label='4 years of school + 6-month grace'),
          dict(at=10.6, num=ins['interest'], fmt='cents', color=R, label='interest built up before payment 1', max=7200,
               bars=[dict(name='Borrowed', val=5500, color=BL), dict(name='Interest', val=ins['interest'], color=R)])],
  beats=[B(0, 3.4, 'Your student loan charges interest before you pay a <u>cent</u>.', 52), B(3.6, 7.0, 'Take a <b>$5,500</b> unsubsidized loan at <b>6.52%</b>.', 54),
         B(7.2, 10.4, 'Four years of school, plus a six-month grace period...', 54), B(10.6, 14.0, f"...and it builds up about <u>${ins['interest']:,.0f}</u> in interest.", 54, True),
         B(14.2, 18.0, "Subsidized loans don't do this in school. Unsubsidized ones do. Which means...", 50)],
  foot='2026-27 undergrad rate 6.52%; simple interest over 4.5 years (Federal Student Aid). Example loan. Not financial advice.',
  voice=['story', 'warm'], lines=["Your student loan can charge interest before you ever pay a cent.", "Take a fifty-five hundred dollar unsubsidized loan, at six point five two percent.",
         "Four years of school, plus a six-month grace period.", "And it builds up about sixteen hundred dollars in interest.",
         "Subsidized loans don't do this while you're in school. Unsubsidized ones do. Which means"]))
S.append(dict(name='bsm18_earn_124_to_spend_100', theme=TH['violet'], tag='MYTH VS MATH #5', bpm=98, chords=[[57, 60, 64], [52, 55, 59]],
  loop=dict(kind='wavebars', bg='#130f24', hue=250, cycles=5),
  states=[dict(at=0, num=er['earn'], fmt='cents', color=Y, label='earned, to spend $100'), dict(at=3.4, num=12, fmt='pct', label='federal tax (12% bracket)'),
          dict(at=6.8, num=7.65, fmt='raw2', suffix='%', label='payroll tax (FICA)'),
          dict(at=10.0, num=er['keep_c'], fmt='int', suffix='¢', color=G, label='kept from each extra dollar', max=100,
               bars=[dict(name='You keep', val=80.35, color=G, fmt='raw1'), dict(name='Taxes', val=19.65, color=R, fmt='raw1')]),
          dict(at=13.4, num=er['earn'], fmt='cents', color=Y, label='earned, to spend $100')],
  beats=[B(0, 3.2, 'To spend <b>$100</b>, you have to earn about <i>$124</i>.', 56, True), B(3.4, 6.6, 'In the 12% bracket, federal tax takes 12 cents of each extra dollar.', 50),
         B(6.8, 9.8, 'Payroll tax takes another <u>7.65</u> cents.', 58), B(10.0, 13.2, 'So you keep about <b>80 cents</b> of every dollar.', 56, True),
         B(13.4, 17.0, "Which means that $100 purchase really costs you more, because...", 52)],
  foot='2026 federal 12% bracket + 7.65% FICA (IRS, SSA). State tax not included. Not tax advice.',
  voice=['playful', 'upbeat'], lines=["To spend a hundred dollars, you have to earn about a hundred and twenty-four.",
         "In the twelve percent bracket, federal tax takes twelve cents of each extra dollar.", "Payroll tax takes another seven point six five cents.",
         "So you keep about eighty cents of every dollar you earn.", "Which means that hundred-dollar purchase really costs you more. Because"]))
for sp in S:
    sp.update(scene='splitnum', layout='split', seamless=True, duration=18)
    lines, tone = sp.pop('lines'), sp.pop('voice'); assert len(lines) == len(sp['beats']), sp['name']
    json.dump(sp, open(f"specs/{sp['name']}.json", 'w'), indent=1)
    json.dump(dict(name=sp['name'], voice='auto', tone=tone, speed=1.08, gap=.42, lines=lines), open(f"voice/{sp['name']}.json", 'w'), indent=1)
    print(sp['name'])
