"""The score. python3 score.py [--rehearsal] [--json]      Needs: pip install numpy scipy scoringrules savvi
Nothing here is home-made. The distance is the ranked probability score (Epstein 1969) from the package scoringrules. The luck tests,
the count of exact hits and its margin come from SciPy. The monthly look is the anytime-valid multinomial test of Lindon and Malek
(arXiv 2011.03567), as written in the package savvi: it may be read as often as one likes without raising the rate of false alarms."""
import csv, json, os, sys
import numpy as np, scoringrules as sr
from scipy import stats
from savvi.multinomial import Multinomial
from bands import HERE, band_of_value
L = os.path.join(HERE, "../locked/"); LINE = 0.01; SEED = 2027; N = 99999
def distances(said, came):
    """Ranked probability score of a forecast that puts everything on one of sixteen ordered ranges. lean/Hakata.lean proves that it equals the number of ranges between the two."""
    return np.array([sr.rps_score(int(t), np.eye(16)[r - 1]) for r, t in zip(said, came)])
def quarter(r, t):
    """0 for the four ranges nearest to what happened, 3 for the four farthest; of two equally near, the lower first. For a fair throw each is 1 in 4 exactly (proved in Lean)."""
    return sorted(range(1, 17), key=lambda s: (abs(s - t), s)).index(r) // 4
def summary(said, came, thrown=True, n=N):
    """said, came: ranges 1 to 16, in the order in which the answers were read."""
    said, came = np.array(said), np.array(came); k = len(came); d = distances(said, came).mean(); hits = int((said == came).sum())
    ci = stats.binomtest(hits, k, 1 / 16).proportion_ci(.95, method="wilson"); out = {"questions": k, "mean_distance": round(float(d), 3), "exact": hits, "exact_margin": [round(float(ci.low), 3), round(float(ci.high), 3)]}
    if not thrown: return out                      # a stopped clock cannot be tested by luck: its distance is the mark to beat
    g = np.random.default_rng(SEED); near = lambda x, axis=-1: np.abs(np.asarray(x) - came).mean(axis=axis)
    out["luck_distance"] = float(stats.monte_carlo_test(said, lambda size: g.integers(1, 17, size=size), near, alternative="less", n_resamples=n, vectorized=True, batch=10000).pvalue)
    out["luck_exact"] = float(stats.binomtest(hits, k, 1 / 16, alternative="greater").pvalue)
    if k > 1: out["luck_shuffle"] = float(stats.permutation_test((said,), near, permutation_type="pairings", alternative="less", n_resamples=n // 10, vectorized=True, rng=np.random.default_rng(SEED)).pvalue)
    look = Multinomial(LINE, np.full(4, .25), k=4); p = 1.0
    for r, t in zip(said, came): look.update(np.eye(4, dtype=int)[quarter(r, t)]); p = min(p, 1 / look.odds)
    out["quarters"] = [int(c) for c in look.counts]; out["anytime"] = round(float(p), 5)
    return out
def run(order, bands, control, readings, pool, n=N):
    """readings: {question: value or 'void'}, in the order in which they were read."""
    said, ctl = dict(zip(order, bands)), dict(zip(order, control)); ids = [q for q, v in readings.items() if q in said and v != "void"]
    if not ids: return {}
    came = [band_of_value(readings[q], pool[q]["cuts"]) for q in ids]
    return {"hakata": summary([said[q] for q in ids], came, n=n), "control": summary([ctl[q] for q in ids], came, n=n), "stopped clock": summary([8] * len(ids), came, thrown=False)}
if __name__ == "__main__":
    r = "--rehearsal" in sys.argv; a = lambda f: json.load(open(L + ("rehearsal_" if r else "") + f))
    if not r and not os.path.exists(L + "throw.json"): sys.exit(print("Not thrown yet."))
    pool = {q["id"]: q for q in json.load(open(HERE + "/../pool/pool.json"))}; pk, th = a("picked.json"), a("throw.json")
    f = HERE + ("/../results/rehearsal_readings.csv" if r else "/../results/readings.csv")
    rd = {int(x["id"]): (x["value"] if x["value"] == "void" else float(x["value"])) for x in csv.DictReader(open(f))} if os.path.exists(f) else {}
    if not r: rd.update({q: "void" for q in pk["order"] if pool[q]["closes"] < th["written"][:10]})   # over before the throw
    left = sum(q not in rd for q in pk["order"]); out = {"rehearsal": r, "unread": left, "verdict": left == 0, "scores": run(pk["order"], [x["band"] for x in th["falls"]], pk["control"], rd, pool)}
    if "--json" in sys.argv: json.dump(out, open(HERE + "/../results/score.json", "w"), indent=1)
    if left and not r: print(left, "questions still unread: a running table, not the verdict")
    for k, v in out["scores"].items(): print(f"{k:14}", v)
