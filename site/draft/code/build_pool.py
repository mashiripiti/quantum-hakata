"""Writes pool/pool.json and pool/pool.csv: 300 questions, 25 closing in each month of 2027, each with the record of how its answer will be verified. Everything comes from series.py, events.py, the past values and the ways chosen by choose.py."""
import calendar, collections, csv, datetime as dt, inspect, json, os
from bands import *
import readers as R
from series import S, SUB
from events import rows
P = os.path.join(HERE, "../pool/"); J = lambda f: json.load(open(P + f)); MN = calendar.month_name
PAST, SECOND, WAYS, MONTHS = J("past.json"), J("second.json"), J("ways.json"), J("months.json"); idx = lambda s: int(s[:4]) * 12 + int(s[5:7]) - 1
END = "2028-03-31"; LATE = 14
def hist(k): return {idx(m): v for m, v in PAST[k].items() if v is not None and not any(a <= m <= b for a, b in S.get(k, {}).get("skip", []))}
def words(w):
    k = w.get("k", 1); how = dict(walk="last value" if k == 1 else f"mean of the last {k} values", change="last value plus the usual change over the same months", yoy="same month a year earlier plus the usual growth of a year", level=f"mean of the same month in the last {w.get('n')} years", pool=f"mean of the last {w.get('n')} months")[w["method"]]
    return how + (", spread of all past changes over the same distance" if w["method"] == "walk" else ", spread of the same past values") + (", in logarithms" if w["tr"] == "log" else "")
def address(place):
    return dict(address=place[0], find=place[1]) if isinstance(place, tuple) else dict(address=place)
def line(f):
    """where the rule stands in readers.py"""
    if hasattr(f, "__code__"): return f.__code__.co_firstlineno
def record(key, y, m, closes, read, dec, sec, twin):
    a = R.A[key]; lateto = (dt.date.fromisoformat(read) + dt.timedelta(LATE)).isoformat(); past = PAST.get(key, {}); real = [v for v in past.values() if v is not None]; r = dict(closes=closes, read=read, first=address(a[0](y, m)), line=line(a[1]), decimals=dec, second_from=lateto, until=END, second=None, twin=twin, kind=sec)
    if key in R.B: r["second"] = address(R.B[key][0](y, m)); r["second_line"] = line(R.B[key][1])
    if key in SECOND:
        d = [abs(p - q) / abs(p) for p, q in SECOND[key].values() if p]; r["compared"] = dict(months=len(d), mean=round(sum(d) / len(d), 5), most=round(max(d), 5)) if d else None
    if past: r["past"] = dict(first=min(past), last=max(past), asked=len(past), found=len(real))
    return r
pool = []
G = lambda c, sd, dec, why: (normal_cuts(c, sd, dec), "judgement: " + why); L = lambda cuts, why: (cuts, "judgement: " + why); ONE = rows(G, L)
for m in range(1, 13):
    for k, s in S.items():
        if m not in MONTHS[k]: continue
        t, w = 2027 * 12 + m - 1, WAYS[k]; ry, rm = (2027, m + 1) if m < 12 else (2028, 1); closes = f"2027-{m:02d}-{calendar.monthrange(2027, m)[1]}"; read = f"{ry}-{rm:02d}-{s['day']:02d}"
        pool.append(dict(month=m, closes=closes, read=read, question=s["q"].format(M=f"{MN[m]} 2027"), unit=s["unit"], sub=s["sub"], producer=s["producer"], source=s["source"], link=s["link"], cuts=cuts_for(hist(k), t, s["dec"], **w), provisional=False, how=words(w), series=k, rule=s["rule"], verify=record(k, 2027, m, closes, read, s["dec"], s["second"], s["twin"])))
    for e in ONE:
        if e["month"] == m: c, why = e["cuts"]; pool.append(dict(month=m, closes=e["closes"], read=e["read"], question=e["question"], unit=e["unit"], sub=e["sub"], producer=e["producer"], source=e["source"], link=e["link"], cuts=c, provisional=True, how=why, series=e["series"], rule=e["rule"], verify=record(e["series"], 2027, m, e["closes"], e["read"], e["dec"], e["second"], e["twin"])))
for i, r in enumerate(pool, 1): r["id"] = i
if __name__ == "__main__":
    c = collections.Counter(r["producer"] for r in pool); assert len(pool) == 300 and max(c.values()) <= 30, c; assert len({r["question"] for r in pool}) == 300; assert all(sum(r["month"] == m for r in pool) == 25 for m in range(1, 13))
    for r in pool: assert len(r["cuts"]) == 15 and all(a < b for a, b in zip(r["cuts"], r["cuts"][1:])) and r["closes"] < r["read"] and "https://" in str(r["verify"]["first"]["address"]), r
    json.dump(pool, open(P + "pool.json", "w"), ensure_ascii=False, separators=(",", ":")); cols = ["id", "month", "closes", "read", "question", "unit", "producer", "source", "link", "provisional", "how", "series"]
    with open(P + "pool.csv", "w", newline="") as f: w = csv.writer(f); w.writerow(cols + [f"cut{i}" for i in range(1, 16)]); [w.writerow([r[x] for x in cols] + r["cuts"]) for r in pool]
    print(c.most_common(9)); print("judgement", sum(r["provisional"] for r in pool), "| second source for machines", sum(r["verify"]["kind"] != "people" for r in pool)); print(collections.Counter(SUB[r["sub"]] for r in pool))
