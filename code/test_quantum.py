"""Runs the real throw's own code against copies of two real IBM machines, noise included. No account, no job."""
import collections, throw
from qiskit_ibm_runtime import fake_provider as fp
for name in ("FakeTorino", "FakeSherbrooke"):
    raw, test, meta = throw.send(getattr(fp, name)()); fl = throw.falls(raw)
    c = collections.Counter(int(s, 2) for s in test); chi = sum((c[i] - 250) ** 2 / 250 for i in range(16))
    print(meta, len(raw), len(test), "ones per tablet", [round(sum(int(s[j]) for s in test) / 4000, 3) for j in range(4)], "chi2 of 16 falls %.1f (30.6 is the 1 in 100 line)" % chi)
    assert len(raw) == 300 and len(test) == 4000 and len({f["band"] for f in fl}) >= 14
print("PASS")
