import json
from ceo_data import C, TOP1, hrs
def parts(v):
    s = round(hrs(v) * 3600); d, r = divmod(s, 86400); h, r = divmod(r, 3600); m, sec = divmod(r, 60); return d, h, m, sec
def say_t(v):
    d, h, m, s = parts(v); w = lambda n, u: f"{n} {u}{'' if n == 1 else 's'}"
    if d: return f"{w(d,'day')}, {w(h,'hour')}" if h else f"exactly {w(d,'day')}"
    if h: return f"{w(h,'hour')}, {w(m,'minute')}"
    return f"{w(m,'minute')}, {w(s,'second')}"
def money(v):
    m = round(v / 1e6, 1)
    return (f"{int(m)} million dollars" if m == int(m) else f"{m} million dollars").replace('.', ' point ')
EXTRA = {
 1: "That's a stock award he only collects if Tesla hits enormous targets. And he takes no salary at all.",
 13: "That's the biggest pay package ever for a woman in the AP's CEO survey.",
 20: "Yes, the boss of Apple only just makes the top twenty.",
}
Q = ['Time to earn a top one percent salary?', 'How long to make that six seventy-five?', 'A full year of top one percent pay?', 'And the top one percent salary?']
L = []
L.append(('title', {}, "A top one percent earner in America makes about six hundred seventy-five thousand dollars a year. | The highest-paid CEO in America would make that... in under three minutes."))
L.append(('bench', {}, "Here's the benchmark. | The IRS says you need six hundred seventy-five thousand, six hundred and two dollars to be in America's top one percent."))
L.append(('bench2', {}, "The typical worker at an S and P five hundred company makes about ninety thousand. | So that's seven and a half years of their pay. | Now watch how fast these CEOs make it."))
L.append(('method', {}, "For each of the twenty-five highest-paid CEOs in America, I took their total pay for 2025 and worked out how long it takes to earn that... | counting every hour of the year. Even while they sleep."))
L.append(('method2', {}, "Most of this pay is stock, valued on the day it was granted. | Let's start at number twenty-five."))
for r, n, co, tk, v in sorted(C, reverse=True):
    big = "a stock award valued at one hundred thirty-two billion dollars" if r == 1 else money(v)
    L.append(('card', dict(r=r), f"Number {r}. | {n}, {co}. | {big}."))
    y = round(v / TOP1)
    tail = f"A top one-percenter would need {y:,} years to earn what {n.split()[-1]} made in one.".replace(',', ' ') if y < 1000 else "A top one-percenter would need over a thousand years to match it."
    if r == 1: tail = "A top one-percenter would need almost two hundred thousand years to match it. | Let that sink in."
    ex = EXTRA.get(r, '')
    L.append(('time', dict(r=r), (ex + ' | ' if ex else '') + Q[r % 4] + f" | {say_t(v)}. | " + tail))
    if r == 11: L.append(('check', {}, "Quick check. | Every CEO left on this list made close to a hundred million dollars or more."))
L.append(('recap', {}, "So, Elon Musk earns a top one percent salary in under three minutes. | Number twenty-five takes three and a half days."))
L.append(('outro', {}, "All twenty-five do it in under four days. | Most top earners need a whole year."))
L.append(('cta', {}, "If this broke your brain a little, subscribe. | I break down famous paychecks every day. | Comment who I should do next."))
json.dump(dict(name='lf02_top25_ceos_top1pct', voice='am_adam', speed=1.05, gap=.45, pause=.55, stop=.42, lines=[x[2] for x in L]), open('../voice/lf02_top25_ceos_top1pct.json', 'w'), indent=1)
json.dump([dict(kind=k, data=d) for k, d, _ in L], open('segments_ceo.json', 'w'), indent=1)
print(len(L), 'lines,', sum(len(x[2].split()) for x in L), 'words')
for x in L[5:9] + L[-8:-5]: print('-', x[2])
