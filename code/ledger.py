"""The public ledger. After every step a numbered entry records the fingerprint of every file, what set the step off, and the fingerprint
of the entry before it, so that no entry can be changed or slipped in later without breaking all that follow. Each entry is then stamped
by OpenTimestamps, which ties it to the Bitcoin blockchain, for nothing and without an account.
  python3 ledger.py "What happened"     adds an entry, if any file changed, and asks for its stamp
  python3 ledger.py --upgrade           collects the stamps that Bitcoin has confirmed by now (usually a few hours later)
  python3 ledger.py --check             checks the whole chain against itself and against the files"""
import datetime as D, glob, hashlib, json, os, re, subprocess, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")); LEDGER = os.path.join(ROOT, "ledger")
WATCH = ["RULES.md", "pool/*", "lean/*.lean", "lean/lean-toolchain", "code/*.py", "code/*.sh", "code/*.js", ".github/workflows/*.yml", "locked/*", "results/*", "results/raw/*"]
sha = lambda f: hashlib.sha256(open(f, "rb").read()).hexdigest()
entries = lambda: sorted(glob.glob(LEDGER + "/[0-9]*.json"))
def files(): return {os.path.relpath(f, ROOT): sha(f) for w in WATCH for f in sorted(glob.glob(os.path.join(ROOT, w))) if os.path.isfile(f)}
def ots(*a): return subprocess.run(["ots", *a], capture_output=True, text=True)
def add(what):
    old = entries(); now = files(); last = json.load(open(old[-1])) if old else None
    if last and last["files"] == now: return print("nothing changed since the last entry")
    e = os.environ; was = last["files"] if last else {}
    d = dict(entry=len(old) + 1, what=what, written=D.datetime.now(D.timezone.utc).isoformat(timespec="seconds"), set_off_by=e.get("GITHUB_EVENT_NAME", "by hand"), commit=e.get("GITHUB_SHA"),
             run=f"{e['GITHUB_SERVER_URL']}/{e['GITHUB_REPOSITORY']}/actions/runs/{e['GITHUB_RUN_ID']}" if "GITHUB_RUN_ID" in e else None,
             changed=sorted(k for k in now if was.get(k) != now[k]), removed=sorted(k for k in was if k not in now), previous=sha(old[-1]) if old else None, files=now)
    os.makedirs(LEDGER, exist_ok=True); json.dump(d, open(f"{LEDGER}/{d['entry']:04d}.json", "w"), indent=1); print("entry", d["entry"], what)
def stamp():
    for f in entries():
        if os.path.exists(f + ".ots"): continue
        r = ots("stamp", f); print("stamp", os.path.basename(f), "asked for" if os.path.exists(f + ".ots") else "not given, will be asked again: " + r.stderr.strip()[-200:])
def height(f):
    if not os.path.exists(f + ".ots"): return None
    h = [int(x) for x in re.findall(r"BitcoinBlockHeaderAttestation\((\d+)\)", ots("info", f + ".ots").stdout)]; return min(h) if h else None
def upgrade():
    for f in entries():
        if os.path.exists(f + ".ots") and height(f) is None: ots("upgrade", f + ".ots")
        if os.path.exists(f + ".ots.bak"): os.remove(f + ".ots.bak")
def index():
    out = []
    for f in entries():
        d = json.load(open(f)); h = height(f)
        out.append({**{k: d[k] for k in ("entry", "what", "written", "set_off_by", "commit", "run", "changed")}, "fingerprint": sha(f), "previous": d["previous"], "stamp": "confirmed" if h else "pending" if os.path.exists(f + ".ots") else "not asked", "bitcoin_block": h})
    json.dump(out, open(LEDGER + "/index.json", "w"), indent=1)
def check():
    prev = None
    for i, f in enumerate(entries(), 1):
        d = json.load(open(f)); assert d["entry"] == i and d["previous"] == prev, f"the chain breaks at entry {i}"; prev = sha(f)
    assert not entries() or json.load(open(entries()[-1]))["files"] == files(), "a file has changed since the last entry"
    print("the chain holds,", len(entries()), "entries")
if __name__ == "__main__":
    a = sys.argv[1]
    if a == "--check": check()
    else:
        if a != "--upgrade": add(a)
        stamp(); upgrade(); index()
