"""One machine picks. A pulse of the NIST beacon, one that did not exist when these files went public, chooses 100 of the 300 questions.
Which pulse is settled by the hour the files went public, as GitHub's own log records it: see SLOTS."""
import datetime as D, hashlib, json, os, sys, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); L = os.path.join(HERE, "../locked/")
UTC = D.timezone.utc
SLOTS = [D.datetime(2027, 1, 1, 6, tzinfo=UTC)] + [D.datetime(2027, 1, d, 18, tzinfo=UTC) for d in range(1, 8)]   # 06:00 on 1 January, else the next 18:00, up to 7 January
NOTICE = D.timedelta(minutes=30)          # the files must have been public for at least this long before the pulse
WAIT = D.timedelta(hours=1)               # with no NIST pulse an hour later, drand picks for the same moment
GENESIS, PERIOD = 1692803367, 3           # drand quicknet
QUOTA = {m: 9 if m <= 4 else 8 for m in range(1, 13)}

def slot(public):
    for s in SLOTS:
        if public + NOTICE <= s: return s
    raise SystemExit("Public too late for every pulse in the rules. Set new ones and lock again.")

def pick(value, pool):
    out = []
    for m in range(1, 13):
        ids = [q["id"] for q in pool if q["month"] == m]
        ids.sort(key=lambda i: hashlib.sha256(f"{value}|{i}".encode()).hexdigest())
        out += sorted(ids[:QUOTA[m]])
    return out                      # question 1 of the throw is out[0], and so on

def get(u):
    h = {"User-Agent": "quantum-hakata"}; key = os.environ.get("GITHUB_TOKEN")
    if key and u.startswith("https://api.github.com/"): h["Authorization"] = "Bearer " + key   # shared machines soon run out of anonymous requests
    return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=h), timeout=30))
def when(s): return D.datetime.fromisoformat(s.replace("Z", "+00:00"))
def went_public():
    repo = os.environ.get("GITHUB_REPOSITORY"); t = []
    if repo: t = [when(e["created_at"]) for e in get(f"https://api.github.com/repos/{repo}/events?per_page=100") if e["type"] == "PublicEvent"]
    if not t: raise SystemExit("GitHub's log does not show these files as public, so nothing is picked.")
    return max(t)                   # if they were ever hidden again, only the last time counts

def value_at(s, now):
    ms = int(s.timestamp()) * 1000; stamp = s.strftime("%Y-%m-%dT%H:%M:%S.000Z")
    try:
        p = get(f"https://beacon.nist.gov/beacon/2.0/pulse/time/{ms}")["pulse"]
        if p["timeStamp"] == stamp: return p["outputValue"], f"NIST beacon chain {p['chainIndex']} pulse {p['pulseIndex']}, {stamp}"
        print("NIST gave another time:", p["timeStamp"])
    except Exception as e: print("NIST:", e)
    if now < s + WAIT: raise SystemExit("No exact NIST pulse yet. Run again an hour after its time for the stand-in.")
    n = (int(s.timestamp()) - GENESIS) // PERIOD + 1; d = get(f"https://api.drand.sh/v2/beacons/quicknet/rounds/{n}"); assert d["round"] == n
    return d["signature"], f"drand quicknet round {n}, for {stamp}"

if __name__ == "__main__":
    out = L + "picked.json"
    if os.path.exists(out): print("Already picked. There is only one pick."); sys.exit()
    public = went_public(); s = slot(public); now = D.datetime.now(UTC)
    if now < s: print(f"Public since {public:%d %B %H:%M} UTC. The pick is the pulse of {s:%d %B %H:%M} UTC, which has not come yet."); sys.exit()
    value, src = value_at(s, now); pool = json.load(open(HERE + "/../pool/pool.json"))
    json.dump({"source": src, "files_public_since": public.isoformat(), "value": value, "order": pick(value, pool)}, open(out, "w"), indent=1); print(src)
