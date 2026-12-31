"""Another machine answers. Four qubits, one Hadamard gate each, measured 4,100 times in one job. Shot i answers question i, up to 100; the rest only test the machine.
  python3 throw.py --rehearsal     an ordinary computer pretends to be the quantum one
  python3 throw.py --real          one job on a real IBM quantum computer (needs IBM_QUANTUM_TOKEN)
Tablet order in every four-letter reading: S Chitokwadzima, K Kwami, C Chirume, N Nhokwara."""
import json, os, random, sys, datetime
from bands import HERE, band_of_fall
L = os.path.join(HERE, "../locked/"); N = 100; TEST = 4000

def falls(raw):
    """raw[i] = 'skcn' as measured. On every second question a 0 counts as marked side up, so a lazy qubit cannot lean the whole throw one way."""
    out = []
    for i, r in enumerate(raw):
        bits = [int(b) if i % 2 == 0 else 1 - int(b) for b in r]
        out.append({"measured": r, "open": bits, "band": band_of_fall(*bits)})
    return out

def pretend(seed):
    g = random.Random(seed); return ["".join(g.choice("01") for _ in range(4)) for _ in range(N)], None, {"machine": f"REHEARSAL, ordinary computer, seed {seed}"}

def real(be=None):
    practice = be is not None; svc = None   # test_quantum.py hands in a copy of a real machine's noise
    if not practice:
        from qiskit_ibm_runtime import QiskitRuntimeService
        svc = QiskitRuntimeService(channel="ibm_quantum_platform", token=os.environ["IBM_QUANTUM_TOKEN"])
        if os.path.exists(L + "job.json"): return waiting(svc)   # the queue outlasted us last time: ask for that same job's answer
    from qiskit import QuantumCircuit
    from qiskit.transpiler import generate_preset_pass_manager
    from qiskit_ibm_runtime import SamplerV2
    if not practice: be = svc.least_busy(simulator=False, operational=True)
    err = sorted(range(be.num_qubits), key=lambda q: (be.target["measure"][(q,)].error or 1.0, q))[:4]   # the four that read most truly
    qc = QuantumCircuit(4); qc.h(range(4)); qc.measure_all()
    isa = generate_preset_pass_manager(1, backend=be, initial_layout=err).run(qc)
    job = SamplerV2(mode=be).run([(isa, None, N + TEST)])          # shots 1 to 100 are the throw, the 4,000 after them only test the machine
    if not practice: json.dump({"job": job.job_id(), "machine": be.name, "qubits": err}, open(L + "job.json", "w"))   # written before the answer exists
    return split(job, {"machine": be.name, "job": job.job_id(), "qubits": err})

def split(job, meta):
    shots = [x[::-1] for x in job.result()[0].data.meas.get_bitstrings()]; assert len(shots) == N + TEST   # qiskit prints qubit 0 last
    return shots[:N], shots[N:], meta

def waiting(svc):
    meta = json.load(open(L + "job.json")); job = svc.job(meta["job"]); state = str(job.status())
    if any(w in state.upper() for w in ("ERROR", "CANCEL", "FAIL")):      # it died without an answer: kept on record, and a new job may be sent
        with open(L + "failed_jobs.txt", "a") as f: f.write(json.dumps({**meta, "state": state}) + "\n")
        os.remove(L + "job.json"); raise SystemExit(f"Job {meta['job']} ended as {state} with no answer. It is on record. Run this again to send a new one.")
    return split(job, meta)

if __name__ == "__main__":
    live = "--real" in sys.argv; out = L + ("throw.json" if live else "rehearsal_throw.json")
    if live and os.path.exists(out): raise SystemExit("Already thrown. There are no second throws.")
    if live and not os.path.exists(L + "picked.json"): raise SystemExit("Pick the questions first.")
    raw, test, meta = real() if live else pretend(20261231)
    assert len(raw) == N and all(len(r) == 4 for r in raw)
    meta["written"] = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    if test: meta["test_share_of_ones"] = [round(sum(int(s[j]) for s in test) / len(test), 4) for j in range(4)]
    json.dump({**meta, "falls": falls(raw)}, open(out, "w"), separators=(",", ":")); print(meta)
