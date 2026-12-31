"""The throw. Four qubits, one Hadamard gate each, measured 4,300 times in one job. Shot i answers the question in place i, up to 300; the other 4,000 only test the machine.
  python3 throw.py --rehearsal     an ordinary computer pretends to be the quantum one
  python3 throw.py --send          sends the one job to a real IBM quantum computer and writes down its number, before any answer exists (needs IBM_QUANTUM_TOKEN)
  python3 throw.py --real          waits for the answer of that job
Tablet order in every four-letter reading: S Chitokwadzima, K Kwami, C Chirume, N Nhokwara."""
import collections, json, os, random, sys, datetime
from bands import HERE, band_of_fall
from read import fall
L = os.path.join(HERE, "../locked/"); N = 300; TEST = 4000; LAST = "2027-02-27"          # no throw after this date, UTC

def falls(raw):
    """Each r is four bits as measured, in the order S K C N."""
    out = []
    for i, r in enumerate(raw, 1):
        up = fall(i, r); out.append({"measured": r, "open": up, "band": band_of_fall(*up)})
    return out

def pretend(seed):
    g = random.Random(seed); return ["".join(g.choice("01") for _ in range(4)) for _ in range(N)], None, {"machine": f"REHEARSAL, ordinary computer, seed {seed}"}

def send(be=None):
    practice = be is not None; svc = None   # test_quantum.py hands in a copy of a real machine's noise
    if not practice:
        from qiskit_ibm_runtime import QiskitRuntimeService
        svc = QiskitRuntimeService(channel="ibm_quantum_platform", token=os.environ["IBM_QUANTUM_TOKEN"])
        if os.path.exists(L + "job.json"): return print("Already sent.")
        if datetime.datetime.now(datetime.timezone.utc).date().isoformat() > LAST: raise SystemExit("The last date for the throw has passed.")
        earlier = [[j.job_id(), str(j.creation_date)] for j in svc.jobs(limit=100)]      # every job this account has run before, for the record
    from qiskit import QuantumCircuit
    from qiskit.transpiler import generate_preset_pass_manager
    from qiskit_ibm_runtime import SamplerV2
    if not practice: be = svc.least_busy(simulator=False, operational=True)
    err = sorted(range(be.num_qubits), key=lambda q: (be.target["measure"][(q,)].error or 1.0, q))[:4]   # the four that read most truly
    qc = QuantumCircuit(4); qc.h(range(4)); qc.measure_all()
    isa = generate_preset_pass_manager(1, backend=be, initial_layout=err).run(qc)
    job = SamplerV2(mode=be).run([(isa, None, N + TEST)])          # shots 1 to 300 are the throw, the 4,000 after them only test the machine
    if not practice: return json.dump({"job": job.job_id(), "machine": be.name, "qubits": err, "earlier_jobs_of_this_account": earlier}, open(L + "job.json", "w"))   # written, and made public, before the answer is asked for
    return split(job, {"machine": be.name, "job": job.job_id(), "qubits": err})

def split(job, meta):
    shots = [x[::-1] for x in job.result()[0].data.meas.get_bitstrings()]; assert len(shots) == N + TEST   # qiskit prints qubit 0 last
    return shots[:N], shots[N:], meta

def waiting(svc=None):
    if svc is None:
        from qiskit_ibm_runtime import QiskitRuntimeService
        svc = QiskitRuntimeService(channel="ibm_quantum_platform", token=os.environ["IBM_QUANTUM_TOKEN"])
    meta = json.load(open(L + "job.json")); job = svc.job(meta["job"]); state = str(job.status())
    if any(w in state.upper() for w in ("ERROR", "CANCEL", "FAIL")):      # it died without an answer: kept on record, and a new job may be sent
        with open(L + "failed_jobs.txt", "a") as f: f.write(json.dumps({**meta, "state": state}) + "\n")
        os.remove(L + "job.json"); raise SystemExit(f"Job {meta['job']} ended as {state} with no answer. It is on record. Run this again to send a new one.")
    return split(job, meta)

if __name__ == "__main__":
    live = "--real" in sys.argv or "--send" in sys.argv; out = L + ("throw.json" if live else "rehearsal_throw.json")
    if live and os.path.exists(out): raise SystemExit("Already thrown. There are no second throws.")
    if live and not os.path.exists(L + "picked.json"): raise SystemExit("Pick the questions first.")
    if live and "--send" in sys.argv: sys.exit(send())
    raw, test, meta = waiting() if live else pretend(20261231)
    assert len(raw) == N and all(len(r) == 4 for r in raw)
    meta["written"] = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    if test: meta["test_share_of_ones"] = [round(sum(int(s[j]) for s in test) / len(test), 4) for j in range(4)]; meta["test_counts"] = dict(sorted(collections.Counter(test).items()))
    json.dump({**meta, "falls": falls(raw)}, open(out, "w"), separators=(",", ":")); print(meta)
