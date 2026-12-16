"""Batch 15 (Dec 16): breakout ideas. New look: receipt printout (bottom half) instead of the coin jar,
new synthesized music styles per Short, deliberate pauses ("|") in narration, single CTA at the end."""
import json
G, R, Y, BL, GOLD, OR, PK = '#3ddc97', '#ff6b6b', '#ffd60a', '#5aa9ff', '#f5c542', '#ff8c1a', '#ff7eb6'
THEMES = {
 'mint':   dict(acc='#3ddc97', bg1='#06140e', bg2='#0d2419', grid='#14331f'),
 'coffee': dict(acc='#f2b46b', bg1='#160f0a', bg2='#2a1c12', grid='#3a281a'),
 'red':    dict(acc='#ff5a5f', bg1='#14080a', bg2='#2a1016', grid='#3a1820'),
 'sky':    dict(acc='#5ac8ff', bg1='#07111f', bg2='#0e2140', grid='#16305a'),
 'gold':   dict(acc='#ffd60a', bg1='#0f0d05', bg2='#221d0b', grid='#332b10'),
}
TONES = {'mint': ['casual', 'relatable'], 'coffee': ['deep', 'dramatic'], 'red': ['energetic', 'punchy'],
         'sky': ['clear', 'explainer'], 'gold': ['warm', 'story']}

def mk(name, tag, th, music, bpm, hook, items, receipt, stamp, foot):
    T = [round(k * 3.8, 2) for k in range(len(items) + 1)]
    beats = [dict(a=T[k], b=T[k + 1] - .2, html=h, size=60, hit=k in (0, len(items) - 2)) for k, (h, _, _) in enumerate(items)]
    states = [dict(st, at=T[k]) for k, (_, _, st) in enumerate(items)]
    t = THEMES[th]
    loop = dict(kind='receipt', bg=t['bg1'], acc=t['acc'], title=receipt[0], items=receipt[1], stamp=stamp)
    sp = dict(name=name, theme=t, tag=tag, bpm=bpm, music=music, chords=[[57, 60, 64], [55, 59, 62]], loop=loop,
              states=states, beats=beats, foot=foot, scene='splitnum', layout='split', seamless=True,
              duration=T[-1], hook=hook, palette=th, beatsTop=560, beatsH=320)
    json.dump(sp, open(f'specs/{name}.json', 'w'), indent=1)
    import os
    if not os.path.exists(f'voice/{name}.json'): json.dump(dict(name=name, voice='am_adam', tone=TONES[th], speed=1.08, gap=.34, pause=.36,
                   lines=[s for _, s, _ in items]), open(f'voice/{name}.json', 'w'), indent=1)
    print(name)

S = [
 ('bsm82_spotify_wrapped_pay', 'WRAPPED, DECODED', 'mint', 'lofi', 84,
  'What your Spotify Wrapped actually paid your top artist', [
  ('You played your top artist <b>1,000 times</b>. What did they get paid?',
   'You played your top artist a thousand times this year. | So... what did they actually get paid?',
   dict(text='1,000 PLAYS', color=G, label='your Wrapped, decoded')),
  ('Spotify has no flat rate. Estimates: <i>$0.003–$0.005</i> per stream.',
   "Spotify doesn't pay a flat rate. | Most estimates? Three to five tenths of a cent, per stream.",
   dict(text='$0.003–$0.005', color=BL, label='per stream (estimate)')),
  ('So your 1,000 plays paid about <b>$3 to $5</b>. Total.',
   'So your thousand plays paid about... | three to five dollars. Total.',
   dict(text='$3–$5', color=Y, label='for 1,000 plays')),
  ('<b>Bad Bunny</b>: 19.5 billion streams in 2026. No. 1 in the world.',
   'Now, Bad Bunny. | Over nineteen and a half billion streams this year. Number one in the world.',
   dict(text='19.5B', color=G, label='streams in 2026')),
  ('That\'s roughly <b>$58M–$98M</b>, split between label, writers and him.',
   "That's roughly fifty-eight to ninety-eight million dollars... | split between his label, the songwriters, and him.",
   dict(text='$58M–$98M', color=Y, label='paid to rights holders')),
  ('Comment your top artist + play count. <b>I\'ll do the math.</b>',
   "Comment your top artist and your play count. | I'll do the math. And subscribe.",
   dict(text='YOUR #1?', color=G, label='comment it'))],
  ('WRAPPED RECEIPT', [[0, 'YOUR TOP ARTIST', '1,000 PLAYS'], [1, 'RATE / STREAM', '$0.003-0.005'],
                       [2, 'YOU PAID THEM', '$3-$5'], [3, 'BAD BUNNY 2026', '19.5B PLAYS'],
                       [4, 'TOTAL PAYOUT', '$58M-$98M']]),
  dict(k=2, text='$3–$5'),
  'Streams: Spotify Wrapped 2026 (Bad Bunny 19.5B+, via Music Business Worldwide). Per-stream $0.003–$0.005 is an estimate (RouteNote); Spotify pays rights holders, not per stream. Not affiliated with Spotify or any artist.'),

 ('bsm83_starbucks_ceo_vs_barista', 'CEO vs WORKER', 'coffee', 'cafe', 92,
  "Starbucks' CEO earns a barista's year before 10:10am Monday", [
  ('Starbucks\' CEO earns a barista\'s <b>whole year</b> of pay... before <u>10:10 a.m.</u> Monday.',
   "Starbucks' CEO earns a barista's whole year of pay... | before ten-ten, on Monday morning.",
   dict(text='10:10 AM', color=OR, label='Monday')),
  ('CEO Brian Niccol, 2025: <b>$30,992,773</b>. From Starbucks\' own filing.',
   "C.E.O. Brian Niccol's 2025 pay: almost thirty-one million dollars. | That's from Starbucks' own filing.",
   dict(num=30992773, fmt='money', color=OR, label='total pay, fiscal 2025', dur=1.2)),
  ('Their median worker, a part-time barista: <i>$17,279</i>.',
   'Their median employee, a part-time barista, made... | seventeen thousand, two hundred seventy-nine dollars.',
   dict(num=17279, fmt='money', color=BL, label='median employee, fiscal 2025', dur=1.0)),
  ('At 40 hours a week, he makes <b>$14,900 an hour</b>.',
   "At forty hours a week, he makes fourteen thousand, nine hundred dollars... | an hour.",
   dict(num=14900, fmt='money', suffix='/hr', color=OR, label='÷ 2,080 hours', dur=1.0)),
  ('So a barista\'s year takes him <b>70 minutes</b>. In at 9, done by <u>10:10</u>.',
   "So a barista's entire year takes him about seventy minutes. | Clock in at nine. | Done by ten-ten.",
   dict(text='70 MIN', color=R, label='$17,279 ÷ $14,900/hr')),
  ('That\'s <b>1,794×</b> more. Comment which company I check next.',
   "That's one thousand, seven hundred ninety-four times more. | Comment which company I should check next.",
   dict(text='1,794×', color=OR, label='CEO pay ÷ median worker'))],
  ('PAY STUB, FY2025', [[1, 'CEO TOTAL PAY', '$30,992,773'], [2, 'MEDIAN BARISTA', '$17,279'],
                        [3, 'CEO PER HOUR', '$14,900'], [4, 'BARISTA YEAR =', '70 MIN'],
                        [5, 'RATIO', '1,794 : 1']]),
  dict(k=4, text='70 MIN'),
  'Starbucks FY2026 proxy statement (SEC DEF 14A): CEO total compensation $30,992,773 (incl. stock awards); median employee, a US part-time barista, $17,279. Hourly assumes 2,080 h/yr. Not affiliated with Starbucks.'),

 ('bsm84_mrbeast_vs_ronaldo', 'PAYCHECK DECODED', 'red', 'trap', 140,
  'MrBeast now earns exactly as much as Cristiano Ronaldo', [
  ('A YouTuber now earns <b>exactly</b> as much as <i>Cristiano Ronaldo</i>.',
   'A YouTuber now earns... | exactly as much as Cristiano Ronaldo.',
   dict(text='= RONALDO', color=R, label='not a typo')),
  ('<b>MrBeast</b>: $300 million. No. 1 on Forbes\' 2026 creator list.',
   "MrBeast: three hundred million dollars. | Number one on Forbes' 2026 creator list.",
   dict(text='$300M', color=R, label='MrBeast, Forbes 2026')),
  ('<i>Ronaldo</i>: $300 million. The world\'s highest-paid athlete.',
   "Ronaldo? | Also three hundred million. The world's highest-paid athlete.",
   dict(text='$300M', color=GOLD, label='Ronaldo, Forbes 2026')),
  ('That\'s <b>$9.51 every second</b>. For both of them.',
   "That's nine dollars and fifty-one cents... | every second. For both of them.",
   dict(num=9.51, fmt='cents', suffix='/sec', color=Y, label='$300M ÷ 31.5M seconds', dur=1.0)),
  ('An hour of US minimum wage ($7.25)? They earn it in <u>under 1 second</u>.',
   'A full hour at the federal minimum wage? | They make that in under one second.',
   dict(text='0.76 SEC', color=R, label='$7.25 ÷ $9.51/sec')),
  ('Who earns more next year? <b>Comment your pick.</b>',
   'So who earns more next year... | the YouTuber, or the footballer? Comment your pick.',
   dict(text='WHO WINS?', color=Y, label='comment your pick'))],
  ('FORBES 2026', [[1, 'MRBEAST', '$300,000,000'], [2, 'RONALDO', '$300,000,000'],
                   [3, 'PER SECOND', '$9.51 EACH'], [4, '1 HR MIN WAGE', '0.76 SEC']]),
  dict(k=2, text='TIE'),
  'Forbes Top Creators 2026 (MrBeast $300M, Mar 2025–Mar 2026) and Forbes Highest-Paid Athletes 2026 (Ronaldo $300M, May 2025–May 2026). Pre-tax estimates. Federal minimum wage $7.25. Not affiliated with either.'),

 ('bsm85_guess_salary_air_traffic', 'GUESS THE SALARY #1', 'sky', 'marimba', 112,
  'Guess the salary: air traffic controller', [
  ('<b>Pause and guess.</b> What does an air traffic controller make?',
   'Pause the video, | and guess. | What does an air traffic controller make?',
   dict(text='$ ? ? ?', color=BL, label='pause & guess')),
  ('Hint: the usual entry-level education is an <i>associate\'s degree</i>.',
   "Here's a hint. | The typical entry-level education is an associate's degree.",
   dict(text='2-YEAR DEGREE', color=Y, label='typical entry-level education')),
  ('Median pay: <b>$148,080</b> a year.',
   'The median pay? | One hundred forty-eight thousand, eighty dollars a year.',
   dict(num=148080, fmt='money', color=BL, label='median, May 2025', dur=1.2)),
  ('That\'s <b>$71.19 an hour</b>. Nearly 3× the typical US worker.',
   "That's seventy-one dollars an hour. | Nearly three times the typical US worker.",
   dict(num=71.19, fmt='cents', suffix='/hr', color=G, label='all workers: $50,980/yr', dur=1.0)),
  ('The top 10% make <u>over $215,610</u>.',
   'And the top ten percent? | Over two hundred fifteen thousand.',
   dict(text='$215K+', color=Y, label='top 10%')),
  ('How close was your guess? <b>Comment it.</b>',
   'How close was your guess? | Comment it, and subscribe for round two.',
   dict(text='YOUR GUESS?', color=BL, label='comment it'))],
  ('JOB #1: ATC', [[1, 'EDUCATION', "ASSOCIATE'S"], [2, 'MEDIAN PAY', '$148,080'],
                   [3, 'PER HOUR', '$71.19'], [4, 'TOP 10%', '$215,610+']]),
  dict(k=2, text='$148K'),
  'US Bureau of Labor Statistics, Occupational Outlook Handbook: air traffic controllers, May 2025 median $148,080 ($71.19/hr), top 10% above $215,610; median for all workers $50,980 (BLS Career Outlook 2026). Requires FAA academy training.'),

 ('bsm86_jan1_minimum_wage_raise', 'JAN 1 PAY RAISE', 'gold', 'marimba', 120,
  '16 states give you a raise on January 1', [
  ('On <b>January 1</b>, 16 states raise their minimum wage.',
   'On January first, | sixteen states raise their minimum wage.',
   dict(text='16 STATES', color=Y, label='Jan 1, 2027')),
  ('That\'s about <b>6.6 million</b> workers getting paid more.',
   "That's about six point six million workers... | getting paid more.",
   dict(text='6.6M', color=G, label='workers affected (EPI)')),
  ('Biggest jump: <i>Michigan</i>, up $1.27 to <b>$15 an hour</b>.',
   'The biggest jump? | Michigan. Up a dollar twenty-seven, to fifteen dollars an hour.',
   dict(num=15, fmt='cents', suffix='/hr', color=Y, label='Michigan, +$1.27', dur=1.0)),
  ('Full time, that\'s about <b>$2,640 more</b> a year.',
   "For a full-time worker, that's about two thousand, six hundred forty dollars more... | a year.",
   dict(num=2640, fmt='money', prefix='+', color=G, label='$1.27 × 2,080 hours', dur=1.0)),
  ('California: $17.40. Connecticut: $17.48. Federal: <u>still $7.25</u>.',
   'California goes to seventeen forty. Connecticut, seventeen forty-eight. | The federal minimum? | Still seven twenty-five.',
   dict(text='$7.25', color=R, label='federal minimum, unchanged')),
  ('Is your state on the list? <b>Comment it.</b>',
   "Is your state on the list? | Comment it, and I'll do your math.",
   dict(text='YOUR STATE?', color=Y, label='comment it'))],
  ('NEW YEAR RAISE', [[2, 'MICHIGAN', '$15.00/HR'], [3, 'PER YEAR', '+$2,640'],
                      [4, 'CALIFORNIA', '$17.40/HR'], [4, 'CONNECTICUT', '$17.48/HR'], [4, 'FEDERAL', '$7.25/HR']]),
  dict(k=4, text='+$1.27'),
  'Economic Policy Institute (16 states, 6.6M workers, Jan 1 2027); HR Morning (Michigan +$1.27 to $15); Newsweek (California $17.40, Connecticut $17.48). Full time = 2,080 h. Not legal or financial advice.'),
]
for s in S: mk(*s)
