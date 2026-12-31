"""The whole year in a minute, on pretend data. Nothing here touches the real throw. Needs what score.py needs."""
import json, os, random, itertools, collections
import numpy as np
from bands import *; import pick, throw, score, read
P = json.load(open(HERE + "/../pool/pool.json")); by = {q["id"]: q for q in P}
OLD = "6DDD8AE9C33C2E7BBE5638ABE4406AE7B34759298A34804D54EB70484B244B056C553636EF4F23A735BB9B318D709B2D88A9FE90A15CB5333ACB796ECBFCBE32"  # NIST pulse of 31 Dec 2026, 13:30 UTC
assert sorted(band_of_fall(*f) for f in itertools.product((0, 1), repeat=4)) == list(range(1, 17)); assert band_of_fall(1,1,1,1) == 16 and band_of_fall(0,0,0,0) == 1
for q in P:                                   # every edge of every question lands where the rule says
    c = q["cuts"]; assert [band_of_value(x, c) for x in c] == list(range(1, 16)); assert band_of_value(c[-1] + 1e-6, c) == 16
order = pick.pick(OLD, P); ctl = pick.control(OLD); shown = pick.display(order, P); assert sorted(order) == sorted(by) and order == pick.pick(OLD, P[::-1]) and len(ctl) == 300
assert len(set(shown)) == 100 and collections.Counter(by[i]["month"] for i in shown) == pick.QUOTA
seen = collections.Counter(i for s in range(2000) for i in pick.display(pick.pick(str(s), P), P)); assert set(seen) == set(by); print("display set: every question can be drawn, share %.3f to %.3f" % (min(seen.values()) / 2000, max(seen.values()) / 2000))
even = collections.Counter(b for s in range(500) for b in pick.control(str(s))); assert set(even) == set(range(1, 17)) and max(even.values()) < 9800 and min(even.values()) > 8950
raw, _, meta = throw.pretend(20261231); fl = throw.falls(raw); assert fl[0]["open"] == [int(b) for b in raw[0]] and fl[1]["open"] == [1 - int(b) for b in raw[1]]
lazy = collections.Counter(f["band"] for f in throw.falls(["1111"] * 300)); assert lazy == {16: 150, 1: 150}
L = HERE + "/../locked/"; os.makedirs(HERE + "/../results", exist_ok=True)
json.dump({"source": "REHEARSAL: NIST pulse of 31 December 2026, 13:30 UTC", "value": OLD, "order": order, "display": shown, "control": ctl}, open(L + "rehearsal_picked.json", "w"))
json.dump({**meta, "falls": fl}, open(L + "rehearsal_throw.json", "w"), separators=(",", ":")); g = random.Random(7)
def world(target=None):                       # a pretend 2027: a value inside a chosen band, or anywhere
    out = {}
    for k, i in enumerate(order):
        b = target(k) if target else g.randint(1, 16); c = by[i]["cuts"]
        out[i] = c[0] - 1 if b == 1 else c[14] + 1 if b == 16 else c[b - 1]
    return out
bands = [f["band"] for f in fl]; R = lambda rd, n=999, b=bands: score.run(order, b, ctl, rd, by, shown, None, (), n)
true = R(world(lambda k: bands[k]))["primary"]; assert true["hits"] == 300 and true["mean_score"] == 0 and true["p_sequential"] < 1e-9 and true["p_below_line"]
assert all(score.distances([r], [t])[0] == abs(r - t) for r in range(1, 17) for t in range(1, 17))
assert all(collections.Counter(score.quarter(r, t) for r in range(1, 17)) == {0: 4, 1: 4, 2: 4, 3: 4} for t in range(1, 17))
print("a year of pure luck:", R(world(), 9999)["primary"])
alarms = np.zeros(3); T = 400                 # pretend years in which the falls know nothing
for s in range(T):
    h = score.summary([random.Random(s * 1000 + k).randint(1, 16) for k in range(300)], [band_of_value(v, by[i]["cuts"]) for i, v in world().items()], n=199); alarms += [h["p_score"] <= .05, h["p_hits"] <= .05, h["p_sequential"] <= .05]
print("rejections in %d simulated years under H0 at the 0.05 level: score %d, hits %d, sequential test after every reading %d" % (T, *alarms)); assert alarms[0] < 36 and alarms[1] < 36 and alarms[2] <= 30
rd = world(); rd[order[3]] = "void"; rd[order[4]] = "excluded"; x = R(rd); assert x["primary"]["questions"] == 298 and x["sensitivity"]["voids counted as misses"]["voids"] == 1
even = {f"{i:04b}": 250 for i in range(16)}; d = score.device(bands, [score.band_of_value(v, by[i]["cuts"]) for i, v in world().items()], range(1, 301), even, 999); assert d["p_chi_square_16_vectors"] == 1
stuck = score.device([16 if k % 2 == 0 else 1 for k in range(300)], [16 if k % 2 == 0 else 1 for k in range(300)], range(1, 301), {"1111": 4000}, 199); assert stuck["p_hits"] == 1 and stuck["p_score"] == 1      # a machine that always says the same has no luck to beat
assert score.versus(bands, ctl, bands, 999)["p_hits"] < 1e-9
with open(HERE + "/../results/rehearsal_readings.csv", "w") as f:
    f.write("id,value,read_on,evidence\n" + "".join(f"{i},{v},rehearsal,pretend\n" for i, v in rd.items()))
for k in (0, 1, 40, 299): print(read.line(by[order[k]], k + 1, raw[k]))
print("ALL PASS")
