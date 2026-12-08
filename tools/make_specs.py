import json
D=json.load(open('specs/facts.json'));F=D['facts']
def m(v,d=0): return f"${v:,.{d}f}"
TH={'mint':dict(acc='#3ddc97',bg1='#0e1424',bg2='#14233f',grid='#1f2e50'),
    'red':dict(acc='#ff6b6b',bg1='#160f1c',bg2='#2a1426',grid='#3a1f33'),
    'blue':dict(acc='#5aa9ff',bg1='#0b1426',bg2='#102544',grid='#1a3156'),
    'gold':dict(acc='#ffcf4a',bg1='#14130c',bg2='#2a2410',grid='#3a3218'),
    'teal':dict(acc='#3ddc97',bg1='#0a1a1d',bg2='#0f2d30',grid='#18403f'),
    'violet':dict(acc='#b48cff',bg1='#130f24',bg2='#211741',grid='#2e2357')}
B=lambda a,b,h,size=78,hit=False:dict(a=a,b=b,html=h,size=size,hit=hit)
c,cc,r,p,l,s=F['coffee'],F['cc'],F['raise'],F['pay'],F['loan'],F['subs']
specs=[
 dict(name='bsm01_coffee_real_cost',scene='coffee',theme=TH['mint'],tag='REAL COST #1',duration=20,bpm=92,chords=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]],
  steps=[dict(v=6,n=1,lab='per day'),dict(at=3.6,dur=1.2,v=c['week'],n=7,lab='per week'),dict(at=7.0,dur=1.6,v=c['year'],n=365,lab='per year'),
         dict(at=10.6,dur=2.2,v=c['ten'],n=3650,lab='in 10 years'),dict(at=17.6,dur=.7,v=6,n=1,lab='per day')],
  counters=[[3.6,4.8],[7.0,8.6],[10.6,12.8]],
  beats=[B(0,3.4,'One <b>$6</b> coffee a day.'),B(3.6,6.8,"Doesn't sound like much, right?",72),B(7.0,10.4,f"That's <b>{m(c['year'])}</b> a year.",hit=True),
         B(10.6,14.2,f"<i>{m(c['ten'])}</i> in 10 years.",84,True),B(14.4,17.4,'Not saying quit coffee. Just know the number.',62),B(17.6,20,"Comment your daily habit. I'll do the math.",62)],
  foot='Assumes $6 every day, no price changes, no interest. Education only, not financial advice.'),
 dict(name='bsm02_minimum_payment_trap',scene='cc',theme=TH['red'],tag='MYTH VS MATH #1',duration=22,bpm=84,chords=[[52,55,59],[48,52,55],[45,48,52],[47,50,54]],
  drawA=[3.0,10.0],drawB=[14.6,16.6],counters=[[3.0,10.0]],
  beats=[B(0,2.8,'Myth: paying the minimum is <u>fine</u>.',72),B(3.0,6.4,f"<u>$2,000</u> on a card. Minimum starts at <i>${round(cc['first_min'])}</i>.",64),
         B(6.6,10.2,'The balance drops... slowly.',72),B(10.4,14.4,f"<u>{cc['years']} years</u> and <u>{m(cc['interest'])}</u> in interest.",68,True),
         B(14.6,18.2,'Pay a flat <b>$100</b> a month instead?',72),B(18.4,22,f"<b>{cc['m100']} months</b>. <b>{m(cc['interest100'])}</b> interest.",72,True)],
  foot=f"Avg card APR {cc['apr']}% (Federal Reserve G.19, Q3 2026). Minimum = 1% + interest, $25 floor. Cards vary. Not financial advice."),
 dict(name='bsm03_raise_tax_bracket_myth',scene='raise',theme=TH['blue'],tag='MYTH VS MATH #2',duration=22,bpm=96,chords=[[60,64,67],[57,60,64],[53,57,60],[55,59,62]],
  fill=[3.2,6.0,6.6,8.0],counters=[[3.2,6.0],[6.6,8.0]],
  beats=[B(0,3.0,'Myth: a raise can make you take home <u>less</u>.',70),B(3.2,6.4,f"You earn <b>{m(r['a'])}</b>. <b>{m(r['taxable_a'])}</b> of it gets taxed.",62),
         B(6.6,9.2,'A <b>$1,000</b> raise crosses the 22% line.',66),B(9.4,12.8,'But only the <u>$500</u> above the line pays 22%.',66),
         B(13.0,16.6,f"Extra tax: <u>${r['extra_fed']}</u> federal + <u>${r['extra_fica']:.2f}</u> FICA.",62),B(16.8,20.2,f"You keep <b>${r['keep']:,.2f}</b> of the raise.",72,True),
         B(20.4,22,'Myth: busted.',84)],
  foot='2026 single filer, standard deduction, federal tax + FICA only (IRS, SSA). State tax not included. Not tax advice.'),
 dict(name='bsm04_20_an_hour_paycheck',scene='pay',theme=TH['gold'],tag='WHERE IT GOES #1',duration=20,bpm=100,chords=[[55,59,62],[52,55,59],[48,52,55],[50,54,57]],
  split=[2.8,6.0,1.3],counters=[[2.8,4.0]],
  beats=[B(0,2.6,'<b>$20 an hour</b>, full time.',80),B(2.8,5.8,f"That's <b>{m(p['gross'])}</b> a year. Where does it go?",64),
         B(6.0,10.0,'Taxes come out first.',76),B(10.2,14.2,f"You keep <b>{m(p['keep'],2)}</b>.",76,True),
         B(14.4,17.6,f"About <b>{m(round(p['keep_week']))}</b> a week, or <i>${p['keep_hr']:.2f}</i> an hour.",62),B(17.8,20,'Before state tax, rent and everything else.',62)],
  foot='2026 single filer, standard deduction, federal tax + FICA (IRS, SSA). State tax not included. Not tax advice.'),
 dict(name='bsm05_student_loan_interest',scene='loan',theme=TH['teal'],tag='WHERE IT GOES #2',duration=22,bpm=88,chords=[[57,60,64],[55,59,62],[53,57,60],[52,55,59]],
  tl=[3.0,8.0,10.4,14.6],counters=[[3.0,8.0]],
  beats=[B(0,2.8,'<u>$25,000</u> in student loans.',80),B(3.0,6.4,f"At <b>{l['rate']}%</b>, the standard plan is <b>${round(l['pay'])}</b> a month.",62),
         B(6.6,10.2,'For ten years. 120 payments.',72),B(10.4,14.4,f"You pay back <u>{m(l['total'])}</u>. <u>{m(l['interest'])}</u> is interest.",62,True),
         B(14.6,18.4,'Add <b>$100</b> a month?',80),B(18.6,22,f"Done in <b>{l['m_extra']} months</b>. <b>{m(l['saved'])}</b> less interest.",64,True)],
  foot='2026-27 undergrad federal loan rate (Federal Student Aid). Ignores interest while in school. Not financial advice.'),
 dict(name='bsm06_subscription_creep',scene='subs',theme=TH['violet'],tag='REAL COST #2',duration=20,bpm=104,chords=[[60,63,67],[56,60,63],[58,62,65],[55,58,62]],
  items=[dict(name='Netflix Standard',p=19.99,c='#ff6b6b'),dict(name='Spotify Premium',p=12.99,c='#3ddc97'),dict(name='Cloud storage',p=9.99,c='#5aa9ff'),dict(name='Fitness app',p=9.99,c='#ffcf4a')],
  tl=[0,1.4,8.4,13.0],counters=[[8.4,9.6],[13.0,14.0]],
  beats=[B(0,2.6,'Just a few subscriptions.',78),B(2.8,5.6,'Each one feels small.',78),B(5.8,8.2,f"Together: <b>{m(s['month'],2)}</b> a month.",72),
         B(8.4,12.8,f"That's <b>{m(s['year'],2)}</b> a year.",76,True),B(13.0,16.6,f"Or <i>{round(s['hours'])} hours</i> of work at $15 an hour.",64,True),
         B(16.8,20,'Which ones do you actually use?',72)],
  foot='Netflix Standard $19.99, Spotify Premium $12.99 (2026 US prices). Other two are example prices. Not financial advice.'),
]
for sp in specs:
    json.dump(sp,open(f"specs/{sp['name']}.json",'w'),indent=1)
print('\n'.join(x['name'] for x in specs))
