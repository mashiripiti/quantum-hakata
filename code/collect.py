"""Reads the answers when they fall due. Each source is read once, on or after its reading date; later revisions are ignored.
This program is blind: it opens the order of the questions and never the falls. The answer of every source is kept, with its fingerprint, in results/raw/.
Series read by machine: see source(). The others (the yearly reports, the two tournaments, the levels of Lake Kariba and Lake Mead, world
trade, the launches, the chip maker's sales, the mood index) have no plain data file. When they fall due they are listed in results/reading_sheet.csv,
which holds no falls. Two readers fill in the value separately; it goes into results/readings.csv with a link, in a public commit."""
import calendar, csv, datetime, gzip, hashlib, json, os, re, sys, urllib.request
from bands import HERE
R = os.path.join(HERE, "../results/readings.csv")
FRED = dict(maize="PMAIZMTUSDM",copper="PCOPPUSDM",rice="PRICENPQUSDM",wheat="PWHEAMTUSDM",allcom="PALLFNFINDEXM",rand="EXSFUS",yen="EXJPUS",
  brent="MCOILBRENTEU",usgas="MHHNGSP",bitcoin="CBBTCUSD",vix="VIXCLS",gepu="GEPUCURRENT",tenyear="GS10")
ROUND = dict(copper=0,bitcoin=0,maize=1,rice=1,wheat=1,yen=1,gepu=1,rand=2,brent=2,usgas=2,vix=2,allcom=2,tenyear=2)
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "open-measurement-log/1.0"}), timeout=60).read().decode()
def span(m): e = calendar.monthrange(2027, m)[1]; n = datetime.date(2027, m, e) + datetime.timedelta(1); return f"2027-{m:02d}-01", f"2027-{m:02d}-{e}", n.isoformat()
def fred(s, m):
    u = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={FRED[s]}&cosd=2027-01-01" + ("&fq=Monthly&fam=avg" if s in ("bitcoin", "vix") else "")
    return u, lambda t: p_fred(t, m, ROUND.get(s, 3))
def p_fred(t, m, dec, y=2027):
    for a, b in (l.split(",")[:2] for l in t.strip().splitlines()[1:]):
        if a.startswith(f"{y}-{m:02d}") and b.strip() not in ("", "."): return round(float(b), dec)
def p_cpi(t, m, y=2027):
    v = {a[:7]: float(b) for a, b in (l.split(",")[:2] for l in t.strip().splitlines()[1:]) if b.strip() not in ("", ".")}
    a, b = v.get(f"{y}-{m:02d}"), v.get(f"{y-1}-{m:02d}"); return round(100 * (a / b - 1), 2) if a and b else None
def p_co2(t, m, y=2027):
    for l in t.splitlines():
        if l.startswith(f"{y}-{m:02d}-01"): return round(float(l.split(",")[1]), 2)
def p_ice(t, m, y=2027):
    for l in t.splitlines():
        x = [a.strip() for a in l.split(",")]
        if x[0] == str(y) and int(x[1]) == m and float(x[4]) > 0: return float(x[4])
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
    "co2": (f"https://erddap.gml.noaa.gov/erddap/tabledap/greenhouse_gases_co2_trends_monthly_mlo.csv0?time,average&time>=2027-01-01", lambda t: p_co2(t, m)),
    "inflation": ("https://fred.stlouisfed.org/graph/fredgraph.csv?id=CPIAUCSL&cosd=2026-01-01", lambda t: p_cpi(t, m)),
    "arctic": (f"https://noaadata.apps.nsidc.org/NOAA/G02135/north/monthly/data/N_{m:02d}_extent_v4.0.csv", lambda t: p_ice(t, m)),
    "antarctic": (f"https://noaadata.apps.nsidc.org/NOAA/G02135/south/monthly/data/S_{m:02d}_extent_v4.0.csv", lambda t: p_ice(t, m)),
    "biorxiv": ("https://api.biorxiv.org/sum/m", lambda t: next((int(x["new_papers"]) for x in next(v for v in json.loads(t).values() if isinstance(v, list) and v and "new_papers" in v[0]) if x["month"] == f"2027-{m:02d}"), None)),
    "gistemp": ("https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.txt", lambda t: p_gis(t, m)),
    "sunspots": ("https://www.sidc.be/SILSO/INFO/snmtotcsv.php", lambda t: p_sun(t, m)),
    "arxiv": ("https://arxiv.org/stats/get_monthly_submissions", lambda t: p_arx(t, m)),
    "quakes": (f"https://earthquake.usgs.gov/fdsnws/event/1/count?starttime={a}&endtime={nxt}&minmagnitude=5", lambda t: int(t)),
    "asteroids": (f"https://ssd-api.jpl.nasa.gov/cad.api?dist-max=1LD&date-min={a}&date-max={z}&limit=1", lambda t: int(json.loads(t)["total"])),
    "enwiki": (f"https://wikimedia.org/api/rest_v1/metrics/edited-pages/new/en.wikipedia/user/content/monthly/{k(a)}/{k(nxt)}", lambda t: json.loads(t)["items"][0]["results"][0]["new_pages"]),
    }.get(s)
def keep(i, t):
    """The source's answer as it was received, and its SHA-256."""
    b = t.encode(); os.makedirs(HERE + "/../results/raw", exist_ok=True); open(f"{HERE}/../results/raw/{i}.gz", "wb").write(gzip.compress(b, mtime=0)); return hashlib.sha256(b).hexdigest()
def main(today):
    if not os.path.exists(HERE + "/../locked/picked.json"): return print("Nothing picked yet.")
    pool = {q["id"]: q for q in json.load(open(HERE + "/../pool/pool.json"))}; order = json.load(open(HERE + "/../locked/picked.json"))["order"]
    new = not os.path.exists(R); done = set() if new else {int(x["id"]) for x in csv.DictReader(open(R))}
    sheet = []
    with open(R, "a", newline="") as f:
        w = csv.writer(f)
        if new: w.writerow(["id", "value", "read_on", "evidence", "sha256", "reader"])
        for i in order:
            q = pool[i]
            if i in done or q["read"] > today: continue
            src = source(q["series"], q["month"])
            if not src: sheet.append([i, q["question"], q["unit"], q["closes"], q["read"], q["source"], q["link"]]); continue
            try: t = get(src[0]); v = src[1](t)
            except Exception as e: print("not yet:", i, q["series"], e); continue
            if v is None: print("not published yet:", i, q["question"]); continue
            w.writerow([i, v, today, src[0], keep(i, t), "machine"]); print("read", i, v)
    with open(os.path.dirname(R) + "/reading_sheet.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["id", "question", "unit", "closes", "reading_date", "source", "link"]); w.writerows(sheet)
    print(len(sheet), "questions due for two readers: results/reading_sheet.csv")
def selftest():
    assert p_fred("observation_date,EXSFUS\n2027-01-01,16.2249\n2027-02-01,.\n", 1, 2) == 16.22 and p_fred("observation_date,X\n2027-02-01,.\n", 2, 2) is None
    assert p_gis("Year   Jan  Feb\n2027   151 ****\n", 1) == 1.51 and p_gis("2027   151 ****\n", 2) is None
    assert p_cpi("observation_date,CPIAUCSL\n2025-11-01,325.063\n2026-11-01,337.196\n2025-10-01,.\n2026-10-01,337.476", 11, 2026) == 3.73 and p_cpi("a,b\n2025-10-01,.\n2026-10-01,337.476", 10, 2026) is None
    assert p_co2("2026-10-01T00:00:00Z,426.69\n2026-11-01T00:00:00Z,429.18", 11, 2026) == 429.18 and p_co2("", 1) is None
    assert p_ice("year, mo, source_dataset, region, extent, area\n2026, 11, NSIDC-0081, N, 8.93, 7.9\n2027, 11, NSIDC-0081, N, -9999, -9999", 11, 2026) == 8.93
    # lines copied from the live sources on 31 December 2026
    assert p_fred("observation_date,PRICENPQUSDM\n2026-10-01,460.1363636364000\n2026-11-01,438.5238095238000", 11, 1, 2026) == 438.5
    assert p_fred("observation_date,VIXCLS\n2026-10-01,16.90\n2026-11-01,\n", 11, 2, 2026) is None
    assert p_sun("2011;11;2011.874; 139.1;  9.9;  434;1\n2011;12;2011.958; 109.3;  8.4;  361;1", 12, 2011) == 109.3
    assert p_arx("month,submissions\n2026-09-01,40363\n2026-10-01,42152", 10, 2026) == 42152
    get2 = lambda k, t: source(k, 1)[1](t)
    assert get2("quakes", "113") == 113 and get2("asteroids", '{"signature":{"version":"1.5"},"count":1,"total":13}') == 13
    assert get2("enwiki", '{"items":[{"project":"en.wikipedia","results":[{"timestamp":"2026-11-01T00:00:00.000Z","new_pages":16006}]}]}') == 16006
    pool = json.load(open(HERE + "/../pool/pool.json")); by_machine = sum(source(q["series"], q["month"]) is not None for q in pool)
    print("parsers PASS;", by_machine, "of", len(pool), "questions are read by machine")
if __name__ == "__main__":
    selftest() if "--selftest" in sys.argv else main(datetime.date.today().isoformat())
