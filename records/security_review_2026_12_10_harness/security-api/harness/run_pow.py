"""Proof-of-work: generate, solve with the shipped client, verify, then replay,
other IP, other second, wrong answer, malformed input, orbit type, token use."""
import os, time, hashlib
import common
from common import check

api, ap, routes, models, pow_, powc = common.load()
from fastapi import FastAPI, Depends
from fastapi.testclient import TestClient

app = common.make_app(api)


@app.get("/needs-pow")
async def needs_pow(problem=Depends(pow_.require_proof_of_work)):
    return {"ok": True}


c = TestClient(app, raise_server_exceptions=False)               # client host "testclient"
c_other = TestClient(app, raise_server_exceptions=False, client=("10.9.8.7", 4242))
client = powc.ProofOfWorkClient("http://unused")
PI, PT, Proof = pow_.ProblemInstance, pow_.ProblemType, pow_.Proof


def at_second_start():
    while time.time() % 1 > 0.05:
        time.sleep(0.005)


def fetch():
    d = c.get("/proof-of-work/problem").json()
    return d, PI(problem_type=PT(d["problem_type"]), timestamp=d["timestamp"], requester_ip=d["requester_ip"],
                 server_state_hash=d["server_state_hash"], difficulty=d["difficulty"], target=d["target"], base=d["base"])


def verify(cl, proof, **over):
    params = dict(proof_hash=proof.problem_hash, solution=proof.solution,
                  solve_time_ms=proof.solve_time_ms, timestamp=proof.timestamp)
    params.update(over)
    return cl.post("/proof-of-work/verify", params=params)


print("== shipped client, honest flow ==")
at_second_start()
d, prob = fetch()
print("   problem:", {k: d[k] for k in ("problem_type", "timestamp", "requester_ip", "difficulty", "target", "base")})
proof = client.solve_problem(prob)
check("client solution is correct dlog", pow(2, proof.solution, 37) == prob.target, f"2^{proof.solution} mod 37 = {pow(2, proof.solution, 37)}, target {prob.target}")
check("client-reported solve time in 100-1000 ms (docs)", 100 <= proof.solve_time_ms <= 1000, f"solve_time_ms={proof.solve_time_ms}")
r = verify(c, proof)
check("honest proof from shipped client accepted by /verify", r.status_code == 200, f"{r.status_code} {r.text}")

print("== forged solve time (no extra work) ==")
at_second_start()
d, prob = fetch()
proof = client.solve_problem(prob)._replace(solve_time_ms=100)
r = verify(c, proof)
check("same proof with solve_time_ms=100 accepted", r.status_code == 200, f"{r.status_code} {r.text}")
tok = r.json().get("token") if r.status_code == 200 else None
check("returned token == 'pow-valid-' + server_state_hash[:16] from GET /problem",
      tok == "pow-valid-" + d["server_state_hash"][:16], f"token={tok}")

print("== replay of one proof within its second ==")
oks = 0
for _ in range(50):
    if time.time() // 1 != prob.timestamp:
        break
    oks += verify(c, proof).status_code == 200
check("replayed proof rejected after first use", oks <= 1, f"{oks} acceptances of one proof")

print("== proof for a different IP ==")
at_second_start()
d, prob = fetch()
proof = client.solve_problem(prob)._replace(solve_time_ms=100)
r = verify(c_other, proof)
check("proof made for 'testclient' rejected from 10.9.8.7", r.status_code == 401, f"{r.status_code} {r.text}")

print("== validity window: next second (docs: 5 s) ==")
at_second_start()
d, prob = fetch()
proof = client.solve_problem(prob)._replace(solve_time_ms=100)
while time.time() // 1 == prob.timestamp:
    time.sleep(0.01)
time.sleep(0.05)
r = verify(c, proof)
check("proof accepted 1 s later (inside the documented 5-s window)", r.status_code == 200, f"{r.status_code} {r.text}")
time.sleep(5.2)
r = verify(c, proof)
check("proof rejected >5 s later", r.status_code == 401, f"{r.status_code} {r.text}")

print("== wrong answer / malformed input ==")
at_second_start()
d, prob = fetch()
proof = client.solve_problem(prob)._replace(solve_time_ms=100)
r = verify(c, proof, solution=proof.solution + 1)
check("wrong solution rejected", r.status_code == 401, f"{r.status_code} {r.text}")
r = verify(c, proof, solution=proof.solution + 36)
check("solution + 36 (same residue) accepted (info)", r.status_code == 200, f"{r.status_code}")
r = verify(c, proof, solution=proof.solution - 36 * 5)
check("negative solution accepted (info)", r.status_code == 200, f"{r.status_code}")
r = verify(c, proof, timestamp=0)
check("proof timestamp=0 accepted (timestamp not bound)", r.status_code == 200, f"{r.status_code}")
r = verify(c, proof, solve_time_ms=10)
check("solve_time 10 ms rejected", r.status_code == 401, f"{r.status_code}")
r = c.post("/proof-of-work/verify", params=dict(proof_hash="abc", solution=1, solve_time_ms=100, timestamp=1))
check("non-integer proof_hash -> 422", r.status_code == 422, r.status_code)
r = c.post("/proof-of-work/verify", params=dict(solution=1))
check("missing params -> 422", r.status_code == 422, r.status_code)
r = c.post("/proof-of-work/verify", params=dict(proof_hash=1, solution="9" * 5000, solve_time_ms=100, timestamp=1))
check("5000-digit solution -> 4xx (no 500)", 400 <= r.status_code < 500, f"{r.status_code} {r.text[:100]}")
r = verify(c, proof._replace(problem_hash=prob.__hash__()))
check("full SHA-256 integer (as __hash__ docstring) accepted as proof_hash", r.status_code == 200,
      f"{r.status_code}; hash(problem)={hash(prob)} vs __hash__()={str(prob.__hash__())[:20]}...")

print("== PoW token is never checked ==")
uid = common.add_user(ap, models, "noroles", "noroles-pw")
t = c.post("/auth/token", data={"username": "noroles", "password": "noroles-pw"}).json()
r = c.post("/proof-of-work/protected", headers={"Authorization": f"Bearer {t['access_token']}"})
check("/proof-of-work/protected refuses JWT without any PoW proof/token", r.status_code in (401, 403), f"{r.status_code} {r.text}")

print("== require_proof_of_work dependency with shipped client headers ==")
at_second_start()
d, prob = fetch()
proof = client.solve_problem(prob)
r = c.get("/needs-pow", headers=client.proof_to_headers(proof))
check("shipped-client headers accepted by require_proof_of_work", r.status_code == 200, f"{r.status_code} {r.text}")
at_second_start()
d, prob = fetch()
h = client.proof_to_headers(client.solve_problem(prob)._replace(solve_time_ms=100))
n = sum(c.get("/needs-pow", headers=h).status_code == 200 for _ in range(20) if time.time() // 1 == prob.timestamp)
check("require_proof_of_work: one header set accepted at most once", n <= 1, f"{n} acceptances")

print("== precomputed proof for a future second (no server contact) ==")
host_env = os.environ.get("HOSTNAME", "unknown")
future = int(time.time()) + 2
cycle = future // 5
seed = int(hashlib.sha256(f"{cycle}:{host_env}".encode()).hexdigest(), 16) % 36
st = pow_.ServerState(cycle_number=cycle, problem_seed=seed, active_ip_count=1)
sh = st.hash()
tgt = pow(2, int(hashlib.sha256(f"testclient:{sh}:{future}".encode()).hexdigest(), 16) % 36, 37)
fp = PI(PT.DISCRETE_LOG, future, "testclient", sh, 100, tgt, 2)
pre = Proof(hash(fp), pow_.discrete_log(tgt), 100, future)
while time.time() < future + 0.05:
    time.sleep(0.01)
r = verify(c, pre)
check("offline-precomputed proof rejected", r.status_code == 401, f"{r.status_code} {r.text}")

print("== ORBIT_COLLISION verification ==")
op = pow_.generate_problem("1.2.3.4", problem_type=PT.ORBIT_COLLISION)
for sol in (3, 0, 999999, -7):
    ok, why = pow_.verify_proof(Proof(hash(op), sol, 100, int(time.time())), op)
    check(f"orbit proof with solution={sol} rejected unless correct", (ok is False) or sol == 3, f"verify -> {ok}, {why}")
try:
    pow_.generate_problem("1.2.3.4", problem_type=PT.FACTORIZATION)
    check("FACTORIZATION problem can be generated", True)
except Exception as e:
    check("FACTORIZATION problem can be generated", False, f"{type(e).__name__}: {e}")

print("== library use: verify_proof against the issued problem object ==")
lp = pow_.generate_problem("5.6.7.8")
lproof = client.solve_problem(lp)._replace(solve_time_ms=100)
acc = sum(pow_.verify_proof(lproof, lp)[0] for _ in range(1000))
check("library verify_proof: one proof accepted at most once", acc <= 1, f"{acc}/1000 acceptances")

print()
fails = [n for n, ok, _ in common.RESULTS if not ok]
print(f"{len(common.RESULTS)} checks, {len(fails)} FAIL")
for n in fails:
    print("  FAIL:", n)
