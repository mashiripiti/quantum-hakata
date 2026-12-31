"""Reads the answers when they fall due. Each source is read once, on or after its reading date; later revisions are ignored.
Series read by machine: see READ. Everything else (races, finals, Lake Kariba, Lake Mead, bioRxiv, the mood index) is entered by hand
in results/readings.csv with a link, and checked by a second person or a second source."""
import calendar, csv, datetime, json, os, re, sys, urllib.request
from bands import HERE
R = os.path.join(HERE, "../results/readings.csv")
FRED = dict(cocoa="PCOCOUSDM",coffee="PCOFFOTMUSDM",maize="PMAIZMTUSDM",copper="PCOPPUSDM",rice="PRICENPQUSDM",tea="PTEAUSDM",sugar="PSUGAISAUSDM",
  uranium="PURANUSDM",rand="EXSFUS",yen="EXJPUS",pound="EXUSUK",rupee="EXINUS",real="EXBZUS",bananas="APU0000711211",eggs="APU0000708111",
  coffeelb="APU0000717311",power="APU000072610",brent="MCOILBRENTEU",usgas="MHHNGSP",bitcoin="CBBTCUSD",vix="VIXCLS")
ROUND = dict(cocoa=0,copper=0,bitcoin=0,coffee=1,maize=1,rice=1,tea=1,yen=1,sugar=2,uranium=2,rand=2,rupee=2,brent=2,usgas=2,vix=2)
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "open-measurement-log/1.0"}), timeout=60).read().decode()
def span(m): e = calendar.monthrange(2027, m)[1]; n = datetime.date(2027, m, e) + datetime.timedelta(1); return f"2027-{m:02d}-01", f"2027-{m:02d}-{e}", n.isoformat()
def fred(s, m):
    u = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={FRED[s]}&cosd=2027-01-01" + ("&fq=Monthly&fam=avg" if s in ("bitcoin", "vix") else "")
    return u, lambda t: p_fred(t, m, ROUND.get(s, 3))
def p_fred(t, m, dec, y=2027):
    for a, b in (l.split(",")[:2] for l in t.strip().splitlines()[1:]):
        if a.startswith(f"{y}-{m:02d}") and b.strip() not in ("", "."): return round(float(b), dec)
def p_met(t, m, y=2027):
    for l in t.splitlines():
        x = l.split()
        if x and x[0] == str(y) and len(x) > m and float(x[m]) > -90: return float(x[m])
def p_gis(t, m, y=2027):
    for l in t.splitlines():
        x = l.split()
        if x and x[0] == str(y) and len(x) > m and re.fullmatch(r"-?\d+", x[m]): return int(x[m]) / 100
def p_sun(t, m, y=2027):
    for l in t.splitlines():
        x = [a.strip() for a in l.split(";")]
        if x[0] == str(y) and int(x[1]) == m: return float(x[3])
def p_arx(t, m, y=2027):
    for l in t.splitlines():
        if l.startswith(f"{y}-{m:02d}"): return int(l.split(",")[1])
def source(s, m):
    a, z, nxt = span(m); k = lambda d: d.replace("-", "")
    if s in FRED: return fred(s, m)
    return {
    "cet": ("https://www.metoffice.gov.uk/hadobs/hadcet/data/meantemp_monthly_totals.txt", lambda t: p_met(t, m)),
    "ewp": ("https://www.metoffice.gov.uk/hadobs/hadukp/data/monthly/HadEWP_monthly_totals.txt", lambda t: p_met(t, m)),
    "gistemp": ("https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.txt", lambda t: p_gis(t, m)),
    "sunspots": ("https://www.sidc.be/SILSO/INFO/snmtotcsv.php", lambda t: p_sun(t, m)),
    "arxiv": ("https://arxiv.org/stats/get_monthly_submissions", lambda t: p_arx(t, m)),
    "quakes": (f"https://earthquake.usgs.gov/fdsnws/event/1/count?starttime={a}&endtime={nxt}&minmagnitude=5", lambda t: int(t)),
    "asteroids": (f"https://ssd-api.jpl.nasa.gov/cad.api?dist-max=1LD&date-min={a}&date-max={z}&limit=1", lambda t: int(json.loads(t)["total"])),
    "enwiki": (f"https://wikimedia.org/api/rest_v1/metrics/edited-pages/new/en.wikipedia/user/content/monthly/{k(a)}/{k(nxt)}", lambda t: json.loads(t)["items"][0]["results"][0]["new_pages"]),
    "wikizim": (f"https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/all-access/user/Zimbabwe/monthly/{k(a)}00/{k(z)}00", lambda t: json.loads(t)["items"][0]["views"]),
    }.get(s)
def main(today):
    if not os.path.exists(HERE + "/../locked/picked.json"): return print("Nothing picked yet.")
    pool = {q["id"]: q for q in json.load(open(HERE + "/../pool/pool.json"))}; order = json.load(open(HERE + "/../locked/picked.json"))["order"]
    new = not os.path.exists(R); done = set() if new else {int(x["id"]) for x in csv.DictReader(open(R))}
    with open(R, "a", newline="") as f:
        w = csv.writer(f)
        if new: w.writerow(["id", "value", "read_on", "evidence"])
        for i in order:
            q = pool[i]
            if i in done or q["read"] > today: continue
            src = source(q["series"], q["month"])
            if not src: print("BY HAND:", i, q["question"], q["link"]); continue
            try: v = src[1](get(src[0]))
            except Exception as e: print("not yet:", i, q["series"], e); continue
            if v is None: print("not published yet:", i, q["question"]); continue
            w.writerow([i, v, today, src[0]]); print("read", i, v)
def selftest():
    assert p_fred("observation_date,EXSFUS\n2027-01-01,16.2249\n2027-02-01,.\n", 1, 2) == 16.22 and p_fred("observation_date,X\n2027-02-01,.\n", 2, 2) is None
    assert p_met("Year Jan Feb\n2026 4.4 7.2\n2027 5.1 -99.9\n", 1) == 5.1 and p_met("2027 5.1 -99.9\n", 2) is None
    assert p_gis("Year   Jan  Feb\n2027   151 ****\n", 1) == 1.51 and p_gis("2027   151 ****\n", 2) is None
    assert p_sun("2027;01;2027.042;  56.1;  9.1; 900;0\n", 1) == 56.1 and p_arx("month,submissions,historical_delta\n2027-01,30111,0\n", 1) == 30111
    # lines copied from the live sources on 31 December 2026
    assert p_fred("observation_date,APU0000708111\n2026-09-01,2.272\n2026-10-01,2.320\n2026-11-01,2.301", 11, 3, 2026) == 2.301
    assert p_fred("observation_date,PRICENPQUSDM\n2026-10-01,460.1363636364000\n2026-11-01,438.5238095238000", 11, 1, 2026) == 438.5
    assert p_fred("observation_date,VIXCLS\n2026-10-01,16.90\n2026-11-01,\n", 11, 2, 2026) is None
    cet = "  2026    4.4    7.2    8.2   10.4   13.6   17.4   19.5   18.6   16.2   11.9    5.8  -99.9 -99.90"; assert p_met(cet, 11, 2026) == 5.8 and p_met(cet, 12, 2026) is None
    ewp = "  2026  144.0  123.3   48.8   20.6   43.6   69.4    6.5   62.9   51.7  111.8  101.6  -99.9  -99.9"; assert p_met(ewp, 7, 2026) == 6.5 and p_met(ewp, 12, 2026) is None
    assert p_sun("2011;11;2011.874; 139.1;  9.9;  434;1\n2011;12;2011.958; 109.3;  8.4;  361;1", 12, 2011) == 109.3
    assert p_arx("month,submissions\n2026-09-01,40363\n2026-10-01,42152", 10, 2026) == 42152
    get2 = lambda k, t: source(k, 1)[1](t)
    assert get2("quakes", "113") == 113 and get2("asteroids", '{"signature":{"version":"1.5"},"count":1,"total":13}') == 13
    assert get2("wikizim", '{"items":[{"article":"Zimbabwe","timestamp":"2026110100","views":96596}]}') == 96596
    assert get2("enwiki", '{"items":[{"project":"en.wikipedia","results":[{"timestamp":"2026-11-01T00:00:00.000Z","new_pages":16006}]}]}') == 16006
    assert all(source(s, m) for s in ("cocoa", "quakes", "wikizim", "asteroids") for m in range(1, 13)); print("parsers PASS on lines copied from the live sources; NASA GISTEMP on a made-up line only")
if __name__ == "__main__":
    selftest() if "--selftest" in sys.argv else main(datetime.date.today().isoformat())
