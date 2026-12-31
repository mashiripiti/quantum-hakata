"""Chooses for every monthly series the way in which its cuts are computed. Each way of bands.py is tried on years that are already over:
stand at the end of November, look 2 to 13 months ahead, and compare with what happened. The way with the smallest mean error
(continuous ranked probability score of a normal forecast, a proper score) is taken. Nothing is chosen by hand."""
import json, math, os
from statistics import NormalDist
from bands import *
WAYS = [dict(method="walk"), dict(method="walk", k=3), dict(method="walk", k=6), dict(method="walk", k=12), dict(method="change", n=5), dict(method="change", n=10), dict(method="yoy", n=36), dict(method="yoy", n=60), dict(method="level", n=3), dict(method="level", n=5), dict(method="level", n=8), dict(method="pool", n=12), dict(method="pool", n=24), dict(method="pool", n=48)]
N = NormalDist()
def crps(c, s, x): z = (x - c) / s; return s * (z * (2 * N.cdf(z) - 1) + 2 * N.pdf(z) - 1 / math.sqrt(math.pi))
def trials(h, how, tr, only=None):
    f = F[tr][0]; out = {}
    for y in range(2015, 2026):
        cut = y * 12 + 10
        if cut - min(h) < 18: continue
        for t in range(cut + 2, cut + 14):
            if t not in h or t > max(h) or only and t % 12 + 1 not in only: continue
            try: c, s = centre_spread({a: v for a, v in h.items() if v is not None}, t, tr=tr, cutoff=cut, **how)
            except Exception: return None
            if not s > 0 or not math.isfinite(c + s): return None
            out[t] = (crps(c, s, f(h[t])), N.cdf((f(h[t]) - c) / s))
    return out
def best(h, only=None):
    tr = "log" if min(h.values()) > 0 else "id"; T = {i: trials(h, w, tr, only) for i, w in enumerate(WAYS)}; T = {i: t for i, t in T.items() if t}
    if not T: return None
    n = max(len(t) for t in T.values()); T = {i: t for i, t in T.items() if len(t) >= .75 * n}; common = set.intersection(*[set(t) for t in T.values()])
    if len(common) < 8: return None
    score = {i: sum(T[i][t][0] for t in common) / len(common) for i in T}; i = min(score, key=score.get); pit = [T[i][t][1] for t in common]
    return dict(WAYS[i], tr=tr), len(common), score[i], sum(.25 < p < .75 for p in pit) / len(pit)
if __name__ == "__main__":
    from series import S; import sys
    J = json.load(open(os.path.join(HERE, "../pool/past.json"))); H = {k: {int(m[:4]) * 12 + int(m[5:]) - 1: x for m, x in v.items() if x is not None and not (k in S and any(a <= m <= b for a, b in S[k].get("skip", []))) and (k not in S or int(m[5:]) in S[k].get("months", range(1, 13)))} for k, v in J.items()}; out = {}
    for k, v in S.items():
        if k not in H: continue
        b = best(H[k], v.get("months")); out[k] = b[0] if b else None; print(k, b)
    json.dump(out, open(os.path.join(HERE, "../pool/ways.json"), "w"), indent=0)
