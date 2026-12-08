"""Batch 8 (Dec 15): credit scores and inflation (Like I'm 10) plus phone-upgrade math. Same seamless split format."""
import json
TH = {'blue': dict(acc='#5aa9ff', bg1='#0b1426', bg2='#102544', grid='#1a3156'),
      'gold': dict(acc='#ffcf4a', bg1='#14130c', bg2='#2a2410', grid='#3a3218'),
      'teal': dict(acc='#3ddc97', bg1='#0a1a1d', bg2='#0f2d30', grid='#18403f')}
B = lambda a, b, h, size=56, hit=False: dict(a=a, b=b, html=h, size=size, hit=hit)
G, R, Y, BL, V = '#3ddc97', '#ff6b6b', '#ffcf4a', '#5aa9ff', '#b48cff'
T = [0, 3.4, 6.8, 10.2, 13.6, 17.4]
def beats(*hs):
    return [B(T[i], T[i + 1] - .2, h[0], h[1], h[2] if len(h) > 2 else False) for i, h in enumerate(hs)]
def st(i, **k):
    k['at'] = T[i]; return k
PHONE = 1099
S = []
S.append(dict(name='bsm34_credit_score_explained', theme=TH['blue'], tag="LIKE I'M 10 #9", bpm=94, chords=[[55, 59, 62], [52, 55, 59]],
  loop=dict(kind='rollcircle', bg='#0b1426', hue=220, n=14, cycles=5),
  states=[st(0, text='300–850', color=BL, label='a credit score = your money report card'),
          st(1, num=35, fmt='pct', color=G, label='paying on time: the biggest part'),
          st(2, num=30, fmt='pct', color=Y, label='how much of your limit you use', max=35,
             bars=[dict(name='On time', val=35, color=G, fmt='pct'), dict(name='Amount owed', val=30, color=Y, fmt='pct'),
                   dict(name='History length', val=15, color=BL, fmt='pct')]),
          st(3, text='7 YEARS', color=R, label='how long a late payment can stay on your report'),
          st(4, text='TRUST', color=BL, label='lenders use it to decide, and to set your rate')],
  beats=beats(('A <b>credit score</b> is a report card for how you handle borrowed money.', 50),
              ('The biggest part, about <b>35%</b>: do you pay on time?', 58, True),
              ('Next, about <i>30%</i>: how much of your credit limit you\'re using.', 54),
              ('Miss a payment and it can stay on your report for up to <u>7 years</u>.', 52, True),
              ('Lenders use it to decide if they trust you, and what rate you pay. So...', 50)),
  foot='FICO score weights per myFICO; late payments can stay up to 7 years (FCRA). Simplified. Not financial advice.',
  voice=['clear', 'teacher'], lines=["A credit score is a report card for how you handle borrowed money.",
         "The biggest part, about thirty-five percent, is simple. Do you pay on time?",
         "Next, about thirty percent, is how much of your credit limit you're using.",
         "Miss a payment, and it can stay on your credit report for up to seven years.",
         "Lenders use your score to decide if they trust you, and what interest rate you pay. So,"]))
S.append(dict(name='bsm35_inflation_explained', theme=TH['gold'], tag="LIKE I'M 10 #10", bpm=96, chords=[[60, 64, 67], [57, 60, 64]],
  loop=dict(kind='pendulum', bg='#14130c', hue=45, k=7),
  states=[st(0, text='INFLATION', color=Y, label='when prices go up, your dollar buys less'),
          st(1, num=3.7, fmt='raw1', suffix='%', color=R, label='US prices, 12 months to Sept 2026 (CPI)'),
          st(2, num=103.70, fmt='cents', color=R, label='what $100 of stuff from a year ago costs'),
          st(3, num=122, fmt='money', color=R, label='$100 of stuff from Oct 2021, today', max=122,
             bars=[dict(name='Oct 2021', val=100, color=BL), dict(name='Oct 2026', val=122, color=R)]),
          st(4, text='RAISE?', color=Y, label='if your pay grows slower, you fall behind')],
  beats=beats(('<b>Inflation</b> means prices go up, so each dollar buys a bit less.', 52),
              ('Over the year to September, US prices rose about <u>3.7%</u>.', 56, True),
              ('So $100 of stuff from a year ago now costs about <b>$103.70</b>.', 54),
              ('Over five years? That same $100 of stuff costs about <u>$122</u>.', 54, True),
              ('If your pay grows slower than that, you\'re falling behind. That\'s why...', 50)),
  foot='BLS CPI-U: +3.7% for 12 months to Sept 2026; +22.0% over 5 years to Oct 2026. Not financial advice.',
  voice=['warm', 'story'], lines=["Inflation means prices go up, so each dollar buys a little less.",
         "Over the year to September, prices in the US rose about three point seven percent.",
         "So a hundred dollars of stuff from a year ago now costs about a hundred and three seventy.",
         "Over five years? That same hundred dollars of stuff costs about a hundred and twenty-two.",
         "If your pay grows slower than prices, you're falling behind. And that's why"]))
S.append(dict(name='bsm36_phone_upgrade_math', theme=TH['teal'], tag='REAL COST #8', bpm=100, chords=[[57, 60, 64], [55, 59, 62]],
  loop=dict(kind='gears', turns=2, bg='#0a1a1d', cols=['#3ddc97', '#5aa9ff', '#ffcf4a', '#b48cff']),
  states=[st(0, num=PHONE, fmt='money', color=G, label='example new phone price'),
          st(1, num=PHONE / 36, fmt='cents', suffix='/mo', color=BL, label='spread over 36 months'),
          st(2, num=4 * PHONE, fmt='money', color=R, label='new phone every 2 years, for 8 years'),
          st(3, num=2 * PHONE, fmt='money', color=G, label='new phone every 4 years, for 8 years', max=4 * PHONE,
             bars=[dict(name='Every 2 yrs', val=4 * PHONE, color=R), dict(name='Every 4 yrs', val=2 * PHONE, color=G)]),
          st(4, num=2 * PHONE, fmt='money', color=G, label='kept by waiting')],
  beats=beats(('A new phone costs about <b>$1,099</b>.', 60),
              ('Split over 36 months it feels like only <i>$30.53</i> a month.', 56),
              ('Upgrade every 2 years for 8 years: <u>$4,396</u>.', 58, True),
              ('Every 4 years instead: <b>$2,198</b>.', 60, True),
              ('Same 8 years, $2,198 kept, just by waiting. Next time you want to upgrade...', 50)),
  foot='Example price before tax, trade-ins and plan costs. Not financial advice.',
  voice=['casual', 'relatable'], lines=["A new phone costs about eleven hundred dollars.",
         "Split over thirty-six months, it feels like only thirty dollars a month.",
         "Upgrade every two years for eight years, and that's about forty-four hundred dollars.",
         "Upgrade every four years instead? About twenty-two hundred.",
         "Same eight years, twenty-two hundred dollars kept, just by waiting. So next time you want an upgrade, remember,"]))
for sp in S:
    sp.update(scene='splitnum', layout='split', seamless=True, duration=18)
    lines, tone = sp.pop('lines'), sp.pop('voice'); assert len(lines) == len(sp['beats']), sp['name']
    json.dump(sp, open(f"specs/{sp['name']}.json", 'w'), indent=1)
    json.dump(dict(name=sp['name'], voice='auto', tone=tone, speed=1.06, gap=.42, lines=lines), open(f"voice/{sp['name']}.json", 'w'), indent=1)
    print(sp['name'])
