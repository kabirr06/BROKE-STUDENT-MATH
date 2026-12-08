"""Every number shown on screen is computed here from sourced inputs. Run: python3 tools/facts.py"""
import json, math
SRC = {
 'fed_cc': ('Federal Reserve G.19, credit card rate for accounts assessed interest, 2026 Q3: 22.36%', 'https://www.federalreserve.gov/releases/g19/HIST/cc_hist_tc_levels.html'),
 'irs26': ('IRS, tax year 2026 inflation adjustments (single brackets, $16,100 standard deduction)', 'https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-including-amendments-from-the-one-big-beautiful-bill'),
 'ssa_fica': ('SSA, FICA employee rates: 6.2% Social Security + 1.45% Medicare', 'https://www.ssa.gov/oact/cola/cbb.html'),
 'fsa26': ('Federal Student Aid, Direct Loan rates for loans first disbursed Jul 1 2026 to Jun 30 2027: undergrad 6.52%', 'https://fsapartners.ed.gov/knowledge-center/library/electronic-announcements/2026-06-04/interest-rates-federal-direct-loans-first-disbursed-between-july-1-2026-and-june-30-2027'),
 'cc_min': ('CFPB-reported common minimum payment: 1% of balance + interest, $25 floor (varies by card)', 'https://www.nerdwallet.com/credit-cards/learn/credit-card-issuer-minimum-payment'),
 'netflix': ('Netflix US Standard plan $19.99/mo (March 2026 price)', 'https://www.cbsnews.com/news/netflix-price-increase-2026-subscription-fees'),
 'spotify': ('Spotify US Premium Individual $12.99/mo (2026 price)', 'https://www.macrumors.com/2026/01/15/spotify-increasing-subscription-prices/'),
}
BR = [(12400, .10), (50400, .12), (105700, .22), (201775, .24), (256225, .32), (640600, .35), (math.inf, .37)]
STD = 16100
def fed_tax(gross):
    ti = max(0, gross - STD); tax = 0; lo = 0
    for hi, r in BR:
        if ti > lo: tax += (min(ti, hi) - lo) * r
        lo = hi
    return tax
fica = lambda g: g * .0765
F = {}
# S1 coffee
F['coffee'] = dict(day=6, week=6*7, year=6*365, ten=6*365*10)
# S2 credit card minimum payments
def cc(bal, apr, fixed=None):
    m = 0; paid_int = 0; hist = [bal]
    while bal > 0.005 and m < 1200:
        i = bal * apr / 12; pay = fixed if fixed else max(25, bal * .01 + i); pay = min(pay, bal + i)
        bal = bal + i - pay; paid_int += i; m += 1; hist.append(max(bal, 0))
    return m, paid_int, hist
m, pi, hist = cc(2000, .2236); m2, pi2, hist2 = cc(2000, .2236, 100)
F['cc'] = dict(bal=2000, apr=22.36, months=m, years=round(m/12, 1), interest=round(pi), first_min=round(max(25, 20 + 2000*.2236/12), 2),
               m100=m2, interest100=round(pi2), hist=[round(h) for h in hist[::3]], hist100=[round(h) for h in hist2[::3]])
# S3 raise myth
a, b = 66000, 67000
ta, tb = fed_tax(a), fed_tax(b)
F['raise'] = dict(a=a, b=b, taxable_a=a-STD, taxable_b=b-STD, line=50400, extra_fed=round(tb-ta), extra_fica=round(fica(b)-fica(a), 2),
                  keep=round(1000 - (tb-ta) - (fica(b)-fica(a)), 2))
# S4 paycheck
g = 20*40*52; ft = fed_tax(g)
F['pay'] = dict(gross=g, fed=round(ft, 2), ss=round(g*.062, 2), med=round(g*.0145, 2), keep=round(g-ft-g*.0765, 2))
F['pay']['keep_week'] = round(F['pay']['keep']/52, 2); F['pay']['keep_hr'] = round(F['pay']['keep']/2080, 2)
# S5 student loan
P, r, n = 25000, .0652/12, 120
M = P*r/(1-(1+r)**-n)
def payoff(P, r, pay):
    k = 0; I = 0
    while P > 0.005: i = P*r; I += i; P = P + i - pay; k += 1
    return k, I
k2, I2 = payoff(25000, r, M+100)
F['loan'] = dict(P=P, rate=6.52, pay=round(M, 2), total=round(M*n), interest=round(M*n-P), m_extra=k2, interest_extra=round(I2), saved=round(M*n-P-I2))
# S6 subscriptions
subs = [19.99, 12.99, 9.99, 9.99]; mo = sum(subs)
F['subs'] = dict(items=subs, month=round(mo, 2), year=round(mo*12, 2), hours=round(mo*12/15, 1))
json.dump(dict(facts=F, sources=SRC), open('specs/facts.json', 'w'), indent=1)
for k, v in F.items(): print(k, {kk: vv for kk, vv in v.items() if not kk.startswith('hist')})
