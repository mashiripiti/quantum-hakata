"""Everything the pages of the questions need, in one file each: python3 export_site.py FOLDER"""
import json, sys, os, datetime as dt
from series import S, SUB; from risks import RISK; import read as RD; import readers as R; from bands import *
import build_pool as BP, choose as CH
O = sys.argv[1]; os.makedirs(O, exist_ok=True); pool = BP.pool; PAST, SEC, WAYS = BP.PAST, BP.SECOND, BP.WAYS; by = {}
src = open(HERE + "/readers.py").read().split("\n")
def body(f):
    n = getattr(getattr(f, "__code__", None), "co_firstlineno", None)
    if not n: return None
    n0 = n
    if f.__name__ == "f" or src[n - 1].startswith(" "):
        while not src[n0 - 1].startswith("def "): n0 -= 1
    e = n0
    while e < len(src) and (src[e].startswith(" ") or not src[e].strip()) and src[e]: e += 1
    return dict(line=n0, text="\n".join(src[n0 - 1:e]))
for q in pool: by.setdefault(q["series"], []).append(q)
series = []
for k, Q in by.items():
    s = S.get(k, {}); p = PAST.get(k, {}); w = WAYS.get(k); tr = None; q = Q[0]
    if w:
        H = {BP.idx(m): v for m, v in p.items() if v is not None and not any(a <= m <= b for a, b in s.get("skip", [])) and int(m[5:]) in s.get("months", range(1, 13))}; b = CH.best(H, s.get("months")); tr = dict(trials=b[1], score=round(b[2], 5), middle=round(b[3], 3))
    f2 = R.B.get(k, (None, None))[1]
    title = s["q"] if s else q["question"]
    series.append(dict(key=k, title=title, subject=SUB[q["sub"]], unit=q["unit"], producer=q["producer"], source=q["source"], link=q["link"], rule=q["rule"], decimals=q["verify"]["decimals"], kind=q["verify"]["kind"], twin=q["verify"]["twin"], first=q["verify"]["first"], second=q["verify"]["second"], how=q["how"], way=w, tried=tr, day=s.get("day"), skip=s.get("skip"), past=p, compared=SEC.get(k), risk=RISK[k], code=body(R.A[k][1]), code2=body(f2) if f2 else None, questions=[f"{x['closes'][:7]}" for x in Q]))
out = []
for q in pool:
    out.append(dict(**{x: q[x] for x in ("id", "series", "month", "closes", "read", "question", "unit", "cuts", "how", "provisional")}, first=q["verify"]["first"], second=q["verify"]["second"], second_from=q["verify"]["second_from"], until=q["verify"]["until"], middle=(lambda c: [round(F[c[2]][1](c[0]), 6), round(c[1], 6), c[2]])((*centre_spread(BP.hist(q["series"]), 2027 * 12 + q["month"] - 1, **{a: b for a, b in WAYS[q["series"]].items()}), WAYS[q["series"]]["tr"])) if not q["provisional"] else None, answers=[RD.answer(q, r) for r in range(1, 17)]))
json.dump(series, open(O + "/series.json", "w"), ensure_ascii=False, separators=(",", ":")); json.dump(out, open(O + "/questions.json", "w"), ensure_ascii=False, separators=(",", ":")); print(len(series), "series", len(out), "questions", sum(len(q["answers"]) for q in out), "answers")

srcs = []; T = []
for q in pool:
    k = [q["source"], q["link"], q["producer"]]
    if k not in srcs: srcs.append(k)
    T.append([q["id"], q["month"], q["question"], q["unit"], srcs.index(k), q["cuts"], q["closes"], q["read"], q["sub"], q["how"], int(q["provisional"]), q["verify"]["decimals"], q["series"]])
json.dump(dict(sub=SUB, pool=T, src=srcs), open(O + "/deck.json", "w"), ensure_ascii=False, separators=(",", ":"))
