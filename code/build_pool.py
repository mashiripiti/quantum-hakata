"""Writes pool/pool.csv and pool/pool.json: 300 questions, 25 closing in each month of 2027."""
import csv, json, os, collections, calendar, statistics as st
from bands import *
H = load(); MN = calendar.month_name; Y27 = 2027 * 12
FR = "https://fred.stlouisfed.org/series/"
# key: question, unit, decimals, method args, producer, source name, link, day of the next month on which it is read (0 = last day of the same month)
S = {
"cocoa":("World price of cocoa, average for {M}","US$ a tonne",0,dict(method="walk"),"IMF","IMF Primary Commodity Prices, on FRED",FR+"PCOCOUSDM",28),
"coffee":("World price of arabica coffee, average for {M}","US cents a pound",1,dict(method="walk"),"IMF","IMF Primary Commodity Prices, on FRED",FR+"PCOFFOTMUSDM",28),
"maize":("World price of maize, average for {M}","US$ a tonne",1,dict(method="walk"),"IMF","IMF Primary Commodity Prices, on FRED",FR+"PMAIZMTUSDM",28),
"copper":("World price of copper, average for {M}","US$ a tonne",0,dict(method="walk"),"IMF","IMF Primary Commodity Prices, on FRED",FR+"PCOPPUSDM",28),
"rice":("World price of rice, average for {M}","US$ a tonne",1,dict(method="walk"),"IMF","IMF Primary Commodity Prices, on FRED",FR+"PRICENPQUSDM",28),
"tea":("World price of tea, average for {M}","US cents a kilogram",1,dict(method="walk"),"IMF","IMF Primary Commodity Prices, on FRED",FR+"PTEAUSDM",28),
"sugar":("World price of sugar, average for {M}","US cents a pound",2,dict(method="walk"),"IMF","IMF Primary Commodity Prices, on FRED",FR+"PSUGAISAUSDM",28),
"uranium":("World price of uranium, average for {M}","US$ a pound",2,dict(method="walk"),"IMF","IMF Primary Commodity Prices, on FRED",FR+"PURANUSDM",28),
"rand":("South African rand to one US dollar, average for {M}","rand",2,dict(method="walk"),"US Federal Reserve","Federal Reserve G.5, on FRED",FR+"EXSFUS",14),
"yen":("Japanese yen to one US dollar, average for {M}","yen",1,dict(method="walk"),"US Federal Reserve","Federal Reserve G.5, on FRED",FR+"EXJPUS",14),
"pound":("US dollars to one British pound, average for {M}","US$",3,dict(method="walk"),"US Federal Reserve","Federal Reserve G.5, on FRED",FR+"EXUSUK",14),
"rupee":("Indian rupees to one US dollar, average for {M}","rupees",2,dict(method="walk"),"US Federal Reserve","Federal Reserve G.5, on FRED",FR+"EXINUS",14),
"real":("Brazilian real to one US dollar, average for {M}","real",3,dict(method="walk"),"US Federal Reserve","Federal Reserve G.5, on FRED",FR+"EXBZUS",14),
"bananas":("Average US shop price of a pound of bananas in {M}","US$",3,dict(method="walk"),"US Bureau of Labor Statistics","BLS average prices, on FRED",FR+"APU0000711211",20),
"eggs":("Average US shop price of a dozen eggs in {M}","US$",3,dict(method="walk"),"US Bureau of Labor Statistics","BLS average prices, on FRED",FR+"APU0000708111",20),
"coffeelb":("Average US shop price of a pound of ground coffee in {M}","US$",3,dict(method="walk"),"US Bureau of Labor Statistics","BLS average prices, on FRED",FR+"APU0000717311",20),
"power":("Average US home price of a kilowatt hour of electricity in {M}","US$",3,dict(method="walk"),"US Bureau of Labor Statistics","BLS average prices, on FRED",FR+"APU000072610",20),
"brent":("Price of Brent crude oil, average for {M}","US$ a barrel",2,dict(method="walk"),"US Energy Information Administration","US EIA, on FRED",FR+"MCOILBRENTEU",18),
"usgas":("Price of natural gas at Henry Hub, average for {M}","US$ a million BTU",2,dict(method="walk"),"US Energy Information Administration","US EIA, on FRED",FR+"MHHNGSP",18),
"mood":("How confident American shoppers feel, final index for {M}","index points",1,dict(method="walk"),"University of Michigan","University of Michigan Surveys of Consumers","https://data.sca.isr.umich.edu/",4),
"arxiv":("New papers sent to arXiv in {M}","papers",0,dict(method="yoy"),"arXiv","arXiv monthly submissions","https://arxiv.org/stats/monthly_submissions",4),
"biorxiv":("New biology papers posted on bioRxiv in {M}","papers",0,dict(method="yoy"),"bioRxiv","bioRxiv content statistics","https://api.biorxiv.org/sum/m",5),
"gistemp":("How much warmer the whole Earth was in {M} than the 1951 to 1980 average","hundredths of a degree C",0,dict(method="change",tr="id",n=20),"NASA","NASA GISTEMP v4, land and ocean","https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.txt",20),
"asteroids":("Asteroids that passed closer to Earth than the Moon in {M}","asteroids",0,None,"NASA","NASA JPL close approach data","https://ssd-api.jpl.nasa.gov/doc/cad.html",8),
"cet":("Mean temperature of central England in {M}","degrees C",1,dict(method="level",tr="id",n=15),"UK Met Office","Met Office HadCET","https://www.metoffice.gov.uk/hadobs/hadcet/data/meantemp_monthly_totals.txt",8),
"ewp":("Rain that fell on England and Wales in {M}","millimetres",1,dict(method="level",tr="sqrt",n=30),"UK Met Office","Met Office HadEWP","https://www.metoffice.gov.uk/hadobs/hadukp/data/monthly/HadEWP_monthly_totals.txt",8),
"wikizim":("Times people opened the English Wikipedia page on Zimbabwe in {M}","views",0,dict(method="pool"),"Wikimedia","Wikimedia pageviews, people only","https://pageviews.wmcloud.org/?project=en.wikipedia.org&platform=all-access&agent=user&pages=Zimbabwe",5),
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
W = "https://en.wikipedia.org/wiki/"
hms = lambda s: [sum(int(x) * w for x, w in zip(t.split(":"), (3600, 60, 1))) for t in s.split()]
games = lambda rows: [sum(int(x) for a in r.split() for x in a.split("-")) for r in rows]
AO = games("7-5 3-6 7-6 3-6 6-2|6-3 6-4 7-6|6-4 6-2 6-3|5-7 6-4 6-2 6-7 7-5|6-7 7-6 6-3 6-2|6-3 6-2 3-6 6-3|7-6 6-7 6-3 6-0|6-1 7-5 7-6|6-4 3-6 6-1 3-6 6-3|6-2 6-7 6-3 3-6 6-1|6-3 6-2 6-3|6-4 4-6 2-6 6-3 6-4|7-5 6-2 6-2|2-6 6-7 6-4 6-4 7-5|6-3 7-6 7-6|3-6 3-6 6-4 6-4 6-3|6-3 7-6 6-3|2-6 6-2 6-3 7-5".split("|"))
FO = games("6-1 7-6 6-4|6-4 6-2 6-4|7-5 7-6 5-7 6-1|6-4 6-3 2-6 7-5|6-3 6-2 6-3|3-6 7-5 6-2 6-4|4-6 6-4 6-3 6-4|3-6 6-1 6-2 6-4|6-2 6-3 6-1|6-4 6-3 6-2|6-3 5-7 6-1 6-1|6-0 6-2 7-5|6-7 2-6 6-3 6-2 6-4|6-3 6-3 6-0|7-6 6-3 7-5|6-3 2-6 5-7 6-1 6-2|4-6 6-7 6-4 7-6 7-6|6-1 4-6 6-4 6-7 6-1".split("|"))
WI = games("6-3 7-5 6-4|6-4 6-1 1-6 6-3|4-6 7-5 6-3 6-4|6-4 7-5 6-4|6-7 6-4 7-6 5-7 6-4|7-6 6-7 6-4 6-3|6-4 7-6 7-6|6-3 6-1 6-4|6-2 6-2 7-6|7-6 1-6 7-6 4-6 13-12|6-7 6-4 6-4 6-3|4-6 6-3 6-4 7-6|1-6 7-6 6-1 3-6 6-4|6-2 6-2 7-6|4-6 6-4 6-4 6-4".split("|"))
US = games("3-6 7-6 4-6 7-6 6-2|6-4 5-7 6-4 6-2|6-2 6-4 6-7 6-1|7-6 7-5 2-6 3-6 6-2|6-2 3-6 6-4 6-1|6-3 6-3 6-3|6-4 5-7 6-4 6-4|6-7 6-4 7-5 6-3|6-3 6-3 6-4|6-3 7-6 6-3|7-5 6-3 5-7 4-6 6-4|2-6 4-6 6-4 6-3 7-6|6-4 6-4 6-4|6-4 2-6 7-6 6-3|6-3 7-6 6-3|6-3 6-4 7-5|6-2 3-6 6-1 6-4|6-3 7-6 5-7 6-2".split("|"))
SB = [45,31,46,31,50,48,56,38,65,51,52,34,62,74,16,51,40,43,73,47,62,42]
DAY = [135.173,142.667,149.333,152.672,132.816,137.284,130.326,140.256,159.250,145.290,161.939,157.549,143.187,150.545,137.440,141.110,144.416,142.295,145.283,157.178,129.159,147.107]
IDI = [round(int(d)*24+int(h)+int(m)/60,1) for d,h,m in (x.split(":") for x in "09:11:46 09:21:38 08:23:59 08:18:46 09:04:29 09:07:39 08:13:04 08:18:13 08:11:20 08:03:40 09:12:00 09:12:39 09:10:37 07:14:08 08:14:38 08:21:13 09:02:16 10:14:55 09:07:32".split())]
NEN = [30,20,29,31,38,37,29,24,28,32,27,36,31,29,34,23,50,25,24,23,31,31,14,27,30,32,38,27,27,34]
DER = [122.75,121.36,122.17,121.82,122.66,124.45,122.04,121.83,122.89,123.66,123.02,121.31,123.59,124.20,123.93,120.61,121.02,122.61,121.57,123.34,122.31,122.27]
LEM = [370,380,369,381,382,397,355,378,348,379,395,384,367,388,385,387,371,380,342,311,387,381]
TDF = [39.616,40.997,40.210,40.576,39.872,41.165,42.031,41.431,41.818,43.440,43.326]
EUR = [534,758,529,498,524,631,583,591,436,516]
NOB = [y-b for y,b in zip(range(2005,2026),[1930,1952,1919,1940,1953,1936,1931,1955,1931,1945,1948,1941,1954,1962,1942,1943,1948,1940,1959,1970,1954])]
RWC = [38,18,27,47,37,21,15,51,44,23]
BM = hms("2:12:40 2:10:22 2:08:37 2:09:17 2:12:45 2:09:37 2:15:58 2:07:57 2:09:51 2:06:51 2:05:54 2:06:17 2:04:45 2:01:50")
BW = hms("2:31:50 2:26:25 2:19:59 2:24:55 2:29:19 2:21:52 2:39:54 2:23:31 2:25:09 2:21:01 2:21:38 2:22:37 2:17:22 2:18:51")
LM = hms("2:04:29 2:04:42 2:03:05 2:05:48 2:04:17 2:02:37 2:05:58 2:04:01 2:04:39 2:01:25 2:04:01 2:02:27 1:59:30")
LW = hms("2:20:21 2:23:21 2:22:58 2:17:01 2:18:31 2:18:20 2:18:58 2:17:43 2:17:26 2:18:33 2:16:16 2:15:50 2:15:41")
CM = hms("2:04:38 2:03:45 2:04:11 2:09:25 2:11:23 2:09:20 2:05:11 2:05:45 2:06:12 2:04:24 2:00:35 2:02:43 2:02:23")
CW = hms("2:22:03 2:19:57 2:25:37 2:23:33 2:21:32 2:18:31 2:18:35 2:14:04 2:22:31 2:14:18 2:13:44 2:09:56 2:14:56")
NM = hms("2:08:24 2:10:59 2:10:34 2:07:51 2:10:53 2:05:59 2:08:13 2:08:22 2:08:41 2:04:58 2:07:39 2:08:09 2:06:01")
NW = hms("2:25:07 2:25:07 2:24:25 2:24:26 2:26:53 2:22:48 2:22:38 2:22:39 2:23:23 2:27:23 2:24:35 2:19:51 2:24:36")
def years(key, div=12):
    d = H[key]; return [sum(d[y*12+m] for m in range(12))/div for y in range(2007, 2026) if all(y*12+m in d for m in range(12))]
hist = lambda v, dec, n: (normal_cuts(st.mean(v[-n:]), st.stdev(v[-n:]), dec), False, f"mean and spread of the last {min(n,len(v))} results")
guess = lambda c, s, dec, why: (normal_cuts(c, s, dec), True, "judgement: " + why)
fixed = lambda cuts, why: (cuts, True, "judgement: " + why)
T = "h:mm:ss"
# month, event date, read date, question, unit, producer, link, (cuts, provisional, note)
ONE = [
(1,"2027-01-31","2027-02-01","Games played in the men's singles final of the Australian Open","games, a tie-break counts as one","Tennis Australia",W+"List_of_Australian_Open_men%27s_singles_champions",hist(AO,0,18)),
(2,"2027-02-14","2027-02-15","Points scored by both teams together in the Super Bowl","points","NFL",W+"List_of_Super_Bowl_champions",hist(SB,0,22)),
(2,"2027-02-21","2027-02-28","Average speed of the winning car in the Daytona 500","miles an hour","NASCAR",W+"List_of_Daytona_500_winners",hist(DAY,1,22)),
(2,"2027-02-28","2027-03-20","Smallest area of sea ice around Antarctica this summer","million square kilometres","NSIDC","https://nsidc.org/sea-ice-today",guess(2.15,.27,2,"2022 to 2026 were 1.98, 1.85, 2.03, 2.00 and 2.58")),
(3,"2027-03-07","2027-03-08","Winning time in the men's Tokyo Marathon",T,"Tokyo Marathon",W+"Tokyo_Marathon",guess(7440,85,0,"record 2:02:16 in 2024, 2:04:15 in 2020")),
(3,"2027-03-07","2027-03-08","Winning time in the women's Tokyo Marathon",T,"Tokyo Marathon",W+"Tokyo_Marathon",guess(8160,110,0,"record 2:14:29 in 2026, 2:17:45 in 2020")),
(3,"2027-03-14","2027-03-15","Length of the film that wins Best Picture at the Oscars","minutes, as listed by the Academy or, failing that, Wikipedia","The Academy","https://press.oscars.org/news/academy-and-abc-announce-show-dates-99th-and-100th-oscarsr",guess(130,20,0,"most recent winners run between about 105 and 180 minutes")),
(3,"2027-03-31","2027-04-10","Largest area of Arctic sea ice this winter","million square kilometres","NSIDC","https://nsidc.org/sea-ice-today",guess(14.30,.21,2,"2025 was 14.31 and 2026 was 14.29")),
(3,"2027-03-31","2027-04-01","Time the winner takes to drive the Iditarod sled dog race in Alaska","hours","Iditarod Trail Committee",W+"Iditarod_Trail_Sled_Dog_Race",hist(IDI,1,19)),
(4,"2027-04-19","2027-04-20","Winning time in the men's Boston Marathon",T,"Boston Athletic Association",W+"List_of_winners_of_the_Boston_Marathon",hist(BM,0,7)),
(4,"2027-04-19","2027-04-20","Winning time in the women's Boston Marathon",T,"Boston Athletic Association",W+"List_of_winners_of_the_Boston_Marathon",hist(BW,0,7)),
(4,"2027-04-25","2027-04-26","Winning time in the men's London Marathon",T,"London Marathon Events",W+"List_of_winners_of_the_London_Marathon",hist(LM,0,7)),
(4,"2027-04-25","2027-04-26","Winning time in the women's London Marathon",T,"London Marathon Events",W+"List_of_winners_of_the_London_Marathon",hist(LW,0,7)),
(5,"2027-05-01","2027-05-02","Winning time in the Kentucky Derby","seconds","Churchill Downs",W+"Kentucky_Derby",hist(DER,2,22)),
(5,"2027-05-15","2027-05-16","Points won by the winner of the Eurovision Song Contest","points","European Broadcasting Union","https://eurovisionworld.com/eurovision/2027",hist(EUR,0,10)),
(5,"2027-05-31","2027-06-01","Day the river ice breaks at Nenana, Alaska, counted from 1 April as day 1","days","Nenana Ice Classic",W+"Nenana_Ice_Classic",hist(NEN,0,30)),
(6,"2027-06-13","2027-06-14","Games played in the men's singles final of the French Open","games, a tie-break counts as one","French Tennis Federation",W+"List_of_French_Open_men%27s_singles_champions",hist(FO,0,18)),
(6,"2027-06-30","2027-07-01","Laps completed by the winning car in the 24 Hours of Le Mans","laps","Automobile Club de l'Ouest",W+"List_of_24_Hours_of_Le_Mans_winners",hist(LEM,0,22)),
(7,"2027-07-11","2027-07-12","Games played in the men's singles final at Wimbledon","games, a tie-break counts as one","All England Club",W+"List_of_Wimbledon_gentlemen%27s_singles_champions",hist(WI,0,15)),
(7,"2027-07-17","2027-07-18","Goals scored in the whole Africa Cup of Nations, shoot-outs left out","goals","CAF",W+"2027_Africa_Cup_of_Nations",guess(112,11,0,"2019 to 2025 editions, each of 52 matches, had 102, 100, 119 and 120 before the final")),
(7,"2027-07-25","2027-07-26","Goals scored in the whole Women's World Cup, shoot-outs left out","goals","FIFA",W+"2027_FIFA_Women%27s_World_Cup",guess(163,13,0,"2023 had 164 in the same 64 matches")),
(7,"2027-07-25","2027-07-26","Average speed of the winner of the Tour de France","kilometres an hour","Tour de France",W+"Tour_de_France_records_and_statistics",hist(TDF,2,8)),
(9,"2027-09-12","2027-09-13","Games played in the men's singles final of the US Open","games, a tie-break counts as one","US Tennis Association",W+"List_of_US_Open_men%27s_singles_champions",hist(US,0,18)),
(9,"2027-09-26","2027-09-27","Winning time in the men's Berlin Marathon",T,"Berlin Marathon",W+"Berlin_Marathon",guess(7380,85,0,"2:01:09 in 2022 and 2:02:50 in 2026")),
(9,"2027-09-26","2027-09-27","Winning time in the women's Berlin Marathon",T,"Berlin Marathon",W+"Berlin_Marathon",guess(8010,150,0,"2:11:53 in 2023 and 2:11:04 in 2026")),
(9,"2027-09-30","2027-10-15","Smallest area of Arctic sea ice this summer","million square kilometres","NSIDC","https://nsidc.org/sea-ice-today",guess(4.45,.36,2,"4.15 in 2019, 3.74 in 2020 and 4.60 in 2026")),
(10,"2027-10-10","2027-10-11","Winning time in the men's Chicago Marathon",T,"Chicago Marathon",W+"List_of_winners_of_the_Chicago_Marathon",hist(CM,0,7)),
(10,"2027-10-10","2027-10-11","Winning time in the women's Chicago Marathon",T,"Chicago Marathon",W+"List_of_winners_of_the_Chicago_Marathon",hist(CW,0,7)),
(10,"2027-10-15","2027-10-16","Age of the winner of the Nobel Prize in Literature: 2027 minus the year of birth","years","Swedish Academy",W+"List_of_Nobel_laureates_in_Literature",hist(NOB,0,21)),
(11,"2027-11-07","2027-11-08","Winning time in the men's New York City Marathon",T,"New York Road Runners",W+"List_of_winners_of_the_New_York_City_Marathon",hist(NM,0,7)),
(11,"2027-11-07","2027-11-08","Winning time in the women's New York City Marathon",T,"New York Road Runners",W+"List_of_winners_of_the_New_York_City_Marathon",hist(NW,0,7)),
(11,"2027-11-13","2027-11-14","Points scored by both teams together in the men's Rugby World Cup final","points","World Rugby",W+"List_of_Rugby_World_Cup_finals",hist(RWC,0,10)),
(11,"2027-11-30","2027-12-05","Storms given a name in the Atlantic hurricane season","storms","US National Hurricane Center",W+"2027_Atlantic_hurricane_season",fixed(list(range(6,21)),"one storm to a band; 2026 had 10 and a usual season has 14")),
(12,"2027-12-31","2028-01-08","Magnitude of the strongest earthquake of 2027","magnitude","US Geological Survey","https://earthquake.usgs.gov/earthquakes/search/",fixed([round(7.4+i/10,1) for i in range(15)],"a tenth of a point to a band; the strongest of most years falls between 7.5 and 8.8")),
(12,"2027-12-31","2028-01-08","Rockets launched towards orbit in 2027, failures included","launches","Wikipedia launch log",W+"2027_in_spaceflight",guess(335,32,0,"2026 stood at 308 on 28 December")),
(12,"2027-12-31","2028-01-08","Mean temperature of central England over the whole of 2027","degrees C","UK Met Office",S["cet"][6],hist(years("cet"),2,12)),
(12,"2027-12-31","2028-01-08","Rain that fell on England and Wales over the whole of 2027","millimetres","UK Met Office",S["ewp"][6],hist(years("ewp",1),1,19)),
(12,"2027-12-31","2028-01-20","How much warmer the whole Earth was in 2027 than the 1951 to 1980 average, mean of the twelve months","hundredths of a degree C","NASA",S["gistemp"][6],guess(142,14,0,"2025 averaged 1.19 and the first eleven months of 2026 averaged 1.31, rising")),
]
CORE = ["brent","usgas","mood","arxiv","biorxiv","gistemp","cet","ewp","wikizim","enwiki","quakes","mead","sunspots","kariba","bitcoin","vix"]
TURN = ["cocoa","rand","bananas","maize","yen","eggs","copper","pound","coffeelb","coffee","rupee","power","rice","real","tea","sugar","uranium"]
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
    return dict(month=m, closes=f"2027-{m:02d}-{end}", read=f"{ry}-{rm:02d}-{lag:02d}", question=q.format(M=f"{MN[m]} 2027"), unit=unit, producer=prod, source=src, link=link, cuts=cuts, provisional=prov, how=note, series=key)
pool, ti = [], 0
for m in range(1, 13):
    rows = [monthly(k, m) for k in CORE] + ([monthly("asteroids", m)] if m not in (6,7,8,9) else [])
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
