"""The reading, in Python: the twin of lean/Reading.lean, which is the interpreter. Both must print the same line for every fall of every question.
  python3 read.py table                      every possible reading of every question
  python3 read.py picked.json throw.json     the hundred readings of a throw"""
import csv, json, sys
from bands import HERE, band_of_fall
FALLS = {int(r["range"]): (r["name"], r["meaning"]) for r in csv.DictReader(open(HERE + "/../pool/falls.csv"))}
def parts(q):
    """What is printed before and after the number, and how many decimals it has."""
    u = q["unit"].split(",")[0]; pre = "US$" if u.startswith("US$") else ""; u = u[len(pre):].strip()
    dec = 0 if isinstance(q["cuts"][0], int) else max(1, *(len(repr(x).split(".")[1]) for x in q["cuts"]))
    return pre, "" if u in ("", "magnitude") else " " + u, dec
def answer(q, r):
    pre, tail, dec = parts(q); v = lambda i: f"{pre}{q['cuts'][i]:,.{dec}f}"
    return f"{v(0)}{tail} or less" if r == 1 else f"More than {v(14)}{tail}" if r == 16 else f"More than {v(r-2)}, up to {v(r-1)}{tail}"
def fall(place, raw):
    """On questions 2, 4, 6 and so on every tablet is turned over, so that a machine that leans one way cannot push every answer the same way."""
    return [int(b) if place % 2 else 1 - int(b) for b in raw]
def line(q, place, raw):
    r = band_of_fall(*fall(place, raw)); n, m = FALLS[r]
    return f"{place}\t{q['id']}\t{raw}\t{r}\t{q['question']}: {answer(q, r)}. The fall is {n} ({m})."
if __name__ == "__main__":
    pool = json.load(open(HERE + "/../pool/pool.json"))
    if sys.argv[1:] == ["table"]:
        for q in pool:
            for place in (1, 2):
                for b in range(16): print(line(q, place, f"{b:04b}"))
    else:
        by = {q["id"]: q for q in pool}; order = json.load(open(sys.argv[1]))["order"]; shots = json.load(open(sys.argv[2]))["falls"]; assert len(order) == len(shots) == 100
        for i, (q, f) in enumerate(zip(order, shots), 1): print(line(by[q], i, f["measured"]))
