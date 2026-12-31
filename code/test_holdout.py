"""Were the bands fair last year? Stand on 31 December 2025, build the bands for each month of 2026, then look at what happened."""
import collections, random
from bands import *
from build_pool import S, H
rows = []
for key, v in S.items():
    if key in ("kariba", "asteroids", "quakes", "enwiki", "wikizim"): continue   # too little history before 2026
    how = dict(v[3]); cut = 2025 * 12 + 11
    for t in range(2026 * 12, 2026 * 12 + 11):
        if t not in H[key]: continue
        rows.append((key, band_of_value(H[key][t], cuts_for(H[key], t, v[2], cutoff=cut, **how))))
n = len(rows); c = collections.Counter(b for _, b in rows)
print(n, "questions with a known 2026 answer")
print("bands hit 1..16:", [c[i] for i in range(1, 17)], "ideal", round(n / 16, 1))
print("stopped clock (band 8): mean distance %.2f, exact %.1f%%" % (sum(abs(b - 8) for _, b in rows) / n, 100 * c[8] / n))
random.seed(1); T = 2000
d = [sum(abs(b - random.randint(1, 16)) for _, b in rows) / n for _ in range(T)]
print("random throws: mean distance %.2f" % (sum(d) / T))
