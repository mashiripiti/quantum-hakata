"""Writes pool/pool.csv and pool/pool.json: 300 questions, 25 closing in each month of 2027."""
import csv, json, os, collections, calendar, statistics as st
from bands import *
H = load(); MN = calendar.month_name; Y27 = 2027 * 12
FR = "https://fred.stlouisfed.org/series/"
# key: question, unit, decimals, method args, producer, source name, link, day of the next month on which it is read (0 = last day of the same month)
W = "https://en.wikipedia.org/wiki/"
S = {
"co2":("Carbon dioxide in the air at Mauna Loa, average for {M}","parts per million",2,dict(method="yoy",tr="id",n=36),"NOAA","NOAA Global Monitoring Laboratory","https://gml.noaa.gov/ccgg/trends/",10),
"arctic":("Area of the Arctic Ocean covered by sea ice, average for {M}","million square kilometres",2,dict(method="level",tr="id",n=15),"NSIDC","NSIDC Sea Ice Index, monthly extent, version 4","https://nsidc.org/sea-ice-today",10),
"antarctic":("Area of sea ice around Antarctica, average for {M}","million square kilometres",2,dict(method="level",tr="id",n=12),"NSIDC","NSIDC Sea Ice Index, monthly extent, version 4","https://nsidc.org/sea-ice-today",10),
"food":("World food prices in {M}: the FAO Food Price Index","points, 2014 to 2016 = 100",1,dict(method="walk"),"FAO","FAO Food Price Index","https://www.fao.org/worldfoodsituation/foodpricesindex/en/",10),
"wheat":("World price of wheat, average for {M}","US$ a tonne",1,dict(method="walk"),"IMF","IMF Primary Commodity Prices, on FRED",FR+"PWHEAMTUSDM",28),
"allcom":("World price of all raw materials together, average for {M}","points, 2016 = 100",2,dict(method="walk"),"IMF","IMF Primary Commodity Prices, on FRED",FR+"PALLFNFINDEXM",28),
"gpr":("How much ten large newspapers wrote of war and the threat of war in {M}: the Geopolitical Risk Index","points, 1985 to 2019 = 100",2,dict(method="walk",k=6),"Caldara and Iacoviello","Geopolitical Risk Index, Caldara and Iacoviello","https://www.matteoiacoviello.com/gpr.htm",5),
"gepu":("How unsure the world was about economic policy in {M}: the Global Economic Policy Uncertainty Index, current prices","points",1,dict(method="walk"),"Baker, Bloom and Davis","Global Economic Policy Uncertainty Index, on FRED",FR+"GEPUCURRENT",28),
"launches":("Rockets launched towards orbit, worldwide, in {M}, failures included","launches",0,dict(method="pool",tr="sqrt",n=23),"Wikipedia launch log","Wikipedia, 2027 in spaceflight, launches by month",W+"2027_in_spaceflight",10),
"tsmc":("What TSMC, maker of most of the world\'s advanced chips, sold in {M}","million Taiwan dollars",0,dict(method="yoy",n=36),"TSMC","TSMC monthly revenue","https://investor.tsmc.com/english/monthly-revenue/2027",12),
"trade":("Volume of world trade in goods in {M}","points, 2021 = 100",1,dict(method="walk"),"CPB Netherlands","CPB World Trade Monitor","https://www.cpb.nl/en/world-trade-monitor",0),
"inflation":("How much US consumer prices rose over the twelve months to {M}","per cent",2,dict(method="walk",tr="id"),"US Bureau of Labor Statistics","BLS consumer price index CPIAUCSL, on FRED, against the same month a year earlier",FR+"CPIAUCSL",20),
"tenyear":("What the US government paid to borrow for ten years, average for {M}","per cent",2,dict(method="walk",tr="id"),"US Federal Reserve","Federal Reserve H.15, on FRED",FR+"GS10",5),
"maize":("World price of maize, average for {M}","US$ a tonne",1,dict(method="walk"),"IMF","IMF Primary Commodity Prices, on FRED",FR+"PMAIZMTUSDM",28),
"copper":("World price of copper, average for {M}","US$ a tonne",0,dict(method="walk"),"IMF","IMF Primary Commodity Prices, on FRED",FR+"PCOPPUSDM",28),
"rice":("World price of rice, average for {M}","US$ a tonne",1,dict(method="walk"),"IMF","IMF Primary Commodity Prices, on FRED",FR+"PRICENPQUSDM",28),
"rand":("South African rand to one US dollar, average for {M}","rand",2,dict(method="walk"),"US Federal Reserve","Federal Reserve G.5, on FRED",FR+"EXSFUS",14),
"yen":("Japanese yen to one US dollar, average for {M}","yen",1,dict(method="walk"),"US Federal Reserve","Federal Reserve G.5, on FRED",FR+"EXJPUS",14),
"brent":("Price of Brent crude oil, average for {M}","US$ a barrel",2,dict(method="walk"),"US Energy Information Administration","US EIA, on FRED",FR+"MCOILBRENTEU",18),
"usgas":("Price of natural gas at Henry Hub, average for {M}","US$ a million BTU",2,dict(method="walk"),"US Energy Information Administration","US EIA, on FRED",FR+"MHHNGSP",18),
"mood":("How confident American shoppers feel, final index for {M}","index points",1,dict(method="walk"),"University of Michigan","University of Michigan Surveys of Consumers","https://data.sca.isr.umich.edu/",4),
"arxiv":("New papers sent to arXiv in {M}","papers",0,dict(method="yoy"),"arXiv","arXiv monthly submissions","https://arxiv.org/stats/monthly_submissions",4),
"biorxiv":("New biology papers posted on bioRxiv in {M}","papers",0,dict(method="yoy"),"bioRxiv","bioRxiv content statistics","https://api.biorxiv.org/sum/m",5),
"gistemp":("How much warmer the whole Earth was in {M} than the 1951 to 1980 average","hundredths of a degree C",0,dict(method="change",tr="id",n=20),"NASA","NASA GISTEMP v4, land and ocean","https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.txt",20),
"asteroids":("Asteroids that passed closer to Earth than the Moon in {M}","asteroids",0,None,"NASA","NASA JPL close approach data","https://ssd-api.jpl.nasa.gov/doc/cad.html",8),
"enwiki":("New articles started on the English Wikipedia in {M}","articles",0,dict(method="pool",n=35),"Wikimedia","Wikimedia statistics, registered users, content pages","https://stats.wikimedia.org/#/en.wikipedia.org/contributing/new-pages",12),
"quakes":("Earthquakes of magnitude 5 or more, worldwide, in {M}","earthquakes",0,dict(method="pool",n=11),"US Geological Survey","USGS earthquake catalogue","https://earthquake.usgs.gov/earthquakes/search/",8),
"mead":("Height of Lake Mead behind Hoover Dam at the end of {M}","feet above the sea",2,dict(method="change",tr="id",n=20),"US Bureau of Reclamation","US Bureau of Reclamation","https://www.usbr.gov/lc/region/g4000/hourly/mead-elv.html",8),
"sunspots":("Mean number of sunspots in {M}","sunspots",1,dict(method="walk",k=3),"SILSO","SILSO, Royal Observatory of Belgium","https://www.sidc.be/SILSO/datafiles",3),
"bitcoin":("Price of one bitcoin, average of the daily prices in {M}","US$",0,dict(method="walk"),"Coinbase","Coinbase, on FRED",FR+"CBBTCUSD",5),
"vix":("How nervous Wall Street was in {M}: average of the daily VIX closes","index points",2,dict(method="pool"),"Cboe","Cboe VIX, on FRED",FR+"VIXCLS",5),
"kariba":("Last published level of Lake Kariba in {M}","metres above the sea",2,None,"Zambezi River Authority","Zambezi River Authority","https://www.zambezira.org/hydrology/lake-levels",8),
}
# Kariba: no long monthly table is public, so centre and spread are a judgement from the Authority's own statements:
# 476.23 m (28 Dec 2025), 477.28 (17 Feb 2026), 482.21 (peak, 27 June 2026), 480.17 (2 Nov), 478.83 (28 Dec 2026); 476.93 (10 Mar 2025), 478.99 (7 July 2025)
KAR = [(478.7,.45),(479.1,.7),(479.5,.95),(480.5,1.35),(481.3,1.7),(481.6,1.8),(481.5,1.8),(481.0,1.8),(480.4,1.8),(479.7,1.8),(478.8,1.8),(478.5,1.9)]
guess = lambda c, s, dec, why: (normal_cuts(c, s, dec), True, "judgement: " + why)
fixed = lambda cuts, why: (cuts, True, "judgement: " + why)
# month, event date, read date, question, unit, producer, link, (cuts, provisional, note)
ONE = [
(2,"2027-02-28","2027-03-20","Smallest area of sea ice around Antarctica on any day this summer","million square kilometres","NSIDC","https://nsidc.org/sea-ice-today",guess(2.15,.27,2,"2022 to 2026 were 1.98, 1.85, 2.03, 2.00 and 2.58")),
(2,"2027-02-28","2027-03-15","Living languages in the world, as counted in the 2027 edition of Ethnologue","languages","SIL Global","https://www.ethnologue.com/",guess(7169,8,0,"the 2023, 2024 and 2026 editions counted 7,168, 7,164 and 7,170")),
(3,"2027-03-31","2027-04-10","Largest area of Arctic sea ice on any day this winter","million square kilometres","NSIDC","https://nsidc.org/sea-ice-today",guess(14.30,.21,2,"2025 was 14.31 and 2026 was 14.29")),
(3,"2027-03-31","2027-04-15","Power stations run on sun, wind, water and other renewables that the world added in 2026","gigawatts","IRENA","https://www.irena.org/Publications",guess(730,60,0,"692 were added in 2025, a record")),
(4,"2027-04-30","2027-05-03","What the world spent on its armed forces in 2026","US$ billion","SIPRI","https://www.sipri.org/databases/milex",guess(3030,85,0,"2,887 in 2025, the eleventh rise in a row")),
(4,"2027-04-30","2027-05-03","How much the IMF expects the world economy to grow in 2027, in its April 2027 outlook","per cent","IMF","https://www.imf.org/en/Publications/WEO",fixed([round(2.6+i/10,1) for i in range(15)],"a tenth to a band; the October 2026 outlook said 3.4")),
(4,"2027-04-30","2027-05-03","People worth a billion US dollars or more, on the Forbes list of 2027","people","Forbes","https://www.forbes.com/billionaires/",guess(3700,190,0,"3,428 in 2026, about 400 more than the year before")),
(6,"2027-06-30","2027-07-02","People driven from their homes by war and persecution, at the end of 2026","million people","UNHCR","https://www.unhcr.org/global-trends",guess(119.3,2.4,1,"117.8 at the end of 2025 and 118.4 in the middle of 2026")),
(6,"2027-06-30","2027-07-02","Computing power of the 500 fastest supercomputers together, June 2027 list","exaflops","TOP500","https://www.top500.org/lists/top500/",guess(21.0,1.1,2,"18.73 in June 2026 and 19.71 in November 2026")),
(6,"2027-06-30","2027-07-01","Highest score of any AI model on the Epoch Capabilities Index at the end of June","points","Epoch AI","https://epoch.ai/eci",guess(186,4,0,"178 on 31 December 2026")),
(6,"2027-06-30","2027-07-01","Planets known beyond the solar system, confirmed by the end of June","planets","NASA","https://exoplanetarchive.ipac.caltech.edu/docs/counts_detail.html",guess(6720,80,0,"6,488 on 31 December 2026, 399 of them found that year")),
(7,"2027-07-31","2027-08-02","People who went hungry in 2026, as the UN counts them in its 2027 report, middle estimate","million people","FAO","https://www.fao.org/publications/fao-flagship-publications/the-state-of-food-security-and-nutrition-in-the-world/en",guess(640,17,0,"about 645 in 2025, some 14 fewer than in 2024")),
(7,"2027-07-17","2027-07-18","Goals scored in the whole Africa Cup of Nations, shoot-outs left out","goals","CAF",W+"2027_Africa_Cup_of_Nations",guess(112,11,0,"2019 to 2025 editions, each of 52 matches, had 102, 100, 119 and 120 before the final")),
(7,"2027-07-25","2027-07-26","Goals scored in the whole Women's World Cup, shoot-outs left out","goals","FIFA",W+"2027_FIFA_Women%27s_World_Cup",guess(163,13,0,"2023 had 164 in the same 64 matches")),
(9,"2027-09-30","2027-10-15","Smallest area of Arctic sea ice on any day this summer","million square kilometres","NSIDC","https://nsidc.org/sea-ice-today",guess(4.45,.36,2,"4.15 in 2019, 3.74 in 2020 and 4.60 in 2026")),
(10,"2027-10-31","2027-11-10","Largest size of the ozone hole over Antarctica on any day of 2027","million square kilometres","NASA","https://ozonewatch.gsfc.nasa.gov/statistics/annual_data.html",guess(24.8,2.2,1,"27.1 on 18 September 2026, the seventh largest season on record")),
(10,"2027-10-31","2027-11-02","How much the IMF expects the world economy to grow in 2027, in its October 2027 outlook","per cent","IMF","https://www.imf.org/en/Publications/WEO",fixed([round(2.6+i/10,1) for i in range(15)],"a tenth to a band; the October 2026 outlook said 3.4")),
(11,"2027-11-30","2027-12-02","Carbon dioxide from burning coal, oil and gas and making cement in 2027, as projected by the Global Carbon Budget","billion tonnes","Global Carbon Project","https://globalcarbonbudget.org/",fixed([round(37.7+i/10,1) for i in range(15)],"a tenth to a band; the 2026 report said 38.2")),
(11,"2027-11-30","2027-12-02","Computing power of the 500 fastest supercomputers together, November 2027 list","exaflops","TOP500","https://www.top500.org/lists/top500/",guess(22.6,1.9,2,"18.73 in June 2026 and 19.71 in November 2026")),
(11,"2027-11-30","2027-12-05","Storms given a name in the Atlantic hurricane season","storms","US National Hurricane Center",W+"2027_Atlantic_hurricane_season",fixed(list(range(6,21)),"one storm to a band; 2026 had 10 and a usual season has 14")),
(12,"2027-12-31","2028-01-08","People killed by malaria in 2026, as the World Health Organization counts them in its 2027 report","deaths","World Health Organization","https://www.who.int/teams/global-malaria-programme/reports",guess(632000,16000,-3,"634,000 in 2025 and 628,000 in 2024")),
(12,"2027-12-31","2028-01-08","Magnitude of the strongest earthquake of 2027","magnitude","US Geological Survey","https://earthquake.usgs.gov/earthquakes/search/",fixed([round(7.4+i/10,1) for i in range(15)],"a tenth of a point to a band; the strongest of most years falls between 7.5 and 8.8")),
(12,"2027-12-31","2028-01-08","Major earthquakes of 2027, of magnitude 7 or more","earthquakes","US Geological Survey","https://earthquake.usgs.gov/earthquakes/search/",fixed(list(range(8,23)),"one earthquake to a band; 2026 had 15")),
(12,"2027-12-31","2028-01-08","Rockets launched towards orbit in the whole of 2027, failures included","launches","Wikipedia launch log",W+"2027_in_spaceflight",guess(335,32,0,"2026 stood at 308 on 28 December and 2025 had 330")),
(12,"2027-12-31","2028-01-20","How much warmer the whole Earth was in 2027 than the 1951 to 1980 average, mean of the twelve months","hundredths of a degree C","NASA",S["gistemp"][6],guess(142,14,0,"2025 averaged 1.19 and the first eleven months of 2026 averaged 1.31, rising")),
(12,"2027-12-31","2028-01-02","Highest score of any AI model on the Epoch Capabilities Index at the end of the year","points","Epoch AI","https://epoch.ai/eci",guess(194,7,0,"178 on 31 December 2026")),
(12,"2027-12-31","2028-01-02","Planets known beyond the solar system, confirmed by the end of the year","planets","NASA","https://exoplanetarchive.ipac.caltech.edu/docs/counts_detail.html",guess(6960,150,0,"6,488 on 31 December 2026, 399 of them found that year")),
]
CORE = ["co2","gistemp","arctic","antarctic","quakes","sunspots","food","wheat","gpr","gepu","launches","tsmc","arxiv","inflation","tenyear","kariba","brent","bitcoin"]
TURN = ["usgas","copper","enwiki","rice","vix","rand","mead","allcom","yen","biorxiv","maize","mood"]
def monthly(key, m):
    q, unit, dec, how, prod, src, link, lag = S[key]; t = Y27 + m - 1; end = calendar.monthrange(2027, m)[1]
    if key == "kariba": cuts, prov, note = guess(*KAR[m-1], 2, "478.83 on 28 December 2026; the flood raised it 2 m in 2025 and 5 m in 2026")
    elif key == "asteroids":
        a = H[key][2026*12+m-1] if m < 12 else 16; c = (a + st.mean(H[key].values())) / 2
        cuts, prov, note = guess(c, (c + (.3*c)**2) ** .5, 0, "halfway between the same month of 2026 and the 2026 average")
    else:
        cuts = cuts_for(H[key], t, dec, **how); prov = key == "quakes"
        note = {"walk":"last value, spread from past changes over the same distance","yoy":"same month a year earlier plus usual yearly growth","level":f"same month in the last {how.get('n')} years","pool":f"the last {how.get('n',24)} months","change":"last value plus the usual change to this month"}[how["method"]]
    ry, rm = (2027, m+1) if m < 12 else (2028, 1)
    if key == "trade": ry, rm, lag = (2027, m+2, 28) if m < 11 else (2028, 1, 28)   # the monitor appears two months later
    return dict(month=m, closes=f"2027-{m:02d}-{end}", read=f"{ry}-{rm:02d}-{lag:02d}", question=q.format(M=f"{MN[m]} 2027"), unit=unit, producer=prod, source=src, link=link, cuts=cuts, provisional=prov, how=note, series=key)
pool, ti = [], 0
for m in range(1, 13):
    rows = [monthly(k, m) for k in CORE] + ([monthly("trade", m)] if m < 12 else []) + ([monthly("asteroids", m)] if m not in (6,7,8,9,12) else [])
    for (mm, d, r, q, u, p, l, (c, pr, note)) in ONE:
        if mm == m: rows.append(dict(month=m, closes=d, read=r, question=q, unit=u, producer=p, source=p, link=l, cuts=c, provisional=pr, how=note, series="event"))
    while len(rows) < 25: rows.append(monthly(TURN[ti % len(TURN)], m)); ti += 1
    assert len(rows) == 25, (m, len(rows)); pool += rows
for i, r in enumerate(pool, 1):
    r["id"] = i
    if r["unit"].startswith("hundredths"): r["unit"], r["cuts"] = "degrees C", [round(c / 100, 2) for c in r["cuts"]]
if __name__ == "__main__":
    cnt = collections.Counter(r["producer"] for r in pool)
    assert len(pool) == 300 and max(cnt.values()) <= 30, cnt
    assert len({r["question"] for r in pool}) == 300
    for r in pool: assert len(r["cuts"]) == 15 and all(a < b for a, b in zip(r["cuts"], r["cuts"][1:])), r
    P = os.path.join(HERE, "../pool/"); cols = ["id","month","closes","read","question","unit","producer","source","link","provisional","how","series"]
    json.dump(pool, open(P + "pool.json", "w"), ensure_ascii=False, separators=(",", ":"))
    with open(P + "pool.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(cols + [f"cut{i}" for i in range(1, 16)])
        for r in pool: w.writerow([r[c] for c in cols] + r["cuts"])
    print(cnt.most_common(8), "judgement:", sum(r["provisional"] for r in pool))
    print({s: sum(r["series"] == s for r in pool) for s in TURN})
