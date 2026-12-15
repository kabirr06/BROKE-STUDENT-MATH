"""Batch 13 (Dec 15): career pay decoded x5 + famous paycheck + 'how long to buy X' x4.
CTA moved to the END (mid-video promo hurt retention per Dec 15 analysis)."""
import json, sys; sys.path.insert(0, 'tools')
from make_specs11 import PAL, TONES, G, R, Y, BL, GOLD, OR
CTA = 'Subscribe, and comment whose pay I should break down next.'
def mk(name, n, pal, hook, items, foot, i):
    T = [round(k*3.5, 2) for k in range(len(items)+1)]
    beats = [dict(a=T[k], b=T[k+1]-.2, html=h, size=52, hit=k in (0, len(items)-2)) for k, (h, _, _) in enumerate(items)]
    states = [dict(st, at=T[k]) for k, (_, _, st) in enumerate(items)]
    theme, loop = PAL[pal]
    sp = dict(name=name, theme=theme, tag=f'PAYCHECK DECODED #{n}', bpm=96+(i % 3)*4, chords=[[57,60,64],[55,59,62]],
              loop=dict(loop, seed=i+31), states=states, beats=beats, foot=foot, scene='splitnum', layout='split',
              seamless=True, duration=T[-1], hook=hook, palette=pal)
    json.dump(sp, open(f'specs/{name}.json', 'w'), indent=1)
    json.dump(dict(name=name, voice='auto', tone=TONES[i % 5], speed=1.12, gap=.28, lines=[s for _, s, _ in items]), open(f'voice/{name}.json', 'w'), indent=1)
    print(name)
end = lambda q: (f'{q} <b>Subscribe</b> and comment whose pay I break down next.', f'{q} {CTA}', dict(text='WHO NEXT?', color=G, label='comment a name'))
TAX = 'Take-home = federal income tax (2026 single, $16,100 standard deduction, IRS) + FICA (SSA). State/city tax not included. Not financial or tax advice.'
S = [
 ('bsm70_career_investment_banking','navy-yellow','career',[
  ('First-year <b>investment banker</b>. What do you actually make?','First-year investment banker. What do you actually make?',dict(text='IB ANALYST',color=Y,label='year 1, big US banks')),
  ('Base: <i>$110K–$125K</i>. Bonus: about <i>$55K–$100K</i>.','Base salary, one ten to one twenty-five K. Bonus, about fifty-five to a hundred K.',dict(text='$110–125K',color=BL,label='+ $55K–$100K bonus')),
  ('All-in: $165K–$225K. Average <b>$195K</b> = $16,250 a month.','All in, one sixty-five to two twenty-five K. Average, one ninety-five K. Sixteen thousand two fifty a month.',dict(text='$195K/YR',color=Y,label='$16,250 a month')),
  ('After federal tax + FICA: about <b>$145,200</b>. $12,100 a month.','After federal tax and FICA, about one forty-five thousand. Twelve thousand one hundred a month.',dict(text='$12,100/MO',color=G,label='before state & city tax')),
  ('But analysts average <u>78 hours a week</u>. That\'s <b>$48 an hour</b>.','But analysts average seventy-eight hours a week. That is forty-eight dollars an hour.',dict(text='$48/HR',color=R,label='$195K ÷ (78 h × 52)')),
  end('Worth it?')],
  'Comp: Mergers & Inquisitions 2026 report via OnlineCourseing ($110K-$125K base, $165K-$225K total). Hours: 300+ analyst survey, 78 h/week. '+TAX),
 ('bsm71_career_big4_consulting','blue-orange','career',[
  ('First-year <b>Big 4 consultant</b>. What\'s the real pay?','First-year Big Four consultant. What is the real pay?',dict(text='BIG 4',color=OR,label='Deloitte, PwC, EY, KPMG')),
  ('Base: <i>$78K–$100K</i>. Bonus: up to about <i>$12.5K</i>.','Base, seventy-eight to a hundred K. Bonus, up to about twelve and a half K.',dict(text='$78–100K',color=BL,label='+ up to $12.5K bonus')),
  ('Average: about <b>$95K</b> a year. $7,940 a month.','Average, about ninety-five K a year. Seven thousand nine forty a month.',dict(text='$95K/YR',color=OR,label='$7,940 a month')),
  ('After federal tax + FICA: about <b>$75,800</b>. $6,320 a month.','After federal tax and FICA, about seventy-five thousand eight hundred. Sixty-three twenty a month.',dict(text='$6,320/MO',color=G,label='before state tax')),
  ('At a 50-hour week, that\'s about <b>$37 an hour</b>.','At a fifty-hour week, that is about thirty-seven dollars an hour.',dict(text='$37/HR',color=R,label='assumes 50 h/week')),
  end('Worth it?')],
  'Undergrad core-consulting offers: Management Consulted 2026 salary report (Deloitte $84K-$95K, EY/PwC up to $90K, KPMG $78K-$94K, Deloitte CS $100K; bonuses up to $12.5K). 50-hour week is an assumption. '+TAX),
 ('bsm72_career_biglaw_litigation','black-green','career',[
  ('First-year <b>corporate litigator</b> at a big law firm. The pay?','First-year corporate litigator at a big law firm. The pay?',dict(text='BIGLAW',color=G,label='first-year associate')),
  ('Base: <i>$225K–$235K</i>. Bonus: about <i>$20K–$26K</i>.','Base, two twenty-five to two thirty-five K. Bonus, about twenty to twenty-six K.',dict(text='$225–235K',color=BL,label='+ $20K–$26K bonus')),
  ('Average: <b>$253K</b> a year. $21,080 a month.','Average, two fifty-three K a year. Twenty-one thousand eighty a month.',dict(text='$253K/YR',color=G,label='$21,080 a month')),
  ('After federal tax + FICA: about <b>$185,150</b>. $15,430 a month.','After federal tax and FICA, about one eighty-five thousand. Fifteen thousand four thirty a month.',dict(text='$15,430/MO',color=Y,label='before state & city tax')),
  ('Target: about <u>2,000 billable hours</u>. That\'s <b>$126 per billed hour</b>.','The target is about two thousand billable hours. That is a hundred twenty-six dollars per billed hour.',dict(text='$126/HR',color=R,label='billed hours only, real hours are more')),
  end('Worth it?')],
  'Base: Milbank scale $235K from July 2026 (LawFuel), $225K at firms not yet matched (Cravath site). Bonus: Cravath memos, first-year year-end + special ~$20K-$26K. Billable target ~2,000 h (Bloomberg Law). '+TAX),
 ('bsm73_career_hedge_fund','navy-yellow','career',[
  ('<b>Hedge fund analyst</b>, year one. What\'s the pay?','Hedge fund analyst, year one. What is the pay?',dict(text='HEDGE FUND',color=Y,label='entry-level analyst')),
  ('Base: <i>$100K–$150K</i>. Bonus: <i>50%–100%</i> of base.','Base, one hundred to one fifty K. Bonus, fifty to a hundred percent of base.',dict(text='$100–150K',color=BL,label='+ 50–100% bonus')),
  ('All-in: $150K–$250K. Average <b>$200K</b> = $16,670 a month.','All in, one fifty to two fifty K. Average two hundred K. Sixteen thousand six seventy a month.',dict(text='$200K/YR',color=Y,label='$16,670 a month')),
  ('After federal tax + FICA: about <b>$148,900</b>. $12,410 a month.','After federal tax and FICA, about one forty-nine thousand. Twelve thousand four ten a month.',dict(text='$12,410/MO',color=G,label='before state & city tax')),
  ('At 60 hours a week: about <b>$64 an hour</b>. Bonuses swing hard.','At sixty hours a week, about sixty-four dollars an hour. And bonuses swing hard.',dict(text='$64/HR',color=R,label='assumes 60 h/week')),
  end('Worth it?')],
  'Comp: Wall Street Careers 2026 hedge fund salary guide (analyst base $100K-$150K, bonus 50-100%, total $150K-$250K). 60-hour week is an assumption. '+TAX),
 ('bsm74_career_private_equity','blue-orange','career',[
  ('<b>Private equity associate</b>, year one. The pay?','Private equity associate, year one. The pay?',dict(text='PRIVATE EQUITY',color=OR,label='usually after 2 years of banking')),
  ('Base: <i>$150K–$200K</i>. With bonus: <i>$175K–$400K</i>.','Base, one fifty to two hundred K. With bonus, one seventy-five to four hundred K.',dict(text='$175–400K',color=BL,label='smaller funds → megafunds')),
  ('Average: about <b>$288K</b> a year. $23,960 a month.','Average, about two eighty-eight K a year. Twenty-three thousand nine sixty a month.',dict(text='$288K/YR',color=OR,label='$23,960 a month')),
  ('After federal tax + FICA: about <b>$207,300</b>. $17,280 a month.','After federal tax and FICA, about two hundred seven thousand. Seventeen thousand two eighty a month.',dict(text='$17,280/MO',color=G,label='before state & city tax')),
  ('At 65 hours a week: about <b>$85 an hour</b>.','At sixty-five hours a week, about eighty-five dollars an hour.',dict(text='$85/HR',color=R,label='assumes 65 h/week')),
  end('Worth it?')],
  'Comp: Wall Street Playbook PE Compensation 2026 (associate base $150K-$200K; year-1 total $175K-$250K lower mid-market to $350K-$400K megafund). 65-hour week is an assumption. Excludes carry. '+TAX),
 ('bsm75_athlete_messi_ps5','black-gold','famous',[
  ('<b>Lionel Messi</b> made <i>$140 million</i> last year. Here\'s the split.','Lionel Messi made a hundred forty million dollars last year. Here is the split.',dict(text='MESSI',color=GOLD,label='Forbes 2026')),
  ('<i>$70M</i> from soccer. <i>$70M</i> from sponsors and business.','Seventy million from soccer. Seventy million from sponsors and business.',dict(text='$70M + $70M',color=BL,label='on-field + off-field')),
  ('That\'s <b>$15,980 every hour</b>. Even while he sleeps.','That is fifteen thousand nine eighty every hour. Even while he sleeps.',dict(text='$15,980/HR',color=GOLD,label='÷ 8,760 hours a year')),
  ('A <b>$550 PS5</b>? He earns that in about <u>2 minutes</u>.','A five fifty PS5? He earns that in about two minutes.',dict(text='2 MINUTES',color=R,label='PS5 disc, US price')),
  end('Your turn.')],
  'Forbes World\'s Highest-Paid Athletes 2026 (May 2025-May 2026, before tax and fees). PS5 $549.99 US list price (Sony, Aug 2026). Not affiliated with any player, club, league or brand. Not financial advice.'),
 ('bsm76_athlete_ronaldo_iphones','black-gold','famous',[
  ('<b>Cristiano Ronaldo</b> made <i>$300 million</i> last year. No. 1 in the world.','Cristiano Ronaldo made three hundred million last year. Number one in the world.',dict(text='RONALDO',color=GOLD,label='Forbes 2026')),
  ('<i>$235M</i> playing for Al Nassr. <i>$65M</i> off the pitch.','Two thirty-five million playing for Al Nassr. Sixty-five million off the pitch.',dict(text='$235M + $65M',color=BL,label='on-field + off-field')),
  ('That\'s <b>$34,250 an hour</b>. About $9.50 a second.','That is thirty-four thousand two fifty an hour. About nine fifty a second.',dict(text='$34,250/HR',color=GOLD,label='÷ 8,760 hours a year')),
  ('An iPhone 18 Pro for each of his <b>5 kids</b>: $5,995. That\'s <u>10.5 minutes</u>.','An iPhone eighteen Pro for each of his five kids is five thousand nine ninety-five. That is ten and a half minutes.',dict(text='10.5 MIN',color=R,label='5 × $1,199')),
  end('Christmas sorted.')],
  'Forbes World\'s Highest-Paid Athletes 2026 (before tax and fees). iPhone 18 Pro 256GB $1,199 US (Apple, Sept 2026). Not affiliated with any player, club, league or brand. Not financial advice.'),
 ('bsm77_athlete_neymar_visionpro','black-gold','famous',[
  ('<b>Neymar</b> went from about <i>€98 million</i> a year to <i>€1.66 million</i>.','Neymar went from about ninety-eight million euros a year, to one point six six million.',dict(text='NEYMAR',color=GOLD,label='reported salaries')),
  ('Al Hilal to Santos. A <b>98% pay cut</b>.','Al Hilal to Santos. A ninety-eight percent pay cut.',dict(text='−98%',color=R,label='fixed salary, before image rights')),
  ('At Santos: about <b>$206 an hour</b>. At Al Hilal: about $12,200.','At Santos, about two hundred six dollars an hour. At Al Hilal, about twelve thousand two hundred.',dict(text='$206/HR',color=BL,label='÷ 8,760 hours a year')),
  ('A <b>$3,699 Vision Pro</b>: <u>18 hours</u> now. It used to take 18 minutes.','A thirty-six ninety-nine Vision Pro takes eighteen hours now. It used to take eighteen minutes.',dict(text='18 HRS vs 18 MIN',color=GOLD,label='Santos vs Al Hilal')),
  end('Still rich.')],
  'Reported salaries (estimates): Santos €1.66M/yr, Al Hilal €98.4M/yr (Foot Mercato). Excludes image rights and sponsors. €1 = $1.0866 (ECB, Dec 2026). Vision Pro $3,699 US (Apple, June 2026). Not affiliated with any player, club, league or brand. Not financial advice.'),
 ('bsm78_athlete_lebron_gwagon','black-gold','famous',[
  ('<b>LeBron James</b> made <i>$137.8 million</i> last year. Then took a <b>92% pay cut</b>.','LeBron James made a hundred thirty-seven point eight million last year. Then took a ninety-two percent pay cut.',dict(text='LEBRON',color=GOLD,label='Forbes 2026')),
  ('Last season: <i>$52.6M</i> salary, about <i>$85M</i> off the court.','Last season, fifty-two point six million in salary, and about eighty-five million off the court.',dict(text='$52.6M + $85M',color=BL,label='salary + endorsements')),
  ('With the 76ers now: <b>$3.88M</b>. The veteran minimum.','With the seventy-sixers now, three point eight eight million. The veteran minimum.',dict(text='$3.88M',color=R,label='2026-27 salary')),
  ('A <b>$153,900 G-Wagon</b>: <u>9.8 hours</u> of last year\'s LeBron. On today\'s salary alone: 348 hours.','A hundred fifty-three thousand dollar G-Wagon is nine point eight hours of last year\'s LeBron. On today\'s salary alone, three hundred forty-eight hours.',dict(text='9.8 HRS',color=GOLD,label='vs 348 h on new salary')),
  end('Still a G-Wagon.')],
  'Forbes 2026 ($137.8M; May 2025-May 2026). 2025-26 salary $52,627,153; 2026-27 76ers salary $3,876,529 (FanSided/HoopsHype). G 550 MSRP $153,900 (2026 model year). ÷ 8,760 hours a year. Not affiliated with any player, team, league or brand. Not financial advice.'),
]
if __name__ == '__main__':
    for i, (n, pal, hook, items, foot) in enumerate(S):
        mk(n, 16+i, pal, hook, items, foot, i)
