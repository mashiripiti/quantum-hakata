"""The whole year in a minute, on pretend data. Nothing here touches the locked real files."""
import json, os, random, itertools, collections
from bands import *; import pick, throw, score, rivals, read
P = json.load(open(HERE + "/../pool/pool.json")); by = {q["id"]: q for q in P}
OLD = "6DDD8AE9C33C2E7BBE5638ABE4406AE7B34759298A34804D54EB70484B244B056C553636EF4F23A735BB9B318D709B2D88A9FE90A15CB5333ACB796ECBFCBE32"  # NIST pulse of 31 Dec 2026, 13:30 UTC
assert sorted(band_of_fall(*f) for f in itertools.product((0, 1), repeat=4)) == list(range(1, 17)); assert band_of_fall(1,1,1,1) == 16 and band_of_fall(0,0,0,0) == 1
for q in P:                                   # every edge of every question lands where the rule says
    c = q["cuts"]; assert [band_of_value(x, c) for x in c] == list(range(1, 16)); assert band_of_value(c[-1] + 1e-6, c) == 16
order = pick.pick(OLD, P); assert len(set(order)) == 100 and order == pick.pick(OLD, P[::-1])
assert collections.Counter(by[i]["month"] for i in order) == pick.QUOTA
seen = collections.Counter(i for s in range(2000) for i in pick.pick(str(s), P)); assert set(seen) == set(by); print("pick: every question can be drawn, share %.3f to %.3f" % (min(seen.values()) / 2000, max(seen.values()) / 2000))
raw, _, meta = throw.pretend(20261231); fl = throw.falls(raw); assert fl[0]["open"] == [int(b) for b in raw[0]] and fl[1]["open"] == [1 - int(b) for b in raw[1]]
lazy = collections.Counter(f["band"] for f in throw.falls(["1111"] * 100)); assert lazy == {16: 50, 1: 50}
L = HERE + "/../locked/"; os.makedirs(HERE + "/../results", exist_ok=True)
json.dump({"source": "REHEARSAL: NIST pulse of 31 December 2026, 13:30 UTC", "value": OLD, "order": order}, open(L + "rehearsal_picked.json", "w"))
json.dump({**meta, "falls": fl}, open(L + "rehearsal_throw.json", "w"), separators=(",", ":"))
g = random.Random(7); ctl = [g.randint(1, 16) for _ in order]; json.dump(ctl, open(L + "rehearsal_control.json", "w"))
ai = {str(q["id"]): rivals.ai(q) for q in P}; json.dump(ai, open(L + "ai_forecast.json", "w"), separators=(",", ":"))
def world(target=None):                       # a pretend 2027: a value inside a chosen band, or anywhere
    out = {}
    for k, i in enumerate(order):
        b = target(k) if target else g.randint(1, 16); c = by[i]["cuts"]
        out[i] = c[0] - 1 if b == 1 else c[14] + 1 if b == 16 else c[b - 1]
    return out
bands = [f["band"] for f in fl]
true = score.run(order, bands, ctl, world(lambda k: bands[k]), by, ai, 2000)["hakata"]; assert true["exact"] == 100 and true["mean_distance"] == 0
luck = score.run(order, bands, ctl, world(), by, ai, 5000); print("a year of pure luck:", luck["hakata"])
false = sum(score.run(order, [random.Random(s * 1000 + k).randint(1, 16) for k in range(100)], ctl, world(), by, ai, 400)["hakata"]["luck_distance"] <= .05 for s in range(200)); print("false alarms at the 5 in 100 line: %d of 200 pretend years" % false); assert false < 22
rd = world(); rd[order[3]] = "void"; assert score.run(order, bands, ctl, rd, by, ai, 200)["hakata"]["questions"] == 99
with open(HERE + "/../results/rehearsal_readings.csv", "w") as f:
    f.write("id,value,read_on,evidence\n" + "".join(f"{i},{v},rehearsal,pretend\n" for i, v in rd.items()))
for k in (0, 1, 40, 99): q = by[order[k]]; print(k + 1, q["question"], "|", NAMES[bands[k] - 1], "|", read.answer(q, bands[k]), "| decoy", read.decoy(OLD, q["id"], bands[k]))
for q in P:
    for b in range(1, 17): assert read.decoy(OLD, q["id"], b) != b and read.answer(q, b)
print("ALL PASS")
