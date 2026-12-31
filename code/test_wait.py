"""IBM's queue can outlast the run. These are the two ways that ends, on a pretend IBM."""
import json, os, tempfile, types, throw
throw.L = tempfile.mkdtemp() + "/"
class Job:
    def __init__(s, state): s.state = state
    def status(s): return s.state
    def result(s): return [types.SimpleNamespace(data=types.SimpleNamespace(meas=types.SimpleNamespace(get_bitstrings=lambda: ["0001"] * 100 + ["1000"] * 4000)))]
def put(): json.dump({"job": "j1", "machine": "m", "qubits": [1, 2, 3, 4]}, open(throw.L + "job.json", "w"))
put(); raw, test, meta = throw.waiting(types.SimpleNamespace(job=lambda i: Job("DONE"))); assert raw == ["1000"] * 100 and test == ["0001"] * 4000 and meta["job"] == "j1"
put()
try: throw.waiting(types.SimpleNamespace(job=lambda i: Job("ERROR"))); raise AssertionError
except SystemExit as e: assert "on record" in str(e) and not os.path.exists(throw.L + "job.json") and "j1" in open(throw.L + "failed_jobs.txt").read()
print("waiting PASS")
