"""The power of the primary analysis, section 8 of RULES.md.   python3 power.py      writes results/power.csv
Exact alternative: a fall is the observed interval with probability h; the other fifteen are equally likely.
Graded alternative: a fall at distance d from the observed interval has probability proportional to exp(-d/s), with s set so that the hit probability is h.
Observations are uniform on the sixteen intervals. Falls are simulated, 40,000 studies for each row. Seed 2027."""
import csv, os
import numpy as np
from scipy import optimize, stats
HERE = os.path.dirname(os.path.abspath(__file__)); D = np.abs(np.subtract.outer(np.arange(16), np.arange(16))); mean = D.mean(1); var = (D ** 2).mean(1) - mean ** 2; EACH = .005; R = 40000
def exact(h): return np.where(D == 0, h, (1 - h) / 15)
def tilt(s): w = np.exp(-D / s); return w / w.sum(1, keepdims=True)
def graded(h): return exact(h) if h == .0625 else tilt(optimize.brentq(lambda s: np.diag(tilt(s)).mean() - h, .3, 5000))
def needed(n, a): return next(k for k in range(n) if stats.binom.sf(k - 1, n, 1 / 16) <= a)
if __name__ == "__main__":
    g = np.random.default_rng(2027); rows = []
    for n in (100, 200, 300):
        k = needed(n, EACH); print(f"n = {n}: {k} hits needed (exact size {stats.binom.sf(k - 1, n, 1 / 16):.5f}); mean score about {mean.mean() - stats.norm.isf(EACH) * np.sqrt(var.mean() / n):.2f} or less")
        for name, W in (("exact", exact), ("graded", graded)):
            for h in (.0625, .07, .075, .08, .09, .10, .11, .125, .15):
                o = g.integers(0, 16, (R, n)); c = W(h).cumsum(1); c[:, -1] = 1; f = (g.random((R, n))[..., None] > c[o]).sum(-1); d = np.abs(f - o)
                a = (d.mean(1) - mean[o].mean(1)) / np.sqrt(var[o].sum(1)) * n < -stats.norm.isf(EACH); b = (d == 0).sum(1) >= k
                rows.append([n, name, h, round(float(d.mean()), 2), round(float(a.mean()), 3), round(float(b.mean()), 3), round(float((a | b).mean()), 3)]); print(*rows[-1])
    with open(HERE + "/../results/power.csv", "w", newline="") as f: w = csv.writer(f); w.writerow(["questions", "alternative", "hit_probability", "mean_score", "power_score", "power_hits", "power_primary"]); w.writerows(rows)
