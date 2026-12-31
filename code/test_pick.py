"""Which pulse counts, for every hour the files could go public, and what happens when NIST is silent."""
import datetime as D, pick
u = lambda d, h, m=0, mo=1, y=2027: D.datetime(y, mo, d, h, m, tzinfo=D.timezone.utc)
for pub, want in ((u(31, 20, 0, 12, 2026), u(1, 6)), (u(1, 5, 30), u(1, 6)), (u(1, 5, 31), u(1, 18)), (u(1, 6, 5), u(1, 18)), (u(1, 17, 31), u(2, 18)), (u(7, 17, 30), u(7, 18))): assert pick.slot(pub) == want, pub
try: pick.slot(u(7, 17, 31)); raise AssertionError
except SystemExit: pass
def fake(url):
    if "nist" in url: return {"pulse": {"timeStamp": fake.stamp, "outputValue": "AB", "chainIndex": 2, "pulseIndex": 9}}
    if "drand" in url: n = int(url.split("/")[-1]); return {"round": n, "signature": "cd"}
    return [{"type": "PushEvent", "created_at": "2027-01-01T01:00:00Z"}, {"type": "PublicEvent", "created_at": "2026-12-31T21:00:00Z"}]
pick.get = fake; fake.stamp = "2027-01-01T06:00:00.000Z"
assert pick.value_at(u(1, 6), u(1, 6, 5))[0] == "AB"
fake.stamp = "2027-01-01T06:01:00.000Z"
try: pick.value_at(u(1, 6), u(1, 6, 5)); raise AssertionError
except SystemExit: pass
assert pick.value_at(u(1, 6), u(1, 7, 10)) == ("cd", "drand quicknet round 35326612, for 2027-01-01T06:00:00.000Z")
import os; os.environ["GITHUB_REPOSITORY"] = "a/b"; assert pick.went_public() == u(31, 21, 0, 12, 2026); print("pick PASS")
