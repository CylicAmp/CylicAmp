"""Extra PoW checks: 36-value server state, doc examples run as written,
Authorization-scheme claim, BSGS step count, verifier purity."""
import os, time, hashlib, asyncio
import common
from common import check
api, ap, routes, models, pow_, powc = common.load()
from fastapi import FastAPI, Depends, Request
from fastapi.testclient import TestClient
PI, PT, Proof = pow_.ProblemInstance, pow_.ProblemType, pow_.Proof

app = common.make_app(api)


@app.get("/needs-pow")
async def needs_pow(problem=Depends(pow_.require_proof_of_work)):
    return {"ok": True}


c = TestClient(app, raise_server_exceptions=False)

print("== server_state_hash takes only 36 values per 5-s cycle (HOSTNAME not needed) ==")
future = (int(time.time()) // 5 + 1) * 5 + 1          # a second inside the NEXT cycle
cycle = future // 5
cands = []
for s in range(36):
    sh = pow_.ServerState(cycle, s, 1).hash()
    tgt = pow(2, int(hashlib.sha256(f"testclient:{sh}:{future}".encode()).hexdigest(), 16) % 36, 37)
    p = PI(PT.DISCRETE_LOG, future, "testclient", sh, 100, tgt, 2)
    cands.append(Proof(hash(p), pow_.discrete_log(tgt), 100, future))
while time.time() < future + 0.02:
    time.sleep(0.005)
acc = 0
for pr in cands:
    if int(time.time()) != future:
        break
    acc += c.post("/proof-of-work/verify", params=dict(proof_hash=pr.problem_hash, solution=pr.solution,
                                                      solve_time_ms=100, timestamp=pr.timestamp)).status_code == 200
print(f"   36 offline candidates for t={future}, no HOSTNAME used: {acc} accepted")
check("offline proof without HOSTNAME impossible", acc == 0, f"{acc} of 36 candidates accepted")

print("== PROOF_OF_WORK.md integration example, as written ==")
ex = FastAPI(); ex.include_router(api.auth_router); ex.include_router(api.pow_router)


@ex.get("/protected-pow")
async def pow_protected(request: Request):
    return {"data": "challenge completed"}


r = TestClient(ex).get("/protected-pow")
check("doc example /protected-pow refuses a request with no PoW headers", r.status_code != 200, f"{r.status_code} {r.json()}")

print("== PROOF_OF_WORK.md unit test test_proof_expires, as written (solve_problem = shipped client) ==")
solve_problem = powc.ProofOfWorkClient("http://unused").solve_problem
problem = pow_.generate_problem("192.0.2.1")
proof = solve_problem(problem)
res = pow_.verify_proof(proof, problem)
check("doc test first assert: verify_proof(proof, problem)[0] == True", res[0] is True, str(res))

print("== Authorization: Proof-Of-Work <base64> (require_proof_of_work docstring) ==")
import base64
pr = pow_.generate_problem("testclient")
blob = base64.b64encode(f"{hash(pr)}:{pow_.discrete_log(pr.target)}:100".encode()).decode()
r = c.get("/needs-pow", headers={"Authorization": f"Proof-Of-Work {blob}"})
check("Authorization Proof-Of-Work scheme recognised", "Missing proof-of-work headers" not in r.text, f"{r.status_code} {r.text}")

print("== BSGS steps actually taken by discrete_log for p=37 ==")
def steps(target, base=2, p=37):
    m = int(p ** 0.5) + 1; table = {}; power = 1; n = 0
    for j in range(m):
        n += 1
        if power == target: return n
        table[power] = j; power = power * base % p
    factor = pow(base, (p - 1) - m, p); gamma = target
    for i in range(m):
        n += 1
        if gamma in table: return n
        gamma = gamma * factor % p
    return n
mx = max(steps(t) for t in range(1, 37)); avg = sum(steps(t) for t in range(1, 37)) / 36
print(f"   loop iterations: max {mx}, mean {avg:.2f} over the 36 targets")
check("PROOF_OF_WORK.md: 'Baby-step giant-step: ~6 operations worst case'", mx <= 7, f"max {mx}")

print("== verifier purity (PROOF_OF_WORK.md 'pure function') ==")
now = int(time.time())
q = PI(PT.DISCRETE_LOG, now - 5, "x", "s", 100, pow(2, 7, 37))
pp = Proof(hash(q), 7, 100, now - 5)
v1 = pow_.verify_proof(pp, q)
while int(time.time()) == now:
    time.sleep(0.01)
v2 = pow_.verify_proof(pp, q)
check("same (P,Q) verified 1 s apart gives the same verdict", v1[0] == v2[0], f"{v1} then {v2}")
