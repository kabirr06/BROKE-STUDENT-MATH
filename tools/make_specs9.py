"""Batch 9: 'Real Money' series. Six lines each, with a like/subscribe line placed just before the payoff."""
import json
TH = {'blue': dict(acc='#5aa9ff', bg1='#0b1426', bg2='#102544', grid='#1a3156'),
      'gold': dict(acc='#ffcf4a', bg1='#14130c', bg2='#2a2410', grid='#3a3218')}
B = lambda a, b, h, size=56, hit=False: dict(a=a, b=b, html=h, size=size, hit=hit)
G, R, Y, BL = '#3ddc97', '#ff6b6b', '#ffcf4a', '#5aa9ff'
T = [0, 3.4, 6.8, 10.2, 13.6, 17.0, 20.8]
def beats(*hs):
    return [B(T[i], T[i + 1] - .2, h[0], h[1], h[2] if len(h) > 2 else False) for i, h in enumerate(hs)]
def st(i, **k):
    k['at'] = T[i]; return k
S = []
S.append(dict(name='bsm37_curry_take_home', theme=TH['gold'], tag='REAL MONEY #1', bpm=100, chords=[[57, 60, 64], [55, 59, 62]],
  loop=dict(kind='gears', turns=2, bg='#14130c', cols=['#ffcf4a', '#5aa9ff', '#3ddc97', '#ff6b6b']),
  states=[st(0, text='$59.6M', color=Y, label="Steph Curry's 2025-26 salary"),
          st(1, text='−$22.0M', color=R, label='federal income tax (37% top bracket)'),
          st(2, text='−$7.9M', color=R, label='California income tax (~13.3%)'),
          st(3, text='SUBSCRIBE', color=Y, label='the real number is next'),
          st(4, text='−$3.2M', color=R, label='Medicare + agent fee (3%)'),
          st(5, text='$26.5M', color=G, label='estimated take-home: about 44%')],
  beats=beats(('Steph Curry makes <i>$59.6 million</i> this season. How much does he keep?', 50),
              ('Federal income tax takes about <u>$22 million</u>.', 56, True),
              ('California takes about <u>$7.9 million</u> more.', 56),
              ('Before the final number: <b>like and subscribe</b> for more real-money math.', 50),
              ('Medicare and a 3% agent fee: about <u>$3.2 million</u>.', 54),
              ('What he keeps: about <b>$26.5 million</b>. Less than half. Because...', 52, True)),
  foot='2025-26 salary $59.6M. Estimate: 2026 federal brackets (IRS), FICA (SSA), CA top rate 13.3%, assumed 3% agent fee; ignores jock tax, escrow, deductions. Not tax advice.',
  voice=['energetic', 'sports'], lines=["Steph Curry makes fifty-nine point six million dollars this season. How much does he actually keep?",
         "Federal income tax takes about twenty-two million.",
         "California takes about seven point nine million more.",
         "Before the final number, hit like and subscribe for more real-money math.",
         "Medicare, plus a three percent agent fee, is about three point two million.",
         "What he keeps? About twenty-six and a half million. Less than half. Because when"]))
S.append(dict(name='bsm38_borrow_not_sell', theme=TH['blue'], tag='REAL MONEY #2', bpm=94, chords=[[55, 59, 62], [52, 55, 59]],
  loop=dict(kind='pendulum', bg='#0b1426', hue=215, k=7),
  states=[st(0, text='$12.5B', color=BL, label='margin loan lined up for the Twitter deal, 2022'),
          st(1, text='$62.5B', color=Y, label='Tesla stock pledged as collateral'),
          st(2, text='SELL = TAX', color=R, label='stock gains are taxed when you sell'),
          st(3, text='SUBSCRIBE', color=Y, label='the trick is next'),
          st(4, text='$2.38M vs $0', color=G, label='tax on $10M: sell it vs borrow against it'),
          st(5, text='BORROW', color=G, label="a loan isn't income, so no income tax on it")],
  beats=beats(('In 2022, Elon Musk lined up a <b>$12.5 billion</b> loan to help buy Twitter.', 50),
              ('The collateral? <i>$62.5 billion</i> of his Tesla stock.', 56, True),
              ('Why borrow instead of sell? Selling stock <u>triggers tax</u>.', 54),
              ('Hit <b>like and subscribe</b>, because next is how the rich pay less.', 52),
              ('Sell $10M of stock bought for almost nothing: about <u>$2.38M</u> tax. Borrow it: <b>$0</b> tax.', 46, True),
              ('Musk later dropped that loan and sold stock instead. But that\'s why billionaires borrow. So...', 46)),
  foot='Margin loan per Twitter SEC filings (Apr–May 2022; later terminated). 23.8% = 20% top long-term rate + 3.8% NIIT. Loans charge interest and can be called. Not tax advice.',
  voice=['calm', 'documentary'], lines=["In twenty twenty-two, Elon Musk lined up a twelve and a half billion dollar loan to help buy Twitter.",
         "The collateral? Sixty-two and a half billion dollars of his Tesla stock.",
         "Why borrow instead of selling? Because selling stock triggers tax.",
         "Hit like and subscribe, because next is how the richest people pay less.",
         "Sell ten million of stock you bought for almost nothing, and that's about two point four million in federal tax. Borrow against it instead? Zero tax, just interest.",
         "Musk later dropped that loan and sold stock instead. But that's the reason billionaires borrow. So,"]))
for sp in S:
    sp.update(scene='splitnum', layout='split', seamless=True, duration=21)
    lines, tone = sp.pop('lines'), sp.pop('voice'); assert len(lines) == len(sp['beats']), sp['name']
    json.dump(sp, open(f"specs/{sp['name']}.json", 'w'), indent=1)
    json.dump(dict(name=sp['name'], voice='auto', tone=tone, speed=1.06, gap=.42, lines=lines), open(f"voice/{sp['name']}.json", 'w'), indent=1)
    print(sp['name'])
