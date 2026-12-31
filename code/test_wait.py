"""IBM's queue can outlast the run. These are the two ways that ends, on a pretend IBM."""
import json, os, tempfile, types, throw
throw.L = tempfile.mkdtemp() + "/"
class Job:
    def __init__(s, state): s.state = state
    def status(s): return s.state
    def result(s): return [types.SimpleNamespace(data=types.SimpleNamespace(meas=types.SimpleNamespace(get_bitstrings=lambda: ["0001"] * 300 + ["1000"] * 4000)))]
def put(): json.dump({"job": "j1", "machine": "m", "qubits": [1, 2, 3, 4]}, open(throw.L + "job.json", "w"))
put(); raw, test, meta = throw.waiting(types.SimpleNamespace(job=lambda i: Job("DONE"))); assert raw == ["1000"] * 300 and test == ["0001"] * 4000 and meta["job"] == "j1"
put()
try: throw.waiting(types.SimpleNamespace(job=lambda i: Job("ERROR"))); raise AssertionError
except SystemExit as e: assert "on record" in str(e) and not os.path.exists(throw.L + "job.json") and "j1" in open(throw.L + "failed_jobs.txt").read()
# the number of the job is on record before its answer, and a job once sent is never sent again
import sys
sent = []
class Service:
    def __init__(s, **k): pass
    def jobs(s, limit): return []
    def least_busy(s, **k): raise AssertionError("a second job")
sys.modules["qiskit_ibm_runtime"] = types.SimpleNamespace(QiskitRuntimeService=Service); os.environ["IBM_QUANTUM_TOKEN"] = "none"
put(); throw.send()
print("waiting PASS")
