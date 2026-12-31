"""Writes pool/past.json and pool/second.json from the answers in hist/ (made by history.py on 31 December 2026): the past of every series as its own reader gives it today, and the same months from the second source."""
import json, glob, os, sys
from series import S
D = sys.argv[1]; P = {}; Q = {}
for k in list(S) + ["planets", "eci", "nvidia", "top500", "growth", "arms", "refugees", "womensworldcup", "hunger", "malaria", "strongest", "major"]:
    f = f"{D}/{k}.json"
    if not os.path.exists(f): print("no past:", k); continue
    j = json.load(open(f)); dec = S[k]["dec"] + 1 if k in S else 3
    P[k] = {m: None if v is None else round(v, dec) for m, v in sorted(j["first"].items())}; Q[k] = {m: [P[k].get(m), round(v, dec)] for m, v in j["second"].items() if isinstance(v, (int, float))}
json.dump(P, open("../pool/past.json", "w"), separators=(",", ":")); json.dump({k: v for k, v in Q.items() if v}, open("../pool/second.json", "w"), separators=(",", ":"))
for k, v in Q.items():
    d = [abs(a - b) / abs(a) for a, b in v.values() if a and b]
    if d: print(k, len(d), "months, mean difference %.2f%%, largest %.2f%%" % (100 * sum(d) / len(d), 100 * max(d)))
