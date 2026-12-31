"""Numbers for the pages on related systems.  python3 systems.py -> systems.json"""
import itertools, json, math, os
from collections import Counter
from fractions import Fraction as F
H = lambda p: -sum(x * math.log2(x) for x in p if x > 0); R = {}
# sikidy: 1-4 columns, 5-8 rows; bits, line i of figure f
def table(m):
    c = [[m >> (4 * i + j) & 1 for i in range(4)] for j in range(4)]; r = [[m >> (4 * i + j) & 1 for j in range(4)] for i in range(4)]
    f = lambda b: sum(v << i for i, v in enumerate(b)); t = {i + 1: f(c[i]) for i in range(4)}; t.update({i + 5: f(r[i]) for i in range(4)}); return t
def derive(t, err=None):
    t = dict(t); A = {9: (7, 8), 11: (5, 6), 10: (9, 11), 13: (3, 4), 15: (1, 2), 14: (13, 15), 12: (10, 14), 16: (12, 1)}
    for k in (9, 11, 10, 13, 15, 14, 12, 16):
        t[k] = t[A[k][0]] ^ t[A[k][1]]
        if err and err[0] == k: t[k] ^= err[1]
    return t
par = lambda x: bin(x).count("1") % 2
def checks(t): return dict(even=par(t[12]) == 0, pairs=t[1] ^ t[14] == t[2] ^ t[13] == t[10] ^ t[16], twice=len(set(t.values())) < 16)
T = [derive(table(m)) for m in range(65536)]; assert all(all(checks(t).values()) for t in T)
R["distinct"] = dict(sorted(Counter(len(set(t.values())) for t in T).items())); R["mean_distinct"] = sum(k * v for k, v in R["distinct"].items()) / 65536
R["judge"] = sorted(Counter(t[12] for t in T).values()); R["last"] = sorted(set(Counter(t[16] for t in T).values())); R["same_all"] = sum(len(set(t.values())) == 1 for t in T); R["princes"] = dict(sorted(Counter(sum(par(v) == 0 for v in t.values()) for t in T).items()))
D = {}   # the rules are sums, so whether an error e in figure k is caught does not depend on the table: all 15 errors of each computed figure
for k in range(5, 17):
    one = [0, 0, 0]; many = [0, 0]
    for e in range(1, 16):
        t = table(0)
        if k < 9: t[k] ^= e; t = derive(t)
        else: t = derive(t, (k, e))
        q = checks(t); a, b = not q["even"], not q["pairs"]
        if e in (1, 2, 4, 8): one[0] += a; one[1] += b; one[2] += a or b
        else: many[0] += 1; many[1] += a or b
    D[k] = dict(one_line_wrong=4, caught_by_even=one[0], caught_by_pairs=one[1], caught=one[2], more_lines_wrong=many[0], more_caught=many[1])
R["errors_caught"] = D
# I Ching
for name, p in dict(coins=(2, 6, 6, 2), stalks=(1, 5, 7, 3)).items():   # old broken, young whole, young broken, old whole /16
    oy, yw, yb, ow = [x / 16 for x in p]; w1 = yw + ow; w2 = yw + oy; R[name] = dict(whole_first=w1, whole_second=w2, changes_none=(yw + yb) ** 6, mean_changes=6 * (oy + ow), all_whole_second=w2 ** 6, all_broken_second=(1 - w2) ** 6, bits=6 * H([oy, yw, yb, ow]))
# six half stones
c = [math.comb(6, k) for k in range(7)]; R["halves"] = dict(counts=c, bits=H([x / 64 for x in c]), two_agree=sum(x * x for x in c) / 64 ** 2, three_agree=sum(x ** 3 for x in c) / 64 ** 3)
# moon blocks
R["blocks"] = {p: (2 * p * (1 - p), p * p, (1 - p) ** 2, (2 * p * (1 - p)) ** 3) for p in (.5, .55, .6, .65, .7)}
R["blocks_same_side"] = {s: s * s + (1 - s) ** 2 for s in (.508, .52, .55, .6)}
# sixteen cowries
def bino(n, p): return [math.comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n + 1)]
R["cowries"] = {p: [round(x, 5) for x in bino(16, p)] for p in (.4, .5, .6)}; R["cowries_bits"] = {p: H(bino(16, p)) for p in (.4, .5, .6)}
# five ankle bones, faces 1 3 4 6
f = {1: .1, 3: .4, 4: .4, 6: .1}; P = {}
for s in itertools.combinations_with_replacement((1, 3, 4, 6), 5):
    c = Counter(s); n = math.factorial(5)
    for v in c.values(): n //= math.factorial(v)
    P[s] = n * math.prod(f[x] for x in s)
R["ankles"] = dict(n=len(P), top=sorted(((round(v, 5), k) for k, v in P.items()), reverse=True)[:4], low=sorted((v, k) for k, v in P.items())[:3], bits=H(P.values()), bits_fair_max=math.log2(56), sums=len({sum(k) for k in P}), half=None)
s = 0
for i, v in enumerate(sorted(P.values(), reverse=True), 1):
    s += v
    if s > .5: R["ankles"]["half"] = i; break
R["four_different"] = 24 * math.prod(f.values())
R["fowls"] = {d: (2 * d * (1 - d), 2 / (2 * d * (1 - d))) for d in (.5, .3, .2, .1, .05)}
json.dump(R, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "systems.json"), "w"), indent=1, default=str)
for k, v in R.items(): print(k, v)
# ---- second part: more oracles, same methods
X = {}; ent = lambda P: H(list(P))
three = Counter(tuple(sorted(x)) for x in itertools.product(range(6), repeat=3)); X["three_dice"] = dict(n=len(three), bits=ent(v / 216 for v in three.values()), C=(math.comb(8, 3), math.comb(8, 5)), kinds=Counter(three.values()))
four = Counter(tuple(sorted(x)) for x in itertools.product(range(4), repeat=3)); X["three_long_dice"] = dict(ordered=64, unordered=len(four))
b4 = lambda p: bino(4, p); X["ling"] = dict(bits=3 * H(b4(.5)), most=(6 / 16) ** 3, least=(1 / 16) ** 3)
X["sticks"] = {p: dict(zip("mo do gae geol yut".split(), [round(x, 4) for x in b4(p)]), bits=H(b4(p))) for p in (.4, .5, .6, .7)}
q = b4(.5); four_ = [q[1], q[2], q[3], q[0] + q[4]]; X["yut_book"] = dict(classes=four_, bits=3 * H(four_)); q = b4(.6); f6 = [q[1], q[2], q[3], q[0] + q[4]]; X["yut_book_.6"] = f6
S, J, U = {8, 10, 4, 3, 2, 1, 12}, {11, 9, 7, 6, 5}, {13, 14, 15, 16, 0}
for p in (.4, .5, .6):
    B = bino(16, p); s, j, u = [sum(B[k] for k in z) for z in (S, J, U)]; X[f"hands{p}"] = dict(senior=s, junior=j, open=u, right=s + j * j, left=j * s, none=u + j * u)
X["blocks20"] = .5 ** 20; X["fowl45"] = (2 * .45 * .55, 1 / (2 * .45 * .55)); X["fowl_obs"] = 22 / 49
X["stalks_forever"] = dict(whole=(1 / 8) / (1 / 8 + 3 / 8), six_broken=.75 ** 6, six_whole=.25 ** 6)
X["opele"] = {p: 8 * H([p, 1 - p]) for p in (.5, .55, .6)}; X["hakata"] = 4
X["halves3"] = {p: sum(x ** 3 for x in bino(6, p)) for p in (.4, .5, .6)}
X["halves_ratio"] = dict(two=sum(x * x for x in bino(6, .5)), marked_two=1 / 64)
# marks against no marks: bits kept by n two-faced pieces when nobody can tell them apart
X["marks"] = {n: (n, H(bino(n, .5))) for n in (2, 3, 4, 6, 8, 12, 16)}
R["more"] = {k: (v if not isinstance(v, dict) else {str(a): b for a, b in v.items()}) for k, v in X.items()}; json.dump(R, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "systems.json"), "w"), indent=1, default=str)
for k, v in X.items(): print(k, v)
# ---- the sikidy as a code: 64 marks, 16 free
w = Counter(sum(bin(v).count("1") for v in t.values()) for t in T); C = dict(length=64, free=16, weights=dict(sorted(w.items())), least=min(k for k in w if k))
print("code", C); R["code"] = C
seeds = sorted(sum(4 + (4 - bin(v).count("1")) for v in t.values()) for t in T[:]); R["seeds_needed"] = dict(least=seeds[0], most=seeds[-1], mean=sum(seeds) / len(seeds)); print(R["seeds_needed"])
json.dump(R, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "systems.json"), "w"), indent=1, default=str)
