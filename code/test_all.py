"""The whole year in a minute, on pretend data. Nothing here touches the real throw. Needs what score.py needs."""
import json, os, random, itertools, collections
import numpy as np
from bands import *; import pick, throw, score, read
P = json.load(open(HERE + "/../pool/pool.json")); by = {q["id"]: q for q in P}
OLD = "6DDD8AE9C33C2E7BBE5638ABE4406AE7B34759298A34804D54EB70484B244B056C553636EF4F23A735BB9B318D709B2D88A9FE90A15CB5333ACB796ECBFCBE32"  # NIST pulse of 31 Dec 2026, 13:30 UTC
assert sorted(band_of_fall(*f) for f in itertools.product((0, 1), repeat=4)) == list(range(1, 17)); assert band_of_fall(1,1,1,1) == 16 and band_of_fall(0,0,0,0) == 1
for q in P:                                   # every edge of every question lands where the rule says
    c = q["cuts"]; assert [band_of_value(x, c) for x in c] == list(range(1, 16)); assert band_of_value(c[-1] + 1e-6, c) == 16
order = pick.pick(OLD, P); ctl = pick.control(OLD); assert len(set(order)) == 100 and order == pick.pick(OLD, P[::-1]) and len(ctl) == 100
assert collections.Counter(by[i]["month"] for i in order) == pick.QUOTA
seen = collections.Counter(i for s in range(2000) for i in pick.pick(str(s), P)); assert set(seen) == set(by); print("pick: every question can be drawn, share %.3f to %.3f" % (min(seen.values()) / 2000, max(seen.values()) / 2000))
even = collections.Counter(b for s in range(500) for b in pick.control(str(s))); assert set(even) == set(range(1, 17)) and max(even.values()) < 3400 and min(even.values()) > 2850
raw, _, meta = throw.pretend(20261231); fl = throw.falls(raw); assert fl[0]["open"] == [int(b) for b in raw[0]] and fl[1]["open"] == [1 - int(b) for b in raw[1]]
lazy = collections.Counter(f["band"] for f in throw.falls(["1111"] * 100)); assert lazy == {16: 50, 1: 50}
L = HERE + "/../locked/"; os.makedirs(HERE + "/../results", exist_ok=True)
json.dump({"source": "REHEARSAL: NIST pulse of 31 December 2026, 13:30 UTC", "value": OLD, "order": order, "control": ctl}, open(L + "rehearsal_picked.json", "w"))
json.dump({**meta, "falls": fl}, open(L + "rehearsal_throw.json", "w"), separators=(",", ":")); g = random.Random(7)
def world(target=None):                       # a pretend 2027: a value inside a chosen band, or anywhere
    out = {}
    for k, i in enumerate(order):
        b = target(k) if target else g.randint(1, 16); c = by[i]["cuts"]
        out[i] = c[0] - 1 if b == 1 else c[14] + 1 if b == 16 else c[b - 1]
    return out
bands = [f["band"] for f in fl]; R = lambda rd, n=999, b=bands: score.run(order, b, ctl, rd, by, n)
true = R(world(lambda k: bands[k]))["hakata"]; assert true["exact"] == 100 and true["mean_distance"] == 0 and true["anytime"] < 1e-9
assert all(score.distances([r], [t])[0] == abs(r - t) for r in range(1, 17) for t in range(1, 17))
assert all(collections.Counter(score.quarter(r, t) for r in range(1, 17)) == {0: 4, 1: 4, 2: 4, 3: 4} for t in range(1, 17))
print("a year of pure luck:", R(world(), 9999)["hakata"])
alarms = np.zeros(2); T = 400                 # pretend years in which the falls know nothing
for s in range(T):
    h = R(world(), 199, [random.Random(s * 1000 + k).randint(1, 16) for k in range(100)])["hakata"]; alarms += [h["luck_distance"] <= .05, h["anytime"] <= .05]
print("false alarms in %d pretend years at the 5 in 100 line: distance %d, monthly look at every single reading %d" % (T, *alarms)); assert alarms[0] < 36 and alarms[1] <= 30
rd = world(); rd[order[3]] = "void"; assert R(rd)["hakata"]["questions"] == 99
with open(HERE + "/../results/rehearsal_readings.csv", "w") as f:
    f.write("id,value,read_on,evidence\n" + "".join(f"{i},{v},rehearsal,pretend\n" for i, v in rd.items()))
for k in (0, 1, 40, 99): print(read.line(by[order[k]], k + 1, raw[k]))
print("ALL PASS")
