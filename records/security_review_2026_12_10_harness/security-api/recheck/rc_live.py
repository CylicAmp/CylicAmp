"""Live uvicorn re-check of F11 (refresh token in access log), F06 (shipped client over HTTP), F07 (honest solver)."""
import os, sys, subprocess, time, random
os.environ["SECAPI_DB"] = "rc_live"
import h
api, ap, models, routes, pw, pc = h.load()
h.add_user(ap, models, "noroles", "noroles-pw")
import httpx
PORT = 18765
env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
log = open(os.path.join(h.HERE, "uvicorn_access.log"), "w")
srv = subprocess.Popen([sys.executable, "-m", "uvicorn", "rc_app:app", "--port", str(PORT), "--host", "127.0.0.1"],
                       cwd=h.HERE, env=env, stdout=log, stderr=subprocess.STDOUT)
base = f"http://127.0.0.1:{PORT}"
try:
    for _ in range(100):
        try:
            httpx.get(base + "/docs"); break
        except Exception:
            time.sleep(0.1)
    t = httpx.post(base + "/auth/token", data={"username": "noroles", "password": "noroles-pw"}).json()
    r = httpx.post(base + "/auth/refresh", params={"refresh_token": t["refresh_token"]}, headers={"Authorization": "Bearer " + t["access_token"]})
    print("refresh over HTTP:", r.status_code)
    print("== F06 shipped client get_auth_headers over HTTP ==")
    hdrs = pc.solve_problem_sync(base, "/guarded")
    print("headers:", hdrs)
    r = httpx.get(base + "/guarded", headers=hdrs); print("GET /guarded with client headers:", r.status_code, r.text)
    print("== F07 honest solver: fetch, really spend difficulty time, submit ==")
    cl = pc.ProofOfWorkClient(base)
    import asyncio
    for spend in (100, 300):
        ok = 0; N = 40; reasons = {}
        for i in range(N):
            time.sleep(random.random())          # random phase within the second
            prob = asyncio.run(cl.request_problem("/guarded"))
            x = pw.discrete_log(prob.target)
            time.sleep(spend / 1000)             # honest work time
            pf = pw.Proof(hash(prob), x, spend, int(time.time()))
            r = httpx.post(base + "/proof-of-work/verify", params=dict(proof_hash=pf.problem_hash, solution=pf.solution, solve_time_ms=spend, timestamp=pf.timestamp))
            ok += r.status_code == 200
            if r.status_code != 200:
                reasons[r.json()["detail"]] = reasons.get(r.json()["detail"], 0) + 1
        print(f"honest {spend}-ms solver accepted {ok}/{N}; rejections: {reasons}")
finally:
    srv.terminate(); srv.wait(); log.close()
txt = open(os.path.join(h.HERE, "uvicorn_access.log")).read()
line = [l for l in txt.splitlines() if "/auth/refresh" in l]
print("access log line:", line[0][:140] if line else None)
print("full refresh token present in access log:", t["refresh_token"] in txt)
