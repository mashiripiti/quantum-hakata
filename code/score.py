"""The analysis fixed in RULES.md, sections 6 to 9.   python3 score.py [--rehearsal] [--json]      Needs: pip install numpy scipy scoringrules savvi
Every statistic comes from a published package. The ranked probability score (Epstein 1969) is from scoringrules; the tests, the binomial tail and
the Wilson interval are from SciPy; the sequential test is the anytime-valid multinomial test of Lindon and Malek (arXiv 2011.03567) in savvi."""
import csv, json, os, sys
import numpy as np, scoringrules as sr
from scipy import stats
from savvi.multinomial import Multinomial
from bands import HERE, band_of_fall, band_of_value
from read import fall
L = os.path.join(HERE, "../locked/"); ALPHA = 0.01; EACH = ALPHA / 2; SEED = 2027; N = 99999      # two primary statistics, 0.005 each
def distances(said, came):
    """Ranked probability score of a forecast that puts all probability on one of sixteen ordered intervals. lean/Hakata.lean proves that it equals the number of intervals between the two."""
    return np.array([sr.rps_score(int(t), np.eye(16)[r - 1]) for r, t in zip(said, came)])
def quarter(r, t):
    """0 for the four intervals nearest to the observed one, 3 for the four farthest; of two equally near, the lower first. Under H0 each has probability 1/4 exactly (proved in Lean)."""
    return sorted(range(1, 17), key=lambda s: (abs(s - t), s)).index(r) // 4
def luck(said, came, rvs, n):
    """One-sided Monte Carlo p-values of the mean score and of the number of hits, given the observations, for falls drawn by rvs."""
    near = lambda x, axis=-1: np.abs(np.asarray(x) - came).mean(axis=axis); hit = lambda x, axis=-1: (np.asarray(x) == came).sum(axis=axis)
    p = lambda f, side: float(stats.monte_carlo_test(said, rvs, f, alternative=side, n_resamples=n, vectorized=True, batch=5000).pvalue)
    return p(near, "less"), p(hit, "greater")
def summary(said, came, thrown=True, n=N):
    """said, came: intervals 1 to 16, in the order in which the observations were read."""
    said, came = np.array(said), np.array(came); k = len(came); hits = int((said == came).sum()); b = stats.binomtest(hits, k, 1 / 16, alternative="greater")
    ci = stats.binomtest(hits, k, 1 / 16).proportion_ci(.95, method="wilson"); out = {"questions": k, "mean_score": round(float(distances(said, came).mean()), 3), "hits": hits, "hit_rate_95": [round(float(ci.low), 3), round(float(ci.high), 3)]}
    if not thrown: return out                      # a constant forecast has no sampling distribution under H0: its score is a reference value
    g = np.random.default_rng(SEED); out["p_score"] = luck(said, came, lambda size: g.integers(1, 17, size=size), n)[0]; out["p_hits"] = float(b.pvalue)
    shuffle = lambda f, side: float(stats.permutation_test((said,), f, permutation_type="pairings", alternative=side, n_resamples=n // 10, vectorized=True, rng=np.random.default_rng(SEED)).pvalue)
    if k > 1: out["p_score_permutation"] = shuffle(lambda x, axis=-1: np.abs(x - came).mean(axis=axis), "less"); out["p_hits_permutation"] = shuffle(lambda x, axis=-1: (x == came).sum(axis=axis), "greater")
    look = Multinomial(ALPHA, np.full(4, .25), k=4); p = 1.0
    for r, t in zip(said, came): look.update(np.eye(4, dtype=int)[quarter(r, t)]); p = min(p, 1 / look.odds)
    out["quarters"] = [int(c) for c in look.counts]; out["p_sequential"] = round(float(p), 5)
    return out
def versus(a, b, came, n=N):
    """The quantum arm against the control arm on the same questions: exact McNemar test on hits, paired sign-flip test on scores."""
    a, b, came = map(np.array, (a, b, came)); only, other = int(((a == came) & (b != came)).sum()), int(((b == came) & (a != came)).sum())
    diff = lambda x, y, axis=-1: x.mean(axis=axis) - y.mean(axis=axis)
    return {"hits_quantum_only": only, "hits_control_only": other, "p_hits": float(stats.binomtest(only, only + other, .5, alternative="greater").pvalue) if only + other else 1.0,
            "p_score": float(stats.permutation_test((distances(a, came), distances(b, came)), diff, permutation_type="samples", alternative="less", n_resamples=n // 10, vectorized=True, rng=np.random.default_rng(SEED)).pvalue) if len(came) > 1 else 1.0}
def device(said, came, places, counts, n=N):
    """The primary tests again, with the sixteen probabilities measured in the 4,000 test shots of the same job in place of 1/16 each."""
    P = np.zeros((2, 16))
    for raw, c in counts.items():
        for odd in (0, 1): P[odd, band_of_fall(*fall(odd, raw)) - 1] += c
    C = (P / P.sum(1, keepdims=True)).cumsum(1)[np.array(places) % 2]; C[:, -1] = 1; g = np.random.default_rng(SEED)
    s, h = luck(np.array(said), np.array(came), lambda size: 1 + (g.random(size)[..., None] > C).sum(-1), n)
    v = [counts.get(f"{i:04b}", 0) for i in range(16)]; return {"p_score": s, "p_hits": h, "p_chi_square_16_vectors": float(stats.chisquare(v).pvalue)}
def run(order, bands, control, readings, pool, display=(), counts=None, machine=(), n=N):
    """readings: {question: value, 'void' or 'excluded'}, in the order in which they were read."""
    said, ctl, place = dict(zip(order, bands)), dict(zip(order, control)), {q: i for i, q in enumerate(order, 1)}
    ids = [q for q, v in readings.items() if q in said and v not in ("void", "excluded")]
    if not ids: return {}
    came = {q: band_of_value(readings[q], pool[q]["cuts"]) for q in ids}; S = lambda keep, arm=said, **k: summary([arm[q] for q in keep], [came[q] for q in keep], n=n, **k) if keep else None
    first = S(ids); voids = sum(v == "void" for q, v in readings.items() if q in said)
    out = {"primary": {**first, "alpha_each": EACH, "p_below_line": bool(first["p_score"] <= EACH or first["p_hits"] <= EACH)},
           "secondary": {"display set": S([q for q in ids if q in set(display)]), "control arm": S(ids, ctl), "quantum against control": versus([said[q] for q in ids], [ctl[q] for q in ids], [came[q] for q in ids], n), "constant forecast, interval 8": S(ids, dict.fromkeys(ids, 8), thrown=False)},
           "sensitivity": {"without judgement intervals": S([q for q in ids if not pool[q]["provisional"]]), "machine-read questions only": S([q for q in ids if q in set(machine)]),
                           "voids counted as misses": {"voids": voids, "p_hits": float(stats.binomtest(first["hits"], len(ids) + voids, 1 / 16, alternative="greater").pvalue)}}}
    if counts: out["sensitivity"]["measured device probabilities"] = device([said[q] for q in ids], [came[q] for q in ids], [place[q] for q in ids], counts, n)
    return out
if __name__ == "__main__":
    from collect import source
    r = "--rehearsal" in sys.argv; a = lambda f: json.load(open(L + ("rehearsal_" if r else "") + f))
    if not r and not os.path.exists(L + "throw.json"): sys.exit(print("Not thrown yet."))
    pool = {q["id"]: q for q in json.load(open(HERE + "/../pool/pool.json"))}; pk, th = a("picked.json"), a("throw.json")
    f = HERE + ("/../results/rehearsal_readings.csv" if r else "/../results/readings.csv")
    rd = {int(x["id"]): (x["value"] if x["value"] in ("void", "excluded") else float(x["value"])) for x in csv.DictReader(open(f))} if os.path.exists(f) else {}
    if not r: rd.update({q: "excluded" for q in pk["order"] if pool[q]["closes"] <= th["written"][:10]})   # over before the throw
    left = sum(q not in rd for q in pk["order"]); machine = [q for q in pool if source(pool[q]["series"], pool[q]["month"])]
    out = {"rehearsal": r, "unread": left, "final": left == 0, "scores": run(pk["order"], [x["band"] for x in th["falls"]], pk["control"], rd, pool, pk["display"], th.get("test_counts"), machine)}
    if "--json" in sys.argv: json.dump(out, open(HERE + "/../results/score.json", "w"), indent=1)
    if left and not r: print(left, "questions still unread: an interim table, not the result")
    print(json.dumps(out["scores"], indent=1))
