# Forbes World's Highest-Paid Athletes 2026 (earnings May 1 2025 - May 1 2026, pre-tax, pre-fees). $M. on/off where Forbes published.
A = [
 (1,"Cristiano Ronaldo","Soccer",300,235,65),(2,"Canelo Álvarez","Boxing",170,160,10),(3,"Lionel Messi","Soccer",140,70,70),
 (4,"LeBron James","Basketball",137.8,52.8,85),(5,"Shohei Ohtani","Baseball",127.6,2.6,125),(6,"Stephen Curry","Basketball",124.7,59.7,65),
 (7,"Jon Rahm","Golf",107,97,10),(8,"Karim Benzema","Soccer",104,100,4),(9,"Kevin Durant","Basketball",103.8,54.8,49),
 (10,"Lewis Hamilton","F1",100,70,30),(11,"Giannis Antetokounmpo","Basketball",99.2,54.2,45),(12,"Kylian Mbappé","Soccer",95,None,None),
 (13,"Micah Parsons","NFL",86.4,None,None),(14,"Max Verstappen","F1",86,None,None),(15,"Patrick Mahomes","NFL",84.7,None,None),
 (16,"Scottie Scheffler","Golf",84.6,None,None),(17,"Brock Purdy","NFL",83.1,None,None),(18,"Jayson Tatum","Basketball",82.2,None,None),
 (19,"Erling Haaland","Soccer",80,None,None),(20,"Rory McIlroy","Golf",76.4,26.4,50),(21,"Lamar Jackson","NFL",73,71,2),
 (22,"Josh Allen","NFL",72.6,None,None),(23,"Jake Paul","Boxing",70,None,None),(24,"Shai Gilgeous-Alexander","Basketball",69.3,None,None),
 (25,"Anthony Edwards","Basketball",69,None,None)]
TOP1 = 675602  # IRS SOI tax year 2023: AGI cutoff for top 1% of returns
HRS = 8760
def t(m):
    h = TOP1/(m*1e6/HRS); d=int(h//24); hh=int(h%24); mm=round((h-int(h))*60)
    if mm==60: hh+=1; mm=0
    return h, (f"{d}d {hh}h" if d else f"{hh}h {mm}m")
def yrs(m): return m*1e6/TOP1
if __name__=='__main__':
    for r,n,s,m,on,off in A: h,lab=t(m); print(r,n,m,lab,round(h,1),'h  | top1% years:',round(yrs(m)))
