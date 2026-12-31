"""Spreads the monthly series over the twelve months so that 25 questions close in each month. Run once; the result stands in pool/months.json."""
import json, collections, sys
from series import S
from events import rows
ev = collections.Counter(r["month"] for r in rows(lambda *a: a, lambda *a: a)); cap = {m: 25 - ev[m] for m in range(1, 13)}
need = {k: v["n"] for k, v in S.items()}; assert sum(need.values()) == sum(cap.values()), (sum(need.values()), sum(cap.values()))
from ortools.sat.python import cp_model
M = cp_model.CpModel(); x = {(k, m): M.new_bool_var(f"{k}{m}") for k in S for m in S[k].get("months", range(1, 13))}
for k in S: M.add(sum(v for (a, m), v in x.items() if a == k) == need[k])
for m in cap: M.add(sum(v for (a, b), v in x.items() if b == m) == cap[m])
gap = []   # no two neighbouring empty months where it can be avoided
for k in S:
    ms = S[k].get("months", list(range(1, 13)))
    if need[k] >= 5:
        for a, b in zip(ms, ms[1:]):
            g = M.new_bool_var(f"g{k}{a}"); M.add(x[k, a] + x[k, b] + g >= 1); gap.append(g)
            if need[k] <= 7: t = M.new_bool_var(f"t{k}{a}"); M.add(x[k, a] + x[k, b] - t <= 1); gap.append(t)
M.minimize(sum(gap)); s = cp_model.CpSolver(); s.parameters.random_seed = 1; s.parameters.num_workers = 1; s.parameters.max_time_in_seconds = 20; r = s.solve(M); assert r in (2, 4)
json.dump({k: [m for m in range(1, 13) if (k, m) in x and s.value(x[k, m])] for k in S}, open("../pool/months.json", "w")); print(s.objective_value)
# 31 December 2026, by hand: home runs in American baseball went out, because the owners have locked the players out since 2 December and nobody knows whether the season of 2027 will be played. Their six months went to sunspots (April, June) and coffee (May, July, August, September).
