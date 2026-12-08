"""Every number shown on screen is computed here from sourced inputs. Run: python3 tools/facts.py"""
import json, math
SRC = {
 'fed_cc': ('Federal Reserve G.19, credit card rate for accounts assessed interest, 2026 Q3: 22.36%', 'https://www.federalreserve.gov/releases/g19/HIST/cc_hist_tc_levels.html'),
 'irs26': ('IRS, tax year 2026 inflation adjustments (single brackets, $16,100 standard deduction)', 'https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-including-amendments-from-the-one-big-beautiful-bill'),
 'ssa_fica': ('SSA, FICA employee rates: 6.2% Social Security + 1.45% Medicare', 'https://www.ssa.gov/oact/cola/cbb.html'),
 'fsa26': ('Federal Student Aid, Direct Loan rates for loans first disbursed Jul 1 2026 to Jun 30 2027: undergrad 6.52%', 'https://fsapartners.ed.gov/knowledge-center/library/electronic-announcements/2026-06-04/interest-rates-federal-direct-loans-first-disbursed-between-july-1-2026-and-june-30-2027'),
 'cc_min': ('CFPB-reported common minimum payment: 1% of balance + interest, $25 floor (varies by card)', 'https://www.nerdwallet.com/credit-cards/learn/credit-card-issuer-minimum-payment'),
 'netflix': ('Netflix US Standard plan $19.99/mo (March 2026 price)', 'https://www.cbsnews.com/news/netflix-price-increase-2026-subscription-fees'),
 'cpi': ('BLS CPI-U, U.S. city average: July 2009 = 215.351, October 2026 = 337.511', 'https://www.bls.gov/news.release/cpi.nr0.htm'),
 'dol_mw': ('U.S. Department of Labor: federal minimum wage $7.25 since July 24, 2009', 'https://www.dol.gov/agencies/whd/minimum-wage/history/chart'),
 'od': ('Typical big-bank overdraft fee about $35 (CFPB figure, reported by Motley Fool Money 2026); some banks charge up to 3 per day', 'https://www.fool.com/money/research/overdraft-fee-statistics'),
 'hud30': ('HUD: households paying more than 30% of income for housing are cost burdened', 'https://www.huduser.gov/portal/node/5796'),
 'cb_books': ('College Board Trends in College Pricing 2025: books and supplies average $1,570/yr at public two-year colleges (2025-26)', 'https://www.ccdaily.com/2025/11/community-college-sticker-price-up-2-7/'),
 'fed_car': ('Federal Reserve G.19: 60-month new car loan rate at commercial banks, 2026 Q3: 7.54%', 'https://www.federalreserve.gov/releases/g19/HIST/cc_hist_tc_levels.html'),
 'fsa_sub': ('Federal Student Aid: subsidized loans are not charged interest in school or during the 6-month grace period; unsubsidized loans are', 'https://studentaid.gov/articles/subsidized-vs-unsubsidized-loans/'),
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
# ---- batch 2 ----
r = 337.511/215.351
F['mw'] = dict(wage=7.25, ratio=round(r, 4), needed=round(7.25*r, 2), buys=round(7.25/r, 2), lost_pct=round((1-1/r)*100))
F['w52'] = dict(total=sum(range(1, 53)), last=52, avg=round(sum(range(1,53))/52, 2))
F['od'] = dict(coffee=5, fee=35, total=40, pct=700, three=3*35, three_items=15)
gm = 41600/12; F['rent'] = dict(month_gross=round(gm, 2), max30=round(gm*.3), takehome=round(35605.6/12, 2), pct_takehome=round(gm*.3/(35605.6/12)*100))
def fv(pm, yrs, rate=.07):
    i = rate/12; n = yrs*12; return pm*((1+i)**n-1)/i
a18, a28 = fv(50, 47), fv(50, 37)
F['early'] = dict(pm=50, rate=7, at18=round(a18), at28=round(a28), put18=50*12*47, put28=50*12*37, diff=round(a18-a28), extra_put=50*12*10)
F['books'] = dict(year=1570, hrs15=round(1570/15), hrs_mw=round(1570/7.25), two=3140)
# ---- batch 3 (seamless loops) ----
F['hourly'] = dict(wage=25, quick=50000, exact=25*2080, hours=2080)
import math as _m
mo = _m.log(2)/_m.log(1+.2236/12)
F['double'] = dict(apr=22.36, rule72=round(72/22.36, 1), exact_years=round(mo/12, 1), start=1000, x2=2000, x4=4000, x4_years=round(2*mo/12, 1))
P_, i_, n_ = 30000, .0754/12, 60; pay = P_*i_/(1-(1+i_)**-n_)
F['car'] = dict(P=P_, rate=7.54, pay=round(pay, 2), total=round(pay*n_), interest=round(pay*n_-P_))
F['lunch'] = dict(out=15, home=5, week=75, weeks=50, year=3750, home_year=1250, diff=2500)
F['inschool'] = dict(P=5500, rate=6.52, years=4.5, interest=round(5500*.0652*4.5, 2))
keep = 1-.12-.0765
F['earn'] = dict(spend=100, keep_c=round(keep*100), earn=round(100/keep, 2))
json.dump(dict(facts=F, sources=SRC), open('specs/facts.json', 'w'), indent=1)
for k, v in list(F.items())[-6:]: print(k, {kk: vv for kk, vv in v.items() if not kk.startswith('hist')})
