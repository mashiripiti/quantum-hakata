"""The pick. A pulse of the NIST beacon, one that did not exist when these files went public, puts the 300 questions in random order.
The question in place i is answered by shot i of the throw. Within each month the first few in that order form the display set of 100.
Which pulse is settled by the hour the files went public, as GitHub's own log records it: see SLOTS."""
import datetime as D, hashlib, json, os, sys, urllib.error, urllib.request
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
    return sorted((q["id"] for q in pool), key=lambda i: hashlib.sha256(f"{value}|{i}".encode()).hexdigest())      # the question in place 1 is the first, and so on

def display(order, pool):
    month = {q["id"]: q["month"] for q in pool}
    return [i for m in range(1, 13) for i in sorted([i for i in order if month[i] == m][:QUOTA[m]])]

def control(value):
    """The control arm: 300 falls by an ordinary calculation, from the same public pulse, so that nobody chooses them and anyone can repeat them."""
    return [1 + int(hashlib.sha256(f"control|{value}|{i}".encode()).hexdigest(), 16) % 16 for i in range(1, 301)]

def get(u):
    h = {"User-Agent": "quantum-hakata"}; key = os.environ.get("GITHUB_TOKEN")
    if key and u.startswith("https://api.github.com/"): h["Authorization"] = "Bearer " + key   # shared machines soon run out of anonymous requests
    return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=h), timeout=30))
def when(s): return D.datetime.fromisoformat(s.replace("Z", "+00:00"))
def raw(repo, commit):
    u = f"https://raw.githubusercontent.com/{repo}/{commit}/locked/SHA256SUMS"
    try: return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "quantum-hakata"}), timeout=30).read().decode()
    except urllib.error.HTTPError: return ""
def went_public():
    """The hour at which GitHub first received these very fingerprints, by GitHub's clock and not by the date written in a commit.
    A later version cannot borrow the hour of an earlier one: any change to a locked file changes the fingerprints."""
    repo = os.environ.get("GITHUB_REPOSITORY")
    if not repo: raise SystemExit("Only GitHub's log can say when these files went public, so nothing is picked here.")
    api = f"https://api.github.com/repos/{repo}/"; mine = open(L + "SHA256SUMS").read(); ev = [e for p in (1, 2, 3) for e in get(f"{api}events?per_page=100&page={p}")]
    opened = [when(e["created_at"]) for e in ev if e["type"] == "PublicEvent"]
    came = [(when(e["created_at"]), e["payload"].get("head")) for e in ev if e["type"] == "PushEvent" and e["payload"].get("ref") == "refs/heads/main"]
    came += [(when(r["created_at"]), r["head_sha"]) for r in get(f"{api}actions/runs?event=push&branch=main&per_page=100")["workflow_runs"]]     # the same pushes, seen by another part of GitHub
    first = None
    for t, commit in sorted(came, reverse=True):       # from the newest back, for as long as the fingerprints are the same
        if not commit or raw(repo, commit) != mine: break
        first = t
    if not first or not opened: raise SystemExit("GitHub's log does not yet show these files as public, so nothing is picked.")
    return max([first] + opened)    # if they were ever hidden again, only the last time counts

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
    order = pick(value, pool); json.dump({"source": src, "files_public_since": public.isoformat(), "value": value, "order": order, "display": display(order, pool), "control": control(value)}, open(out, "w"), indent=1); print(src)
