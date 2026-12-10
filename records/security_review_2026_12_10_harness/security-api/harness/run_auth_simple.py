"""security/api/auth.py (the in-memory reference module), loaded standalone."""
import os, sys, importlib.util, time, warnings
warnings.filterwarnings("ignore")
sys.dont_write_bytecode = True
os.environ["JWT_SECRET"] = "short"            # auth.py does no length check
os.environ["TEST_USERS"] = "alice:$2b$12$abcdefghijklmnopqrstuuJ8l7i0bJXr8Zx7wqM2o6e2nY0eGQ6m"
spec = importlib.util.spec_from_file_location("auth_simple", "/home/user/CylicAmp/security/api/auth.py")
au = importlib.util.module_from_spec(spec); spec.loader.exec_module(au)
from fastapi import FastAPI
from fastapi.testclient import TestClient
from jose import jwt
RES = []
def check(n, c, d=""):
    RES.append((n, bool(c))); print(f"[{'PASS' if c else 'FAIL'}] {n}" + (f" :: {d}" if d else ""))

check("TEST_USERS env is loaded ('Load test users from environment')", len(au._USERS_DB) > 0, f"_USERS_DB={au._USERS_DB}")
au._USERS_DB["bob"] = au.UserInDB(username="bob", hashed_password=au.get_password_hash("bob-pw"), roles=[au.Role.ADMIN])
app = FastAPI(); app.include_router(au.auth_router)
c = TestClient(app, raise_server_exceptions=False)
t = c.post("/auth/token", data={"username": "bob", "password": "bob-pw"}).json()
check("login works with injected user", "access_token" in t, list(t))
life = jwt.get_unverified_claims(t["access_token"])["exp"] - time.time()
check("access lifetime ~900 s", abs(life - 900) < 5, f"{life:.0f}")
n = sum(c.post("/auth/refresh", params={"refresh_token": t["refresh_token"]}).status_code == 200 for _ in range(5))
print(f"   same refresh token accepted {n}/5 times (no rotation/revocation in auth.py)")
r = c.post("/auth/token", data={"username": "bob", "password": "x" * 100})
check("100-byte password -> 401 not 500", r.status_code == 401, r.status_code)
print(f"{len(RES)} checks, {sum(not ok for _, ok in RES)} FAIL")
