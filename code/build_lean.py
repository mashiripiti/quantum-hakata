"""Writes lean/Questions.lean and lean/Falls.lean from pool/pool.json and pool/falls.csv, so that Lean proves things about the very questions that are asked."""
import csv, json, os
from decimal import Decimal
from bands import HERE
from read import parts
P = HERE + "/../"; s = lambda t: '"' + t.replace("\\", "\\\\").replace('"', '\\"') + '"'
def questions():
    out = ["import Hakata", "/-! Written by code/build_lean.py from pool/pool.json. Do not edit. -/", "namespace Hakata", ""]; names = []
    for m in range(1, 13):
        rows = []
        for q in json.load(open(P + "pool/pool.json")):
            if q["month"] != m: continue
            pre, tail, dec = parts(q); c = [int(Decimal(repr(x)).scaleb(dec)) for x in q["cuts"]]
            rows.append(f'  ⟨{q["id"]}, {s(q["question"])}, {s(pre)}, {s(tail)}, {dec}, {c}⟩')
        names.append(f"month{m}"); out += [f"def month{m} : List Question := [", ",\n".join(rows) + "]", f"theorem month{m}_rises : ∀ q ∈ month{m}, q.cuts.length = 15 ∧ Rising q.cuts := by decide", ""]
    out += ["def questions : List Question := " + " ++ ".join(names), "", "/-- All 300 questions have fifteen cuts, and they rise. So `exactly_one_range` holds for every one of them. -/",
      "theorem all_rise : ∀ q ∈ questions, q.cuts.length = 15 ∧ Rising q.cuts := by", "  intro q h", "  simp only [questions, List.mem_append] at h",
      "  rcases h with " + "(" * 10 + "h | h" + ") | h" * 10, *[f"  · exact month{m}_rises q h" for m in range(1, 13)], "", "set_option maxRecDepth 5000 in", "theorem three_hundred : questions.length = 300 := by decide", "", "end Hakata", ""]
    return "\n".join(out)
def falls():
    r = list(csv.DictReader(open(P + "pool/falls.csv"))); b = lambda x: "true" if x == "1" else "false"
    return "\n".join(["import Hakata", "/-! Written by code/build_lean.py from pool/falls.csv. Do not edit. -/", "namespace Hakata", "", "structure Fall where", "  range : Nat", "  tablets : Tablets", "  name : String", "  meaning : String", "",
      "/-- The sixteen falls. Names and meanings: Kalanga, Francistown, from van Binsbergen (1995). -/", "def falls : List Fall := [",
      ",\n".join(f'  ⟨{x["range"]}, ⟨{b(x["Chitokwadzima"])}, {b(x["Kwami"])}, {b(x["Chirume"])}, {b(x["Nhokwara"])}⟩, {s(x["name"])}, {s(x["meaning"])}⟩' for x in r) + "]", "",
      "/-- The table and the sum agree on every row, and the rows run from 1 to 16. -/", "theorem table_is_the_sum : ∀ f ∈ falls, number f.tablets = f.range := by decide",
      "theorem table_is_complete : falls.map Fall.range = (List.range 16).map (· + 1) := by decide", "/-- No name stands twice. -/", "theorem names_differ : (falls.map Fall.name).Nodup := by decide", "", "end Hakata", ""])
if __name__ == "__main__":
    os.makedirs(P + "lean", exist_ok=True); open(P + "lean/Questions.lean", "w").write(questions()); open(P + "lean/Falls.lean", "w").write(falls()); print("written")
