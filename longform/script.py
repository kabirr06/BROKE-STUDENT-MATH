import json, sys
from data import A, TOP1, yrs
def tm(m):
    mins = round(TOP1/(m*1e6/8760)*60); d, rem = divmod(mins, 1440); h, mi = divmod(rem, 60)
    return (f"{d}d {h}h" if d else f"{h}h {mi}m"), d, h, mi
def say_t(d,h,mi):
    w=lambda n,u: f"{n} {u}{'' if n==1 else 's'}"
    if d: return f"{w(d,'day')}, {w(h,'hour')}" if h else f"exactly {w(d,'day')}"
    return f"{w(h,'hour')}, {w(mi,'minute')}"
def money(m):  # spoken
    if m>=100 and m==int(m): return f"{int(m)} million dollars"
    return (f"{m:g} million dollars").replace('.', ' point ')
SPLIT = {  # extra spoken fact where Forbes published the on/off split
 'Shohei Ohtani': "Only two point six million of that came from baseball. The rest? Sponsors.",
 'LeBron James': "Eighty-five million of it came off the court.",
 'Lionel Messi': "Exactly half from soccer, half from sponsors.",
 'Cristiano Ronaldo': "Two hundred thirty-five million of it from his club alone.",
 'Rory McIlroy': "Fifty million of it from sponsors, more than his golf winnings.",
 'Lamar Jackson': "Almost all from football. Just two million from sponsors.",
 'Karim Benzema': "One hundred million of it from his club in Saudi Arabia.",
 'Jon Rahm': "Ninety-seven million of it came from playing golf.",
}
Q=['Time to earn a top one percent salary?','How long to make that six seventy-five?','A full year of top one percent pay?','And the top one percent salary?']
L=[]  # (kind, data, spoken)
L.append(('title',{}, "A top one percent earner in America makes about six hundred seventy-five thousand dollars a year. | Every athlete on this list makes that... in under four days."))
L.append(('bench',{}, "Here's the benchmark. | The IRS says you need six hundred seventy-five thousand, six hundred and two dollars to be in America's top one percent."))
L.append(('bench2',{}, "That's more than most people will earn in ten years. | Now watch how fast these athletes make it."))
L.append(('method',{}, "So for each of the twenty-five highest-paid athletes of 2026, I worked out how long it takes them to earn that... | counting every hour of the year. Even while they sleep."))
L.append(('method2',{}, "Numbers are Forbes estimates, before tax and agent fees. | Let's start at number twenty-five."))
for r,n,s,m,on,off in sorted(A, reverse=True):
    lab,d,h,mi = tm(m); y=round(yrs(m))
    L.append(('card',dict(r=r,n=n,s=s,m=m,on=on,off=off), f"Number {r}. | {n}, {s.lower().replace('nfl','football').replace('f1','Formula One')}. | {money(m)}."))
    extra = SPLIT.get(n, '')
    tail = f"A top one-percenter would need {y} years to earn what {n.split()[-1] if n!='Canelo Álvarez' else 'Canelo'} made in one." 
    if r in (10,1): tail = f"A top one-percenter would need {y} years to match his year. | Let that sink in."
    L.append(('time',dict(r=r,n=n,lab=lab,y=y,m=m), (extra+' | ' if extra else '')+Q[r%4]+f" | {say_t(d,h,mi)}. | "+tail))
    if r==11: L.append(('check',{}, "Quick check. | Every single athlete left on this list makes at least one hundred million dollars a year."))
L.append(('recap',{}, "So, Ronaldo earns a top one percent salary in about twenty hours. | Number twenty-five takes three and a half days."))
L.append(('outro',{}, "Every single one of them earns a top one percent salary in less than four days. | Most top earners need a whole year."))
L.append(('cta',{}, "If this broke your brain a little, subscribe. | I break down famous paychecks every day. | Comment who I should do next."))
json.dump(dict(name='lf01_top25_athletes_top1pct',voice='am_adam',speed=1.05,gap=.45,pause=.55,stop=.42,lines=[x[2] for x in L]),open('../voice/lf01_top25_athletes_top1pct.json','w'),indent=1)
json.dump([dict(kind=k,data=d) for k,d,_ in L],open('segments.json','w'),indent=1)
print(len(L),'lines,', sum(len(x[2].split()) for x in L),'words')
for x in L[:9]: print('-',x[2])
