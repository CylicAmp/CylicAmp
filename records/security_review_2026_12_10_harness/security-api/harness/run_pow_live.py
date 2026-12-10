"""Shipped ProofOfWorkClient over real HTTP (uvicorn on 127.0.0.1), and the
acceptance rate of an honest client that really spends the difficulty time."""
import os, time, random, threading, asyncio
os.environ["NO_PROXY"] = "127.0.0.1,localhost"
os.environ["no_proxy"] = "127.0.0.1,localhost"
import common
from common import check
api, ap, routes, models, pow_, powc = common.load()
import uvicorn, httpx
from fastapi import Depends

app = common.make_app(api)


@app.get("/needs-pow")
async def needs_pow(problem=Depends(pow_.require_proof_of_work)):
    return {"ok": True}


PORT = 58123
srv = uvicorn.Server(uvicorn.Config(app, host="127.0.0.1", port=PORT, log_level="warning"))
th = threading.Thread(target=srv.run, daemon=True); th.start()
while not srv.started:
    time.sleep(0.05)
URL = f"http://127.0.0.1:{PORT}"

print("== shipped client full flow over HTTP ==")
cl = powc.ProofOfWorkClient(URL)
headers = asyncio.run(cl.get_auth_headers("/needs-pow"))
check("get_auth_headers returned headers", bool(headers), headers)
r = httpx.get(URL + "/needs-pow", headers=headers or {})
check("shipped client's headers accepted by require_proof_of_work over HTTP", r.status_code == 200, f"{r.status_code} {r.text}")
headers = powc.solve_problem_sync(URL, "/needs-pow")
r = httpx.get(URL + "/needs-pow", headers=headers or {})
check("solve_problem_sync headers accepted", r.status_code == 200, f"{r.status_code} {r.text}")

print("== honest client that really spends difficulty time (random start offset) ==")
for spend in (0.10, 0.30):
    ok = 0; T = 40
    for _ in range(T):
        time.sleep(random.random())
        prob = asyncio.run(cl.request_problem("/x"))
        t0 = time.time()
        sol = pow_.discrete_log(prob.target)
        time.sleep(spend)
        ms = int((time.time() - t0) * 1000)
        r = httpx.post(URL + "/proof-of-work/verify", params=dict(proof_hash=hash(prob), solution=sol, solve_time_ms=ms, timestamp=int(time.time())))
        ok += r.status_code == 200
    print(f"   spend {spend*1000:.0f} ms: {ok}/{T} accepted")
    check(f"honest {spend*1000:.0f}-ms solver always accepted (docs: 5-s window)", ok == T, f"{ok}/{T}")
srv.should_exit = True; th.join(timeout=5)
