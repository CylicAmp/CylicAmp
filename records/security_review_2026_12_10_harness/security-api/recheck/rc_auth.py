"""Re-check F02, F10, F11 (body form), F12, F13, F17 and the refresh flow."""
import os, time, traceback
os.environ.setdefault("SECAPI_DB", "rc_auth")
import h
from datetime import timedelta
api, ap, models, routes, pw, pc = h.load()
from fastapi.testclient import TestClient
from jose import jwt

app = h.app_for(api)
c = TestClient(app, raise_server_exceptions=False)
c_raise = TestClient(app, raise_server_exceptions=True)

h.add_user(ap, models, "admin", "admin-pw", roles=["admin"])
h.add_user(ap, models, "viewer", "viewer-pw", roles=["viewer"])
h.add_user(ap, models, "scanner", "scanner-pw", roles=["scanner"])
uid_none = h.add_user(ap, models, "noroles", "noroles-pw")

def login(u, p):
    return c.post("/auth/token", data={"username": u, "password": p})
def H(t):
    return {"Authorization": f"Bearer {t}"}
def show(label, r):
    print(f"{label}: {r.status_code} {r.text[:160]}")

print("== F02 RBAC ==")
tok = {u: login(u, u + "-pw").json() for u in ("admin", "viewer", "scanner", "noroles")}
for u in tok:
    print(u, "access-token roles claim:", jwt.get_unverified_claims(tok[u]["access_token"])["roles"])
for u in tok:
    show(f"GET /auth/me [{u}]", c.get("/auth/me", headers=H(tok[u]["access_token"])))
for u in tok:
    show(f"POST /auth/admin-only [{u}]", c.post("/auth/admin-only", headers=H(tok[u]["access_token"])))
for u in tok:
    show(f"POST /auth/scanner-only [{u}]", c.post("/auth/scanner-only", headers=H(tok[u]["access_token"])))
show("POST /proof-of-work/protected [admin]", c.post("/proof-of-work/protected", headers=H(tok["admin"]["access_token"])))
show("POST /auth/refresh [admin]", c.post("/auth/refresh", headers=H(tok["admin"]["access_token"]), params={"refresh_token": tok["admin"]["refresh_token"]}))
try:
    c_raise.get("/auth/me", headers=H(tok["admin"]["access_token"]))
except Exception as e:
    tb = traceback.extract_tb(e.__traceback__)
    loc = [f"{os.path.basename(f.filename)}:{f.lineno}" for f in tb if "security/api" in f.filename]
    print("exception:", type(e).__name__, str(e).splitlines()[0], "|", str(e).splitlines()[1] if len(str(e).splitlines()) > 1 else "", "| at", loc)

print("== F10 refresh after access expiry ==")
t = login("noroles", "noroles-pw").json()
exp_tok, _ = ap.create_access_token(uid_none, "noroles", [], expires_delta=timedelta(seconds=-1))
show("refresh with expired access token + valid refresh", c.post("/auth/refresh", headers=H(exp_tok), params={"refresh_token": t["refresh_token"]}))
show("refresh with no access token + valid refresh", c.post("/auth/refresh", params={"refresh_token": t["refresh_token"]}))
show("refresh with valid access token + valid refresh (control)", c.post("/auth/refresh", headers=H(t["access_token"]), params={"refresh_token": t["refresh_token"]}))

print("== F11 README JSON body ==")
t = login("noroles", "noroles-pw").json()
show("refresh JSON body", c.post("/auth/refresh", headers=H(t["access_token"]), json={"refresh_token": t["refresh_token"]}))

print("== F12 logout ==")
t = login("noroles", "noroles-pw").json()
show("logout", c.post("/auth/logout", headers=H(t["access_token"])))
show("me after logout", c.get("/auth/me", headers=H(t["access_token"])))
show("refresh after logout", c.post("/auth/refresh", headers=H(t["access_token"]), params={"refresh_token": t["refresh_token"]}))

print("== F13 long password ==")
for n in (72, 73, 100):
    show(f"login noroles password 'A'*{n}", login("noroles", "A" * n))
    show(f"login unknown-user password 'A'*{n}", login("nosuchuser", "A" * n))
try:
    ap.get_password_hash("A" * 73); print("hash 73 OK")
except Exception as e:
    print("get_password_hash('A'*73):", type(e).__name__, e)
try:
    c_raise.post("/auth/token", data={"username": "noroles", "password": "A" * 73})
except Exception as e:
    tb = traceback.extract_tb(e.__traceback__)
    print("exception:", type(e).__name__, e, "| at", [f"{os.path.basename(f.filename)}:{f.lineno}" for f in tb if "security/api" in f.filename])

print("== F17 SQL statements on GET /auth/me ==")
from sqlalchemy import event
n = {"k": 0}
def cnt(*a, **k): n["k"] += 1
t = login("noroles", "noroles-pw").json()
event.listen(ap.engine, "before_cursor_execute", cnt)
r = c.get("/auth/me", headers=H(t["access_token"]))
event.remove(ap.engine, "before_cursor_execute", cnt)
print(f"GET /auth/me status={r.status_code} sql_statements={n['k']}")

print("== F16 expires_in vs JWT_EXPIRE_MINUTES (module value) ==", ap.ACCESS_TOKEN_EXPIRE_MINUTES)
