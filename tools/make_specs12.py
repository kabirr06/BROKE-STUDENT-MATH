"""Batch 12 (Dec 15): HERO format = Famous Paycheck Decoded (name first -> per-unit number -> years of YOUR job)."""
import sys; sys.path.insert(0,'tools')
from make_specs11 import mk, GOLD, BL, R, Y, G
END = "Comment who I should do next."
AVG = 'Not affiliated with any player, club or league. Before tax and fees. Not financial advice.'
S = [
 ('bsm65_pd_ronaldo_per_second','famous',[
  ('<b>Cristiano Ronaldo</b> earns how much <i>per second</i>?','Cristiano Ronaldo earns how much per second?',dict(text='RONALDO',color=GOLD,label='$300M in a year (Forbes)')),
  ('$300 million ÷ 31.5 million seconds in a year.','Three hundred million, divided by thirty-one point five million seconds in a year.',dict(text='$300M ÷ 31.5M s',color=BL,label='every second, even asleep')),
  ('About <b>$9.50 a second</b>. This Short = <u>$190</u>.','About nine fifty a second. While you watch this Short, about a hundred ninety dollars.',dict(text='$9.50/SEC',color=GOLD,label='≈ $190 per 20 seconds')),
  (f'One hour of his = <b>10 months</b> of a $20/hr job. {END}',f'One hour of his pay is ten months of a twenty dollar an hour job. {END} So,',dict(text='10 MONTHS',color=R,label='1,712 work hours'))],
  'Forbes 2026 Highest-Paid Athletes: Ronaldo ~$300M total ($235M on-field, $65M off-field), May 2025-May 2026. '+AVG),
 ('bsm66_pd_ohtani_2m','famous',[
  ('<b>Shohei Ohtani</b> signed for $700 million… and gets <i>$2M a year</i>.','Shohei Ohtani signed for seven hundred million dollars. And gets two million a year.',dict(text='OHTANI',color=GOLD,label='10 years, $700M')),
  ('He deferred <i>$68M a year</i>, paid 2034 to 2043, no interest.','He deferred sixty-eight million a year, paid from twenty thirty-four to twenty forty-three, with no interest.',dict(text='$68M LATER',color=BL,label='97% deferred')),
  ('So today he takes home <b>$2M</b> a year from the Dodgers.','So today, he gets two million a year from the Dodgers.',dict(text='$2M/YR',color=GOLD,label='2024–2033 salary')),
  (f'Still = <b>48 years</b> of a $20/hr job. Every year. {END}',f'Still forty-eight years of a twenty dollar an hour job. Every year. {END} So,',dict(text='48 YEARS',color=R,label='$2M ÷ $41,600'))],
  'Ohtani 10 yr / $700M; $68M of $70M per year deferred, paid 2034-2043 without interest (MLB.com, NBC Sports). '+AVG),
 ('bsm67_pd_lebron_per_game','famous',[
  ('<b>LeBron James</b> made how much <i>per game</i> last season?','LeBron James made how much per game last season?',dict(text='LEBRON',color=GOLD,label='2025–26: $52.6M')),
  ('$52.6 million ÷ 82 games.','Fifty-two point six million, divided by eighty-two games.',dict(text='$52.6M ÷ 82',color=BL,label='regular season')),
  ('<b>$641,800</b> a game. That\'s <u>$13,400</u> a minute.','Six hundred forty-one thousand eight hundred a game. That is thirteen thousand four hundred a minute.',dict(text='$641,800',color=GOLD,label='per 48-minute game')),
  (f'One game = <b>15 years</b> of a $20/hr job. {END}',f'One game is fifteen years of a twenty dollar an hour job. {END} So,',dict(text='15 YEARS',color=R,label='$641,800 ÷ $41,600'))],
  'LeBron 2025-26 salary $52,627,153 (player option, AP/Spotrac). Salary ÷ 82 games. '+AVG),
 ('bsm68_pd_clark_salary_share','famous',[
  ('<b>Caitlin Clark</b> made $19.6M in 2026. Her WNBA salary?','Caitlin Clark made nineteen point six million in twenty twenty-six. Her WNBA salary?',dict(text='CLARK',color=GOLD,label='$19.6M total in 2026')),
  ('<i>$528,846</i>, up from $78,066 thanks to the new CBA.','Five hundred twenty-eight thousand, up from seventy-eight thousand, thanks to the new deal.',dict(text='$528,846',color=BL,label='2026 WNBA salary')),
  ('That\'s <b>2.7%</b> of what she made.','That is two point seven percent of what she made.',dict(text='2.7%',color=GOLD,label='salary ÷ total')),
  (f'The other <b>97%</b>? Endorsements and deals. {END}',f'The other ninety-seven percent? Endorsements and deals. {END} So,',dict(text='97% OFF-COURT',color=R,label='sponsors > salary'))],
  'Clark 2026 salary $528,846 (Spotrac, new WNBA CBA); 2025 salary $78,066 (ESPN); ~$19.6M total 2026 (Sports Illustrated). '+AVG),
 ('bsm69_pd_soto_per_game','famous',[
  ('<b>Juan Soto</b> gets paid how much <i>per game</i>?','Juan Soto gets paid how much per game?',dict(text='SOTO',color=GOLD,label='15 years, $765M')),
  ('That\'s <i>$51 million</i> a year, no deferrals. Divide by 162.','That is fifty-one million a year, no deferrals. Divide by one sixty-two.',dict(text='$51M ÷ 162',color=BL,label='contract average per year')),
  ('About <b>$314,800</b> every game.','About three hundred fourteen thousand eight hundred, every game.',dict(text='$314,800',color=GOLD,label='per regular-season game')),
  (f'One game = <b>7.6 years</b> of a $20/hr job. {END}',f'One game is seven point six years of a twenty dollar an hour job. {END} So,',dict(text='7.6 YEARS',color=R,label='$314,800 ÷ $41,600'))],
  'Soto 15 yr / $765M with the Mets, $51M average, no deferred money (MLB.com, ESPN). Contract average ÷ 162 games. '+AVG),
]
if __name__=='__main__':
    for i,(n,hook,items,foot) in enumerate(S):
        mk(n, 11+i, 'black-gold', hook, items, foot, i+2)
