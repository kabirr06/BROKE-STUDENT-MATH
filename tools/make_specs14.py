"""Batch 14: hero famous paychecks rebuilt with CTA at end (Ohtani, Clark, Soto)."""
import sys; sys.path.insert(0,'tools')
from make_specs13 import mk, end, G, R, Y, BL, GOLD
NA='Not affiliated with any player, team or league. Before tax and fees. Not financial advice.'
S=[
 ('bsm79_pd_ohtani_2m','famous',[
  ('<b>Shohei Ohtani</b> signed for $700 million… and gets <i>$2M a year</i>.','Shohei Ohtani signed for seven hundred million dollars. And gets two million a year.',dict(text='OHTANI',color=GOLD,label='10 years, $700M')),
  ('He deferred <i>$68M a year</i>, paid 2034 to 2043, no interest.','He deferred sixty-eight million a year, paid from twenty thirty-four to twenty forty-three, with no interest.',dict(text='$68M LATER',color=BL,label='97% deferred')),
  ('So today the Dodgers pay him <b>$2M</b> a year.','So today, the Dodgers pay him two million a year.',dict(text='$2M/YR',color=GOLD,label='2024–2033 salary')),
  ('Still = <b>48 years</b> of a $20/hr job. Every year.','Still forty-eight years of a twenty dollar an hour job. Every year.',dict(text='48 YEARS',color=R,label='$2M ÷ $41,600')),
  end('Would you wait?')],
  'Ohtani 10 yr / $700M; $68M of $70M per year deferred, paid 2034-2043 without interest (MLB.com). '+NA),
 ('bsm80_pd_clark_salary_share','famous',[
  ('<b>Caitlin Clark</b> made $19.6M in 2026. Her WNBA salary?','Caitlin Clark made nineteen point six million in twenty twenty-six. Her WNBA salary?',dict(text='CLARK',color=GOLD,label='$19.6M total in 2026')),
  ('<i>$528,846</i>, up from $78,066 thanks to the new CBA.','Five hundred twenty-eight thousand, up from seventy-eight thousand, thanks to the new deal.',dict(text='$528,846',color=BL,label='2026 WNBA salary')),
  ('That\'s <b>2.7%</b> of what she made.','That is two point seven percent of what she made.',dict(text='2.7%',color=GOLD,label='salary ÷ total')),
  ('The other <b>97%</b>? Endorsements and deals.','The other ninety-seven percent? Endorsements and deals.',dict(text='97% OFF-COURT',color=R,label='sponsors > salary')),
  end('Fair?')],
  'Clark 2026 salary $528,846 (Spotrac, new WNBA CBA); 2025 salary $78,066 (ESPN); ~$19.6M total 2026 (Sports Illustrated). '+NA),
 ('bsm81_pd_soto_per_game','famous',[
  ('<b>Juan Soto</b> gets paid how much <i>per game</i>?','Juan Soto gets paid how much per game?',dict(text='SOTO',color=GOLD,label='15 years, $765M')),
  ('<i>$51 million</i> a year, no deferrals. Divide by 162.','Fifty-one million a year, no deferrals. Divide by one sixty-two.',dict(text='$51M ÷ 162',color=BL,label='contract average per year')),
  ('About <b>$314,800</b> every game.','About three hundred fourteen thousand eight hundred, every game.',dict(text='$314,800',color=GOLD,label='per regular-season game')),
  ('One game = <b>7.6 years</b> of a $20/hr job.','One game is seven point six years of a twenty dollar an hour job.',dict(text='7.6 YEARS',color=R,label='$314,800 ÷ $41,600')),
  end('Worth it?')],
  'Soto 15 yr / $765M with the Mets, $51M average, no deferred money (MLB.com, ESPN). Contract average ÷ 162 games. '+NA),
]
if __name__=='__main__':
    for i,(n,hook,items,foot) in enumerate(S): mk(n,25+i,'black-gold',hook,items,foot,i+5)
