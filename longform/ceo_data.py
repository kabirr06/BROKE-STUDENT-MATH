# Equilar | New York Times 100 Highest-Paid CEOs (Jun 5 2026): FY2025 total comp, $ (salary+bonus+stock/options at grant-date value+other)
C = [(1,"Elon Musk","Tesla","TSLA",132298849867),(2,"Dylan Field","Figma","FIG",864358634),(3,"Shankh Mitra","Welltower","WELL",821090355),
 (4,"Kasra Nejatian","Opendoor","OPEN",741137105),(5,"RJ Scaringe","Rivian","RIVN",402639080),(6,"Niraj Shah","Wayfair","W",280847068),
 (7,"Hock Tan","Broadcom","AVGO",205278006),(8,"David Zaslav","Warner Bros. Discovery","WBD",165009366),(9,"David Solomon","Goldman Sachs","GS",118891594),
 (10,"Nikesh Arora","Palo Alto Networks","PANW",99736336),(11,"Chris Britt","Chime","CHYM",98935542),(12,"Satya Nadella","Microsoft","MSFT",96496790),
 (13,"Jane Fraser","Citigroup","C",95757800),(14,"Charlie Scharf","Wells Fargo","WFC",94522642),(15,"Lip-Bu Tan","Intel","INTC",92990900),
 (16,"Robin Vince","BNY","BK",83472970),(17,"Mark McClain","SailPoint","SAIL",80100892),(18,"Marc Casper","Thermo Fisher","TMO",79923350),
 (19,"Ajei Gopal","Procore","PCOR",77416665),(20,"Tim Cook","Apple","AAPL",74294811),(21,"Greg Case","Aon","AON",73742639),
 (22,"John Plant","Howmet Aerospace","HWM",70547718),(23,"Mike Lyons","Fiserv","FISV",70341992),(24,"John Wren","Omnicom","OMC",69865846),
 (25,"Michael Arougheti","Ares Management","ARES",68279532)]
SECTOR = {'TSLA':'Cars','RIVN':'Cars','FIG':'Tech','OPEN':'Real estate','WELL':'Real estate','W':'Retail','AVGO':'Chips','INTC':'Chips','WBD':'Media','OMC':'Media','TKO':'Media',
 'GS':'Finance','C':'Finance','WFC':'Finance','BK':'Finance','ARES':'Finance','AON':'Finance','CHYM':'Fintech','FISV':'Fintech','PANW':'Tech','MSFT':'Tech','AAPL':'Tech',
 'SAIL':'Tech','PCOR':'Tech','TMO':'Health','HWM':'Aerospace'}
TOP1 = 675602; WORKER = 89744  # IRS SOI TY2023 top-1% AGI cutoff; AP/Equilar median S&P 500 worker 2025
def hrs(v): return TOP1 / (v / 8760)
def lab(v):
    s = round(hrs(v) * 3600); d, r = divmod(s, 86400); h, r = divmod(r, 3600); m, sec = divmod(r, 60)
    return f'{d}d {h}h' if d else f'{h}h {m}m' if h else f'{m}m {sec}s'
if __name__ == '__main__':
    for r, n, co, t, v in C: print(r, n, lab(v), round(v / TOP1))
