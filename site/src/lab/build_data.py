"""Writes data.json for the page: questions, rehearsal, practice job, power, recorded commentary. The page asks the public repository for the real order, falls and observations itself."""
import csv, hashlib, json, os
S = os.path.dirname(os.path.abspath(__file__)); P = os.environ.get("HAKATA_REPO", "./"); J = lambda f: json.load(open(P + f)); pool = J("pool/pool.json"); src = []; Q = []
SUB = ["War", "Artificial intelligence", "Food and hunger", "Displacement", "Exoplanets", "Spaceflight", "Disease", "Economy", "Knowledge", "Earth and Sun", "Sport", "Climate and water"]
BY = dict(gpr=0, tsmc=1, food=2, wheat=2, rice=2, maize=2, launches=5, arxiv=8, biorxiv=8, enwiki=8, quakes=9, sunspots=9, asteroids=9, co2=11, gistemp=11, arctic=11, antarctic=11, kariba=11, mead=11)
EV = {96: 0, 146: 1, 147: 1, 272: 1, 299: 1, 170: 2, 145: 3, 148: 4, 300: 4, 297: 5, 294: 6, 97: 7, 98: 7, 247: 7, 47: 8, 295: 9, 296: 9, 171: 10, 172: 10}
for q in pool:
    k = [q["source"], q["link"], q["producer"]]
    if k not in src: src.append(k)
    s = EV.get(q["id"], 11) if q["series"] == "event" else BY.get(q["series"], 7)
    Q.append([q["id"], q["month"], q["question"], q["unit"], src.index(k), q["cuts"], q["closes"], q["read"], s, q["how"], int(q["provisional"]), 0 if isinstance(q["cuts"][0], int) else max(1, *(len(repr(x).split(".")[1]) if "." in repr(x) else 0 for x in q["cuts"]))])
F = list(csv.DictReader(open(P + "pool/falls.csv"))); th, pk = J("locked/rehearsal_throw.json"), J("locked/rehearsal_picked.json"); sums = open(P + "locked/SHA256SUMS", "rb").read()
d = dict(sub=SUB, pool=Q, src=src, names=[f["name"] for f in F], mean=[f["meaning"] for f in F], pick=dict(source=pk["source"], value=pk["value"], order=pk["order"], display=pk["display"], control=pk["control"]),
 throw=dict(machine=th["machine"], falls="".join("%x" % int(f["measured"], 2) for f in th["falls"]), bands="".join("%x" % (f["band"] - 1) for f in th["falls"])), practice=json.load(open(S + "/../practice.json")),
 power=[[r["alternative"], int(r["questions"]), float(r["hit_probability"]), float(r["power_score"]), float(r["power_hits"]), float(r["power_primary"])] for r in csv.DictReader(open(P + "results/power.csv"))],
 sums=[l.split("  ") for l in sums.decode().strip().split("\n")], voice=json.load(open(S + "/../words.json")))
json.dump(d, open(S + "/data.json", "w"), ensure_ascii=False, separators=(",", ":")); import collections; print(len(Q), collections.Counter(SUB[q[8]] for q in Q), os.path.getsize(S + "/data.json"))
