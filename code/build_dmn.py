"""Writes pool/hakata.dmn from pool/falls.csv: the rule as a decision table in DMN 1.3, the standard of the Object Management Group.
People can open it in any DMN editor; engines can run it. Hit policy UNIQUE: exactly one row may match."""
import csv
from xml.sax.saxutils import escape as e
from bands import HERE
T = ["Chitokwadzima", "Kwami", "Chirume", "Nhokwara"]
def build():
    F = list(csv.DictReader(open(HERE + "/../pool/falls.csv"))); L = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<definitions xmlns="https://www.omg.org/spec/DMN/20191111/MODEL/" id="hakata" name="Quantum Hakata: the reading" namespace="https://github.com/mashiripiti/quantum-hakata">',
      '  <decision id="reading" name="Reading">', '    <decisionTable id="falls" hitPolicy="UNIQUE">']
    def col(i, name, typ): return f'      <input id="in{i}" label="{name}"><inputExpression id="x{i}" typeRef="{typ}"><text>{name}</text></inputExpression></input>'
    L += [col(0, "place", "string")] + [col(i, t, "number") for i, t in enumerate(T, 1)]
    L += ['      <output id="out1" label="range" name="range" typeRef="number"/>', '      <output id="out2" label="fall" name="fall" typeRef="string"/>', '      <output id="out3" label="meaning" name="meaning" typeRef="string"/>']
    n = 0
    for place in ("odd", "even"):
        for r in F:
            n += 1; b = [int(r[t]) if place == "odd" else 1 - int(r[t]) for t in T]     # as measured: on even places every tablet is turned over
            L.append(f'      <rule id="r{n}">' + "".join(f'<inputEntry id="r{n}i{i}"><text>{e(x)}</text></inputEntry>' for i, x in enumerate([f'"{place}"'] + [str(v) for v in b]))
              + "".join(f'<outputEntry id="r{n}o{i}"><text>{e(x)}</text></outputEntry>' for i, x in enumerate([r["range"], f'"{r["name"]}"', f'"{r["meaning"]}"'])) + "</rule>")
    return "\n".join(L + ["    </decisionTable>", "  </decision>", "</definitions>", ""])
if __name__ == "__main__": open(HERE + "/../pool/hakata.dmn", "w").write(build()); print("written")
