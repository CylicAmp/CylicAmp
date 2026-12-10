"""Independent re-check of the PoW findings F03-F09, F20-F23 over the routes."""
import os, time, hashlib, base64
os.environ.setdefault("SECAPI_DB", "rc_pow")
import h
api, ap, models, routes, pw, pc = h.load()
from fastapi import FastAPI, Depends, Request
from fastapi.testclient import TestClient
PI, PT, Proof = pw.ProblemInstance, pw.ProblemType, pw.Proof

app = h.app_for(api)
@app.get("/guarded")
async def guarded(problem=Depends(pw.require_proof_of_work)):
    return {"ok": True}
c = TestClient(app, raise_server_exceptions=False)   # client host = "testclient"
client = pc.ProofOfWorkClient("http://unused")

def sec_start():
    while time.time() % 1 > 0.03:
        time.sleep(0.002)

def fetch():
    d = c.get("/proof-of-work/problem").json()
    return d, PI(PT(d["problem_type"]), d["timestamp"], d["requester_ip"], d["server_state_hash"], d["difficulty"], d["target"], d["base"])

def verify(pf, **o):
    q = dict(proof_hash=pf.problem_hash, solution=pf.solution, solve_time_ms=pf.solve_time_ms, timestamp=pf.timestamp); q.update(o)
    return c.post("/proof-of-work/verify", params=q)

print("== F06 shipped client honest proof ==")
sec_start(); d, prob = fetch()
pf = client.solve_problem(prob)
print("client proof solve_time_ms =", pf.solve_time_ms, "solution correct:", pow(2, pf.solution, 37) == prob.target)
r = verify(pf); print("/verify honest:", r.status_code, r.text)
r = c.get("/guarded", headers=client.proof_to_headers(pf)); print("require_proof_of_work honest:", r.status_code, r.text)

print("== F05 forged solve time, zero work beyond a 36-entry table ==")
table = {pow(2, k, 37): k for k in range(36)}
sec_start(); d, prob = fetch()
t0 = time.perf_counter()
forged = Proof(hash(prob), table[prob.target], 100, int(time.time()))
work_us = (time.perf_counter() - t0) * 1e6
r = verify(forged); print(f"forged solve_time_ms=100 (real work {work_us:.1f} us):", r.status_code, r.text)
print("== F03 token vs GET /problem ==")
tok = r.json().get("token")
print("token:", tok, "| 'pow-valid-'+server_state_hash[:16] from GET /problem:", "pow-valid-" + d["server_state_hash"][:16], "| equal:", tok == "pow-valid-" + d["server_state_hash"][:16])
# a different client IP fetches the problem and gets the same server_state_hash in the same 5-s cycle
c2 = TestClient(app, raise_server_exceptions=False, client=("203.0.113.9", 5555))
d2 = c2.get("/proof-of-work/problem").json()
print("other IP's server_state_hash same cycle -> same token prefix:", d2["server_state_hash"][:16] == d["server_state_hash"][:16])
print("== F04 replay within the second ==")
n = 0; tries = 0
while int(time.time()) == prob.timestamp and tries < 50:
    tries += 1; n += verify(forged).status_code == 200
print(f"/verify: {n}/{tries} acceptances of one proof (same second)")
sec_start(); d, prob = fetch()
hd = {"X-Proof-Hash": str(hash(prob)), "X-Solution": str(table[prob.target]), "X-Solve-Time": "100"}
n = 0; tries = 0
while int(time.time()) == prob.timestamp and tries < 20:
    tries += 1; n += c.get("/guarded", headers=hd).status_code == 200
print(f"require_proof_of_work: {n}/{tries} acceptances of one header set")
lp = pw.generate_problem("5.6.7.8")
lpf = Proof(hash(lp), table[lp.target], 100, int(time.time()))
print("library verify_proof: %d/1000 acceptances" % sum(pw.verify_proof(lpf, lp)[0] for _ in range(1000)))

print("== F07 one second later ==")
sec_start(); d, prob = fetch()
pf = Proof(hash(prob), table[prob.target], 100, prob.timestamp)
print("same second:", verify(pf).status_code)
while int(time.time()) == prob.timestamp: time.sleep(0.005)
time.sleep(0.02)
r = verify(pf); print("next second:", r.status_code, r.text)
# library path: same problem object, 3 s later
lp = pw.generate_problem("5.6.7.8"); lpf = Proof(hash(lp), table[lp.target], 100, lp.timestamp)
time.sleep(3); print("library verify_proof 3 s later:", pw.verify_proof(lpf, lp))

print("== F08 offline precompute for a second in the next cycle, no HOSTNAME ==")
fut = (int(time.time()) // 5 + 1) * 5 + 2
cands = []
for s in range(36):
    sh = pw.ServerState(fut // 5, s, 1).hash()
    tgt = pow(2, int(hashlib.sha256(f"testclient:{sh}:{fut}".encode()).hexdigest(), 16) % 36, 37)
    cands.append(Proof(hash(PI(PT.DISCRETE_LOG, fut, "testclient", sh, 100, tgt, 2)), table[tgt], 100, fut))
while time.time() < fut + 0.01: time.sleep(0.002)
acc = 0; sent = 0
for pf in cands:
    if int(time.time()) != fut: break
    sent += 1; acc += verify(pf).status_code == 200
print(f"t={fut}: sent {sent}/36 precomputed candidates, accepted {acc}")

print("== F09 orbit ==")
op = pw.generate_problem("1.2.3.4", problem_type=PT.ORBIT_COLLISION)
for sol in (3, 0, 999999, -7):
    print("orbit solution", sol, "->", pw.verify_proof(Proof(hash(op), sol, 100, int(time.time())), op))

print("== F20 hash ==")
a = PI(PT.DISCRETE_LOG, 1, "1.2.3.4", "s", 100, 5); b = PI(PT.DISCRETE_LOG, 1, "1.2.3.4", "s", 999, 7, 3)
print("a==b", a == b, "hash(a)==hash(b)", hash(a) == hash(b), "| hash() bits", hash(a).bit_length(), "__hash__ bits", a.__hash__().bit_length(), "| hash()==__hash__()%(2^61-1)", hash(a) == a.__hash__() % (2**61 - 1))
sec_start(); d, prob = fetch()
r = verify(Proof(prob.__hash__(), table[prob.target], 100, prob.timestamp)); print("send __hash__() full int:", r.status_code, r.text[:90])

print("== F21 FACTORIZATION ==")
try:
    pw.generate_problem("1.2.3.4", problem_type=PT.FACTORIZATION); print("generated")
except Exception as e:
    print(type(e).__name__, e)

print("== F22 Authorization: Proof-Of-Work ==")
sec_start(); d, prob = fetch()
blob = base64.b64encode(f"{hash(prob)}:{table[prob.target]}:100".encode()).decode()
r = c.get("/guarded", headers={"Authorization": "Proof-Of-Work " + blob}); print(r.status_code, r.text)
print("client headers keys:", list(client.proof_to_headers(Proof(1, 2, 3, 4)).keys()))

print("== F23 verifier purity / is_expired abs ==")
now = int(time.time())
q = PI(PT.DISCRETE_LOG, now - 5, "x", "s", 100, pow(2, 7, 37)); pq = Proof(hash(q), 7, 100, now - 5)
v1 = pw.verify_proof(pq, q)
while int(time.time()) == now: time.sleep(0.005)
print("same (P,Q):", v1, "then 1 s later:", pw.verify_proof(pq, q))
now = int(time.time())
print("problem stamped now+5 expired?", PI(PT.DISCRETE_LOG, now + 5, "x", "s", 100, 1).is_expired(now), "| now+6:", PI(PT.DISCRETE_LOG, now + 6, "x", "s", 100, 1).is_expired(now))

print("== F03 /proof-of-work/protected with JWT only ==")
h.add_user(ap, models, "noroles", "noroles-pw")
t = c.post("/auth/token", data={"username": "noroles", "password": "noroles-pw"}).json()
r = c.post("/proof-of-work/protected", headers={"Authorization": "Bearer " + t["access_token"]}); print(r.status_code, r.text)
import re, inspect
print("routes reading the pow token anywhere:", [n for n in ("pow-valid",) if inspect.getsource(routes).count(n) > 1 or inspect.getsource(pw).count(n)])
print("== doc example /protected-pow ==")
ex = FastAPI(); ex.include_router(api.auth_router); ex.include_router(api.pow_router)
@ex.get("/protected-pow")
async def pow_protected(request: Request):
    return {"data": "challenge completed"}
r = TestClient(ex).get("/protected-pow"); print("no headers:", r.status_code, r.json())
