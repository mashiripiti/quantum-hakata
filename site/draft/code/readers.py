"""The readers of the study: where each answer is published, and the rule that turns the publication into one number.

Every entry of A has: name and address of the first source, the rule in words, and the program of that rule. B holds the second source, where one exists.
A reader takes a year and a month, so that the same line of code answers for 2027 and, in the rehearsal, for months that are already known."""
import calendar, csv, datetime as dt, gzip, io, json, re, statistics as st, time, urllib.parse, urllib.request, zipfile
UA = {"User-Agent": "open-measurement-log/1.0", "Accept": "*/*"}
def fetch(url, tries=2):
    if "//fred.stlouisfed.org/" in url:                    # this server answers curl and leaves Python's own client waiting
        import subprocess; return subprocess.run(["curl", "-sSfL", "--max-time", "40", url], check=True, capture_output=True).stdout
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=45) as r: b = r.read()
            return gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b
        except urllib.error.HTTPError as e:
            if e.code in (404, 410) or k == tries - 1: raise
            time.sleep(20 if e.code == 429 else 5)
        except Exception:
            if k == tries - 1: raise
            time.sleep(5)
T = lambda b: b.decode("utf-8-sig", "replace")
ym = lambda y, m: f"{y}-{m:02d}"
last = lambda y, m: calendar.monthrange(y, m)[1]
rows = lambda b: list(csv.DictReader(io.StringIO(T(b))))
enc = lambda s: urllib.parse.quote(s, safe=":/?&=,$'()+%*")
def ends(y, m): return f"{ym(y, m)}-01", f"{ym(y, m)}-{last(y, m)}"
def after(y, m): return (dt.date(y, m, last(y, m)) + dt.timedelta(1)).isoformat()
def total(v): return sum(v) if v else None
def mean(v, n=1): return st.mean(v) if len(v) >= n else None

# ---------- the rules, one function each: (what was received, year, month) -> number, or None while it is not published ----------
def ucdp(region=None):
    def f(b, y, m):
        R = [{k.strip("\ufeff \"").lower(): v for k, v in r.items() if k} for r in rows(b)]
        if R and "date_start" not in R[0]: raise KeyError("columns: " + " ".join(list(R[0])[:40]))
        v = [int(float(r["best"] or 0)) for r in R if (r["date_start"] or "")[:7] == ym(y, m) and region in (None, r["region"])]
        return total(v)
    return f
def gpr(b, y, m):
    import xlrd
    s = xlrd.open_workbook(file_contents=b).sheet_by_index(0); c = s.row_values(0).index("GPR")
    for r in range(1, s.nrows):
        d = s.cell_value(r, 0)
        if isinstance(d, float) and d > 1e4 and xlrd.xldate_as_tuple(d, 0)[:2] == (y, m) and s.cell_value(r, c) != "": return s.cell_value(r, c)
def italy(b, y, m):
    v = [x["individuals"] for x in json.loads(b)["data"]["timeseries"] if (x.get("data_date") or x.get("date") or time.strftime("%Y-%m-%d", time.gmtime(x["unix_timestamp"])))[:7] == ym(y, m)]; return total(v)
def ods_rows(b, sheet):
    import xml.etree.ElementTree as E
    t = "{urn:oasis:names:tc:opendocument:xmlns:table:1.0}"; x = E.fromstring(zipfile.ZipFile(io.BytesIO(b)).read("content.xml"))
    for tab in x.iter(t + "table"):
        if tab.get(t + "name") == sheet:
            for r in tab.iter(t + "table-row"):
                out = []
                for c in r.iter(t + "table-cell"): out += ["".join(c.itertext()).strip()] * min(8, int(c.get(t + "number-columns-repeated", 1)))
                yield out
def boats(b, y, m):
    v = {r[0]: int(r[1].replace(",", "")) for r in ods_rows(b, "SB_01") if len(r) > 1 and re.fullmatch(rf"\d\d/{m:02d}/{y}", r[0]) and re.fullmatch(r"[\d,]+", r[1])}
    return sum(v.values()) if len(v) == last(y, m) else None
def boats_csv(b, y, m):
    v = [int(r["migrants_arrived"]) for r in rows(b) if r["date"][:7] == ym(y, m) and r["migrants_arrived"]]; return sum(v) if len(v) == last(y, m) else None
def food(b, y, m):
    for l in T(b).splitlines():
        c = l.split(",")
        if c[0] == ym(y, m) and c[1]: return float(c[1])
def food_page(b, y, m):
    t = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", T(b))); h = re.search(rf"averaged ([\d.]+) points in {calendar.month_name[m]} {y}", t); return float(h.group(1)) if h else None
def twse(b, y, m):
    for r in csv.reader(io.StringIO(T(b))):
        if len(r) > 5 and r[2] == "2330" and r[1] == f"{y - 1911}{m:02d}": return int(r[5]) / 1000
def mops(b, y, m):
    t = b.decode("big5", "replace"); h = re.search(r"<td[^>]*>\s*2330\s*</td>(.*?)</tr>", t, re.S)
    if h: c = re.findall(r"<td[^>]*>(.*?)</td>", h.group(1), re.S); return int(re.sub(r"[^\d]", "", c[1])) / 1000
def atom(b, y, m): h = re.search(r"totalResults[^>]*>(\d+)<", T(b)); return int(h.group(1)) or None if h else None
def arxlist(b, y, m): h = re.search(r"Total of (\d+) entries", T(b)); return int(h.group(1)) if h else None
def arxiv(b, y, m):
    for l in T(b).splitlines():
        if l.startswith(ym(y, m)): return int(l.split(",")[1])
def kev(b, y, m): return total([1 for v in json.loads(b)["vulnerabilities"] if v["dateAdded"][:7] == ym(y, m)])
MON = {n: i for i, n in enumerate(calendar.month_abbr) if n}
def gcat(b, y, m, what="launches"):
    s = set(); n = 0
    for l in T(b).splitlines():
        c = l.split("\t")
        if len(c) < 19 or c[0][0] == "#": continue
        d = c[1].split()
        if len(d) < 2 or d[0] != str(y) or MON.get(d[1]) != m: continue
        s.add(c[0].strip()); n += c[3][:1] == "P" and c[18].strip()[1:2] == "S"
    return (len(s) if what == "launches" else n) or None
def gcat_sat(b, y, m): return gcat(b, y, m, "satellites")
def satcat(b, y, m): return total([1 for r in rows(b) if r["OBJECT_TYPE"] == "PAY" and r["LAUNCH_DATE"][:7] == ym(y, m)])
def count(b, y, m): return json.loads(b)["count"]
def cad(b, y, m): return int(json.loads(b)["total"])
def number(b, y, m): return int(T(b))
def lines(b, y, m): return len([l for l in T(b).splitlines() if l and l[0] != "#"])
def emsc_max(b, y, m):
    h, *t = [l.lstrip("#").split("|") for l in T(b).splitlines() if l]; k = [x.strip() for x in h].index("Magnitude"); return max(float(l[k]) for l in t)
def silso(b, y, m):
    for l in T(b).splitlines():
        x = [a.strip() for a in l.split(";")]
        if x[0] == str(y) and int(x[1]) == m: return float(x[3])
def swpc(b, y, m):
    for r in json.loads(b):
        if r["time-tag"] == ym(y, m) and r["ssn"] >= 0: return r["ssn"]
def eurostat(b, y, m):
    d = json.loads(b); i = d["dimension"]["time"]["category"]["index"].get(ym(y, m)); return d["value"].get(str(i)) if i is not None else None
def ecb_one(b, y, m):
    for r in rows(b):
        if r["TIME_PERIOD"] == ym(y, m) and r["OBS_VALUE"]: return float(r["OBS_VALUE"])
def fx(top, under):
    """Mean, over the days of the month on which both are published, of the rate of `top` to the euro divided by that of `under`."""
    def f(b, y, m):
        v = {}
        for r in rows(b):
            if r["TIME_PERIOD"][:7] == ym(y, m) and r["OBS_VALUE"]: v.setdefault(r["TIME_PERIOD"], {})[r["CURRENCY"]] = float(r["OBS_VALUE"])
        return mean([d[top] / (d[under] if under else 1) for d in v.values() if top in d and (not under or under in d)], 15)
    return f
def debt(b, y, m): d = [r for r in json.loads(b)["data"] if r["record_date"][:7] == ym(y, m)]; return float(max(d, key=lambda r: r["record_date"])["tot_pub_debt_out_amt"]) / 1e9 if d else None
def debt2(b, y, m):
    e = [(dt.datetime.strptime(x["effectiveDate"].rsplit(" ", 1)[0], "%B %d, %Y"), x["totalDebt"]) for x in json.loads(b)["entries"]]; e = [x for x in e if (x[0].year, x[0].month) == (y, m)]; return max(e)[1] / 1e9 if e else None
def ten(b, y, m): return mean([float(r["10 Yr"]) for r in rows(b) if r["Date"][-4:] == str(y) and int(r["Date"][:2]) == m and r["10 Yr"]], 15)
def fred(b, y, m):
    for l in T(b).splitlines()[1:]:
        a, v = l.split(",")[:2]
        if a[:7] == ym(y, m) and v not in ("", "."): return float(v)
def pink(name):
    def f(b, y, m):
        import openpyxl
        w = CACHE.setdefault(hash(b), None) or CACHE.update({hash(b): list(openpyxl.load_workbook(io.BytesIO(b), read_only=True, data_only=True)["Monthly Prices"].iter_rows(values_only=True))}) or CACHE[hash(b)]
        h = next(i for i, r in enumerate(w) if r and r[1] and "Crude oil" in str(r[1])); c = [str(x or "").strip() for x in w[h]].index(name)
        for r in w[h:]:
            if r[0] == f"{y}M{m:02d}" and isinstance(r[c], (int, float)): return float(r[c])
    return f
CACHE = {}
def imf(b, y, m):
    h = re.search(rf'TIME_PERIOD="{y}-M{m:02d}" OBS_VALUE="([\d.]+)"', T(b)); return float(h.group(1)) if h else None
def coinbase(b, y, m): v = {r[0]: r[4] for r in json.loads(b)}; return mean(list(v.values())) if len(v) == last(y, m) else None
def bitstamp(b, y, m): v = {r["timestamp"]: float(r["close"]) for r in json.loads(b)["data"]["ohlc"]}; return mean(list(v.values())) if len(v) == last(y, m) else None
def cboe(col):
    def f(b, y, m): return mean([float(r[col]) for r in rows(b) if r["DATE"][-4:] == str(y) and int(r["DATE"][:2]) == m], 15)
    return f
def jnto(b, y, m):
    import openpyxl
    w = CACHE.get(hash(b)) or CACHE.setdefault(hash(b), openpyxl.load_workbook(io.BytesIO(b), read_only=False, data_only=True))
    if str(y) not in w.sheetnames: return None
    col = None
    for r in w[str(y)].iter_rows(values_only=True):
        if f"{m}月" in r: col = r.index(f"{m}月")
        if str(r[0]).strip() == "総数" and col: v = r[col]; return int(v) if isinstance(v, (int, float)) and v else None
def goals_csv(b, y, m):
    n = 0; k = 0
    for part in b.split(b"\x1e"):
        for r in rows(part):
            d = (r.get("Date") or "").split("/")
            if len(d) == 3 and (int(d[2]) + (2000 if len(d[2]) == 2 else 0), int(d[1])) == (y, m) and r["FTHG"]: n += int(r["FTHG"]) + int(r["FTAG"]); k += 1
    return n if k else None
def goals_json(b, y, m):
    v = [sum(g["score"]["ft"]) for part in b.split(b"\x1e") for j in [json.loads(part)] for g in (j["matches"] if isinstance(j, dict) else j) if g["date"][:7] == ym(y, m) and isinstance(g.get("score"), dict) and g["score"].get("ft")]; return total(v)
def mlb(b, y, m): return total([s["stat"]["homeRuns"] for s in json.loads(b)["stats"][0]["splits"]])
def biorxiv(b, y, m):
    for v in json.loads(b).values():
        for x in v if isinstance(v, list) else []:
            if x.get("month") == ym(y, m): return int(x["new_papers"])
def views(b, y, m): v = json.loads(b)["items"]; return v[0]["views"] / 1e6 if v else None
def flu(b, y, m): return total([int(float(r["INF_ALL"])) for r in rows(b) if r["INF_ALL"]])
# once a year or now and then
def sipri(b, y, m):
    import openpyxl
    w = list(openpyxl.load_workbook(io.BytesIO(b), read_only=True, data_only=True)["Regional totals"].iter_rows(values_only=True)); r = next(r for r in w if r[0] == "World"); h = next(x for x in w if x[0] == "Region")
    c = max(i for i, x in enumerate(r) if isinstance(x, (int, float))); return r[c] if str(y - 1) in str(h[c]) else None
def weo(b, y, m): h = re.search(rf'TIME_PERIOD="{y}" OBS_VALUE="([-\d.]+)"', T(b)); return float(h.group(1)) if h else None
def refugees(b, y, m): v = [x["refugees"] for x in json.loads(b)["items"] if x["year"] == y - 1]; return int(v[0]) / 1e6 if v else None
def top500(b, y, m): h = re.search(rf"new Date\({y}, {m - 1}, 1\),\s*([\d.]+)", T(b)); return float(h.group(1)) / 1e9 if h else None
def eci(b, y, m): return max((float(r["eci"]) for r in rows(b) if r["eci"] and r["date"] and r["date"][:7] <= ym(y, m)), default=None)
def planets(b, y, m): return int(T(b).split()[1])
def hunger(b, y, m): v = [x["value"] for x in json.loads(b)["data"] if int(x["timePeriodStart"]) == y - 1]; return float(v[0]) if v else None
def malaria(b, y, m): v = [x["NumericValue"] for x in json.loads(b)["value"] if x["TimeDim"] == y - 1 and x["SpatialDim"] == "GLOBAL"]; return v[0] / 1000 if v else None
def wwc(b, y, m):
    r = json.loads(b)["Results"]; v = [(x["HomeTeamScore"], x["AwayTeamScore"]) for x in r]; return sum(a + c for a, c in v) if len(v) == 64 and all(a is not None and c is not None for a, c in v) else None
def strongest(b, y, m): return max(float(r["mag"]) for r in rows(b))
def nvidia(b, y, m):
    v = [x for x in json.loads(b)["units"]["USD"] if x["end"][:7] == ym(y, m) and 80 < (dt.date.fromisoformat(x["end"]) - dt.date.fromisoformat(x["start"])).days < 100]; return min(v, key=lambda x: x["filed"])["val"] / 1e9 if v else None

# ---------- addresses. A list of addresses is asked in turn and joined; a pair (page, pattern) means: ask the page, take the first link that fits, ask that ----------
def season(y, m): s = y if m >= 8 else y - 1; return s
FD = lambda y, m: [f"https://www.football-data.co.uk/mmz4281/{season(y, m) % 100:02d}{(season(y, m) + 1) % 100:02d}/{l}.csv" for l in ("E0", "D1", "SP1", "I1", "F1")]
OF = lambda y, m: [f"https://raw.githubusercontent.com/openfootball/football.json/master/{season(y, m)}-{(season(y, m) + 1) % 100:02d}/{l}.1.json" for l in ("en", "de", "es", "it", "fr")]
WB = lambda y, m: ("https://www.worldbank.org/en/research/commodity-markets", r'href="([^"]+CMO-Historical-Data-Monthly\.xlsx)"')
IMF = lambda k: lambda y, m: f"https://api.imf.org/external/sdmx/2.1/data/IMF.RES,PCPS/G001.{k}.USD.M?startPeriod=2010-01"
UTC = lambda y, m, d=1: int(dt.datetime(y, m, d, tzinfo=dt.timezone.utc).timestamp())
ECBX = lambda a: lambda y, m: f"https://data-api.ecb.europa.eu/service/data/EXR/D.{a}.EUR.SP00.A?startPeriod={ends(y, m)[0]}&endPeriod={ends(y, m)[1]}&format=csvdata"
ARX = lambda q: lambda y, m: f"https://export.arxiv.org/api/query?search_query={q}submittedDate:%5B{y}{m:02d}010000+TO+{y}{m:02d}{last(y, m)}2359%5D&max_results=1"
A = {
 "war": (lambda y, m: f"https://ucdp.uu.se/downloads/candidateged/GEDEvent_v{y % 100}_0_{m}.csv", ucdp()),
 "wareurope": (lambda y, m: f"https://ucdp.uu.se/downloads/candidateged/GEDEvent_v{y % 100}_0_{m}.csv", ucdp("Europe")),
 "gpr": (lambda y, m: "https://www.matteoiacoviello.com/gpr_files/data_gpr_export.xls", gpr),
 "italy": (lambda y, m: "https://data.unhcr.org/population/get/timeseries?widget_id=706022&geo_id=656&sv_id=100&population_group=4908&frequency=day&fromDate=2014-01-01", italy),
 "boats": (lambda y, m: ("https://www.gov.uk/api/content/government/publications/migrants-detected-crossing-the-english-channel-in-small-boats", r'"(https://assets\.publishing\.service\.gov\.uk/[^"]+time_series\.ods)"'), boats),
 "food": (lambda y, m: "https://www.fao.org/media/docs/worldfoodsituationlibraries/wfs-library/food_price_indices_data.csv", food),
 "tsmc": (lambda y, m: "https://mopsfin.twse.com.tw/opendata/t187ap05_L.csv", twse),
 "csai": (ARX("cat:cs.AI+AND+"), atom),
 "kev": (lambda y, m: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json", kev),
 "launches": (lambda y, m: "https://planet4589.org/space/gcat/tsv/derived/launchlog.tsv", gcat),
 "satellites": (lambda y, m: "https://celestrak.org/pub/satcat.csv", satcat),
 "asteroids": (lambda y, m: f"https://ssd-api.jpl.nasa.gov/cad.api?dist-max=1LD&date-min={ends(y, m)[0]}&date-max={after(y, m)}&limit=1", cad),
 "quakes": (lambda y, m: f"https://earthquake.usgs.gov/fdsnws/event/1/count?starttime={ends(y, m)[0]}&endtime={after(y, m)}&minmagnitude=5", number),
 "sunspots": (lambda y, m: "https://www.sidc.be/SILSO/INFO/snmtotcsv.php", silso),
 "euroinflation": (lambda y, m: "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/prc_hicp_minr?geo=EA&coicop18=TOTAL&unit=RCH_A&sinceTimePeriod=2010-01&format=JSON", eurostat),
 "debt": (lambda y, m: f"https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v2/accounting/od/debt_to_penny?fields=record_date,tot_pub_debt_out_amt&filter=record_date:gte:{ends(y, m)[0]},record_date:lte:{ends(y, m)[1]}&sort=-record_date", debt),
 "tenyear": (lambda y, m: f"https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/{y}/{y}{m:02d}?type=daily_treasury_yield_curve&field_tdr_date_value_month={y}{m:02d}&page&_format=csv", ten),
 "yen": (ECBX("JPY+USD"), fx("JPY", "USD")), "eurodollar": (ECBX("USD"), fx("USD", None)),
 "gold": (WB, pink("Gold")), "copper": (WB, pink("Copper")), "wheat": (WB, pink("Wheat, US HRW")), "brent": (WB, pink("Crude oil, Brent")), "coffee": (WB, pink("Coffee, Arabica")), "rice": (WB, pink("Rice, Thai 5%")), "aluminium": (WB, pink("Aluminum")), "cocoa": (WB, pink("Cocoa")),
 "bitcoin": (lambda y, m: f"https://api.exchange.coinbase.com/products/BTC-USD/candles?granularity=86400&start={ends(y, m)[0]}T00:00:00Z&end={ends(y, m)[1]}T00:00:00Z", coinbase),
 "vix": (lambda y, m: "https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv", cboe("CLOSE")),
 "stocks": (lambda y, m: "https://cdn.cboe.com/api/global/us_indices/daily_prices/SPX_History.csv", cboe("SPX")),
 "visitors": (lambda y, m: ("https://www.jnto.go.jp/statistics/data/visitors-statistics/", r'href="(/statistics/data/_files/[^"]+\.xlsx)"'), jnto),
 "goals": (FD, goals_csv),
 "homers": (lambda y, m: f"https://statsapi.mlb.com/api/v1/teams/stats?stats=byDateRange&group=hitting&season={y}&sportIds=1&gameType=R&startDate={ends(y, m)[0]}&endDate={ends(y, m)[1]}", mlb),
 "arxiv": (lambda y, m: "https://arxiv.org/stats/get_monthly_submissions", arxiv),
 "biorxiv": (lambda y, m: "https://api.biorxiv.org/sum/m", biorxiv),
 "views": (lambda y, m: f"https://wikimedia.org/api/rest_v1/metrics/pageviews/aggregate/all-projects/all-access/user/monthly/{y}{m:02d}0100/{after(y, m).replace('-', '')}00", views),
 "flu": (lambda y, m: enc(f"https://xmart-api-public.who.int/FLUMART/VIW_FNT?$filter=ISO_WEEKSTARTDATE ge {ends(y, m)[0]} and ISO_WEEKSTARTDATE le {ends(y, m)[1]}&$select=INF_ALL&$format=csv"), flu),
 "arms": (lambda y, m: ("https://www.sipri.org/databases/milex", r'href="([^"]+SIPRI-Milex-data[^"]+\.xlsx)"'), sipri),
 "growth": (lambda y, m: f"https://api.imf.org/external/sdmx/2.1/data/IMF.RES,WEO,/G001.NGDP_RPCH.A?startPeriod={y}&endPeriod={y}", weo),
 "refugees": (lambda y, m: f"https://api.unhcr.org/population/v1/population/?yearFrom={y - 1}&yearTo={y - 1}", refugees),
 "top500": (lambda y, m: "https://www.top500.org/statistics/perfdevel/", top500),
 "eci": (lambda y, m: "https://epoch.ai/data/eci_scores.csv", eci),
 "planets": (lambda y, m: "https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=select+count(*)+as+n+from+pscomppars&format=csv", planets),
 "hunger": (lambda y, m: "https://unstats.un.org/SDGAPI/v1/sdg/Series/Data?seriesCode=SN_ITK_DEFCN&areaCode=1&pageSize=50", hunger),
 "malaria": (lambda y, m: enc("https://ghoapi.azureedge.net/api/MALARIA_EST_DEATHS?$filter=SpatialDim eq 'GLOBAL'"), malaria),
 "womensworldcup": (lambda y, m: f"https://api.fifa.com/api/v3/calendar/matches?idCompetition=103&idSeason={ {2027: 289120, 2023: 285026}.get(y, 289120)}&count=200&language=en", wwc),
 "strongest": (lambda y, m: f"https://earthquake.usgs.gov/fdsnws/event/1/query?format=csv&starttime={y}-01-01&endtime={y + 1}-01-01&minmagnitude=7", strongest),
 "major": (lambda y, m: f"https://earthquake.usgs.gov/fdsnws/event/1/count?starttime={y}-01-01&endtime={y + 1}-01-01&minmagnitude=7", number),
 "nvidia": (lambda y, m: "https://data.sec.gov/api/xbrl/companyconcept/CIK0001045810/us-gaap/Revenues.json", nvidia),
}
B = {
 "food": (lambda y, m: "https://www.fao.org/worldfoodsituation/foodpricesindex/en/", food_page),
 "boats": (lambda y, m: "https://raw.githubusercontent.com/datasets/uk-small-boat-arrivals/main/data/small-boat-arrivals-daily.csv", boats_csv),
 "tsmc": (lambda y, m: f"https://mopsov.twse.com.tw/nas/t21/sii/t21sc03_{y - 1911}_{m}_0.html", mops),
 "csai": (lambda y, m: f"https://arxiv.org/list/cs.AI/{ym(y, m)}?skip=0&show=25", arxlist),
 "kev": (lambda y, m: "https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json", kev),
 "launches": (lambda y, m: f"https://ll.thespacedevs.com/2.3.0/launches/previous/?net__gte={ends(y, m)[0]}&net__lt={after(y, m)}&include_suborbital=false&limit=1&mode=list", count),
 "satellites": (lambda y, m: "https://planet4589.org/space/gcat/tsv/derived/launchlog.tsv", gcat_sat),
 "strongest": (lambda y, m: f"https://www.seismicportal.eu/fdsnws/event/1/query?format=text&starttime={y}-01-01&endtime={y + 1}-01-01&minmagnitude=7&limit=20000", emsc_max),
 "major": (lambda y, m: f"https://www.seismicportal.eu/fdsnws/event/1/query?format=text&starttime={y}-01-01&endtime={y + 1}-01-01&minmagnitude=7&limit=20000", lines),
 "quakes": (lambda y, m: f"https://www.seismicportal.eu/fdsnws/event/1/query?format=text&starttime={ends(y, m)[0]}&endtime={after(y, m)}&minmagnitude=5&limit=20000", lines),
 "sunspots": (lambda y, m: "https://services.swpc.noaa.gov/json/solar-cycle/observed-solar-cycle-indices.json", swpc),
 "euroinflation": (lambda y, m: "https://data-api.ecb.europa.eu/service/data/HICP/M.U2.N.000000.4D0.ANR?startPeriod=2010-01&format=csvdata", ecb_one),
 "debt": (lambda y, m: f"https://www.treasurydirect.gov/NP_WS/debt/search?startdate={ends(y, m)[0]}&enddate={ends(y, m)[1]}&format=json", debt2),
 "tenyear": (lambda y, m: "https://fred.stlouisfed.org/graph/fredgraph.csv?id=GS10&cosd=2015-01-01", fred),
 "vix": (lambda y, m: "https://fred.stlouisfed.org/graph/fredgraph.csv?id=VIXCLS&cosd=2015-01-01&fq=Monthly&fam=avg", fred),
 "stocks": (lambda y, m: "https://fred.stlouisfed.org/graph/fredgraph.csv?id=SP500&cosd=2017-02-01&fq=Monthly&fam=avg", fred),
 "eurodollar": (lambda y, m: "https://fred.stlouisfed.org/graph/fredgraph.csv?id=EXUSEU&cosd=2015-01-01", fred),
 "yen": (lambda y, m: "https://fred.stlouisfed.org/graph/fredgraph.csv?id=EXJPUS&cosd=2015-01-01", fred),
 "gold": (IMF("PGOLD"), imf), "copper": (IMF("PCOPP"), imf), "wheat": (IMF("PWHEAMT"), imf), "brent": (lambda y, m: "https://fred.stlouisfed.org/graph/fredgraph.csv?id=MCOILBRENTEU&cosd=2010-01-01", fred), "coffee": (IMF("PCOFFOTM"), lambda b, y, m: (lambda v: v if v is None else v * .0220462262)(imf(b, y, m))), "rice": (IMF("PRICENPQ"), imf), "aluminium": (IMF("PALUM"), imf), "cocoa": (IMF("PCOCO"), imf),
 "bitcoin": (lambda y, m: f"https://www.bitstamp.net/api/v2/ohlc/btcusd/?step=86400&limit={last(y, m)}&start={UTC(y, m)}", bitstamp),
 "goals": (OF, goals_json),
 "arxiv": (ARX(""), atom),
}
def ask(place):
    """What the source answers, as received, with the address that was really asked."""
    if isinstance(place, list): return b"\x1e".join(fetch(u) for u in place), " ".join(place)
    if isinstance(place, tuple):
        page, pat = place; t = fetch(page).decode("utf-8", "replace").replace("\\/", "/"); h = re.search(pat, t)
        if not h: raise ValueError("no link that fits on " + page)
        u = urllib.parse.urljoin(page, h.group(1)); return fetch(u), u
    return fetch(place), place
def read(key, y, m, second=False, keep={}):
    place, rule = (B if second else A)[key]; p = place(y, m); k = json.dumps(p)
    if k not in keep: keep[k] = ask(p)
    b, u = keep[k]; return rule(b, y, m), b, u
