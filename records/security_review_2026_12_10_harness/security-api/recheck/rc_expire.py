"""Re-check F16: expires_in vs JWT_EXPIRE_MINUTES=30, plus F18 login timing."""
import os, time, statistics
os.environ["SECAPI_DB"] = "rc_expire"
os.environ["JWT_EXPIRE_MINUTES"] = "30"
import h
api, ap, models, routes, pw, pc = h.load()
from fastapi.testclient import TestClient
from jose import jwt
c = TestClient(h.app_for(api), raise_server_exceptions=False)
h.add_user(ap, models, "u", "u-pw")
r = c.post("/auth/token", data={"username": "u", "password": "u-pw"}).json()
now = time.time()
life = jwt.get_unverified_claims(r["access_token"])["exp"] - now
print(f"JWT_EXPIRE_MINUTES=30 -> access-token lifetime={life:.0f}s expires_in(login)={r['expires_in']}")
r2 = c.post("/auth/refresh", headers={"Authorization": "Bearer " + r["access_token"]}, params={"refresh_token": r["refresh_token"]}).json()
life2 = jwt.get_unverified_claims(r2["access_token"])["exp"] - time.time()
print(f"refresh -> access-token lifetime={life2:.0f}s expires_in(refresh)={r2['expires_in']}")

print("== F18 timing ==")
def t(u):
    out = []
    for _ in range(10):
        s = time.perf_counter()
        x = c.post("/auth/token", data={"username": u, "password": "wrong"})
        out.append((time.perf_counter() - s) * 1000)
        assert x.status_code == 401, x.status_code
    return statistics.median(out)
print(f"median 401 latency: existing user {t('u'):.1f} ms, unknown user {t('ghost'):.1f} ms")
