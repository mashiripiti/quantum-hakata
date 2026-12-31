"""The verdict. python3 score.py [--rehearsal]
Reads locked/ and results/readings.csv (id,value,read_on,evidence; value 'void' if the thing never happened)."""
import csv, json, os, random, sys
from bands import HERE, band_of_value
L = os.path.join(HERE, "../locked/")
def summary(pred, truth, kind, n=100000, seed=2027):
    """Two luck tests. 'throw': 100,000 fair random throws against the same answers. Only right for something that was thrown.
    'shuffle': the same falls dealt to the wrong questions. Right for anything, a biased machine or a forecaster included.
    A stopped clock always says the middle, so it cannot be tested by luck; its distance is the mark to beat."""
    k = len(truth); D = lambda p: sum(abs(x - t) for x, t in zip(p, truth)); H = lambda p: sum(x == t for x, t in zip(p, truth))
    d, hits = D(pred), H(pred); out = {"questions": k, "mean_distance": round(d / k, 3), "exact": hits}
    if kind == "clock": return out
    g = random.Random(seed); p = list(pred); nd = nh = sd = 0
    for i in range(n):
        if kind == "throw":
            q = [1 + int(g.random() * 16) for _ in truth]; nd += D(q) <= d; nh += H(q) >= hits
        if i < n // 10: g.shuffle(p); sd += D(p) <= d
    if kind == "throw": out["luck_distance"], out["luck_exact"] = round((nd + 1) / (n + 1), 5), round((nh + 1) / (n + 1), 5)
    out["luck_shuffle"] = round((sd + 1) / (n // 10 + 1), 4)
    return out
def run(order, bands, control, readings, pool, ai, n=100000):
    rows = [(q, b, c, band_of_value(readings[q], pool[q]["cuts"])) for q, b, c in zip(order, bands, control) if readings.get(q) not in (None, "void")]
    truth = [r[3] for r in rows]
    who = {"hakata": [r[1] for r in rows], "ordinary computer": [r[2] for r in rows], "stopped clock": [8] * len(rows), "ai forecast": [ai[str(r[0])] for r in rows]}
    return {k: summary(v, truth, {"stopped clock": "clock", "ai forecast": "shuffle"}.get(k, "throw"), n) for k, v in who.items()}
if __name__ == "__main__":
    r = "--rehearsal" in sys.argv
    pool = {q["id"]: q for q in json.load(open(HERE + "/../pool/pool.json"))}
    pk = json.load(open(L + ("rehearsal_picked.json" if r else "picked.json"))); th = json.load(open(L + ("rehearsal_throw.json" if r else "throw.json")))
    ct = json.load(open(L + ("rehearsal_control.json" if r else "control_throw.json"))); ai = json.load(open(L + "ai_forecast.json"))
    f = HERE + ("/../results/rehearsal_readings.csv" if r else "/../results/readings.csv")
    rd = {int(x["id"]): (x["value"] if x["value"] == "void" else float(x["value"])) for x in csv.DictReader(open(f))}
    if not r: rd.update({q: "void" for q in pk["order"] if pool[q]["closes"] < th["written"][:10]})   # over before the throw
    due = [q for q in pk["order"] if q not in rd]
    if due and not r: print(len(due), "questions still unread: this is a running table, not the verdict")
    for k, v in run(pk["order"], [x["band"] for x in th["falls"]], ct, rd, pool, ai).items(): print(f"{k:18}", v)
