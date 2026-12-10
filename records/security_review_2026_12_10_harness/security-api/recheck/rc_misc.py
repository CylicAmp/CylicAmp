"""SQL statements behind GET /auth/me; role change immediacy; doc unit tests as written; Pohlig-Hellman for claim 37."""
import os, time, asyncio
os.environ["SECAPI_DB"] = "rc_misc"
import h
api, ap, models, routes, pw, pc = h.load()
from fastapi.testclient import TestClient
from sqlalchemy import event
c = TestClient(h.app_for(api), raise_server_exceptions=False)
uid = h.add_user(ap, models, "u", "u-pw")
t = c.post("/auth/token", data={"username": "u", "password": "u-pw"}).json()
H = {"Authorization": "Bearer " + t["access_token"]}
stm = []
def rec(conn, cur, statement, *a): stm.append(" ".join(statement.split())[:110])
event.listen(ap.engine, "before_cursor_execute", rec)
r = c.get("/auth/me", headers=H)
event.remove(ap.engine, "before_cursor_execute", rec)
print("GET /auth/me", r.status_code, "SQL:"); [print("   ", s) for s in stm]
# role change immediacy: give the same user a role, same unexpired token
db = ap.SessionLocal(); role = models.Role(name="admin"); db.add(role); db.flush(); db.add(models.UserRole(user_id=uid, role_id=role.id)); db.commit(); db.close()
print("after adding role admin, same token: /auth/me", c.get("/auth/me", headers=H).status_code, "| /auth/admin-only", c.post("/auth/admin-only", headers=H).status_code)
db = ap.SessionLocal(); db.query(models.UserRole).filter_by(user_id=uid).delete(); db.commit(); db.close()
print("after removing it again: /auth/me", c.get("/auth/me", headers=H).status_code)

print("== PROOF_OF_WORK.md unit tests as written, solve_problem = shipped client ==")
generate_problem, verify_proof = pw.generate_problem, pw.verify_proof
solve_problem = pc.ProofOfWorkClient("http://unused").solve_problem
def test_proof_expires():
    problem = generate_problem("192.0.2.1")
    proof = solve_problem(problem)
    assert verify_proof(proof, problem)[0] == True, verify_proof(proof, problem)
    time.sleep(5.1)
    problem_new = generate_problem("192.0.2.1")
    assert verify_proof(proof, problem_new)[0] == False
async def test_concurrent_verification():
    problem = generate_problem("192.0.2.1")
    proof = solve_problem(problem)
    results = await asyncio.gather(*[asyncio.to_thread(verify_proof, proof, problem) for _ in range(100)])
    assert all(r[0] for r in results), results[0]
for name, fn in (("test_proof_expires", test_proof_expires), ("test_concurrent_verification", lambda: asyncio.run(test_concurrent_verification()))):
    try:
        fn(); print(name, "PASS")
    except AssertionError as e:
        print(name, "FAIL:", e)
# same tests with an honest-looking solve_time of 100 (i.e. the solver bug removed)
solve_problem = lambda p: pc.ProofOfWorkClient("x").solve_problem(p)._replace(solve_time_ms=100)
for name, fn in (("test_proof_expires[solve_time=100]", test_proof_expires), ("test_concurrent_verification[solve_time=100]", lambda: asyncio.run(test_concurrent_verification()))):
    try:
        fn(); print(name, "PASS")
    except AssertionError as e:
        print(name, "FAIL:", e)

print("== Pohlig-Hellman in GF(37)*: order 36 = 4*9, dlog via subgroups of order 2 and 3 ==")
mults = 0
def mul(a, b):
    global mults; mults += 1; return a * b % 37
def pw_(a, e):
    r = 1; b = a
    while e:
        if e & 1: r = mul(r, b)
        b = mul(b, b); e >>= 1
    return r
def ph(t, g=2, n=36, fac=((2, 2), (3, 2))):
    from sympy.ntheory.modular import crt
    rs, ms = [], []
    for q, e in fac:
        x = 0; gq = pw_(g, n // q)            # element of order q
        for k in range(e):
            hk = pw_(mul(t, pw_(pw_(g, x), 35)) if x else t, n // q ** (k + 1))
            d = next(d for d in range(q) if pw_(gq, d) == hk)   # brute force in subgroup of order q
            x += d * q ** k
        rs.append(x); ms.append(q ** e)
    return int(crt(ms, rs)[0])
ok = all(pow(2, ph(t), 37) == t for t in range(1, 37))
print("Pohlig-Hellman correct for all 36 targets:", ok, "| largest subgroup searched has order 3 (sqrt(3)~1.7), sqrt(37)~6.1")
