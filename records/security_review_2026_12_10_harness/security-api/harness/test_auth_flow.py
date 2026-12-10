"""Drive the JWT/refresh/RBAC routes of security/api with fastapi TestClient
against a private PostgreSQL 16. Prints one line per check with the observed value."""
import time
from datetime import datetime, timedelta, timezone

import common
from common import check

api, ap, routes, models, pow_, powc = common.load()
from fastapi.testclient import TestClient
from jose import jwt

app = common.make_app(api)
c = TestClient(app, raise_server_exceptions=False)

uid_admin = common.add_user(ap, models, "admin", "admin-pw", roles=["admin"])
uid_view = common.add_user(ap, models, "viewer", "viewer-pw", roles=["viewer"])
uid_none = common.add_user(ap, models, "noroles", "noroles-pw", roles=[])
uid_dis = common.add_user(ap, models, "disabled", "disabled-pw", roles=[], disabled=True)


def login(u, p):
    return c.post("/auth/token", data={"username": u, "password": p})


def claims(tok):
    return jwt.get_unverified_claims(tok)


def H(tok):
    return {"Authorization": f"Bearer {tok}"}


print("== login / token lifetimes ==")
r = login("noroles", "noroles-pw")
check("login noroles 200", r.status_code == 200, r.status_code)
tok = r.json()
now = time.time()
a, rf = claims(tok["access_token"]), claims(tok["refresh_token"])
check("access token lifetime ~900 s", abs((a["exp"] - now) - 900) < 5, f"exp-now={a['exp']-now:.1f}s")
check("refresh token lifetime ~7 d", abs((rf["exp"] - now) - 7 * 86400) < 5, f"exp-now={(rf['exp']-now)/86400:.4f} d")
check("expires_in == 900", tok["expires_in"] == 900, tok["expires_in"])
check("access type/jti present", a.get("type") == "access" and a.get("jti"), a.get("type"))
check("refresh has family_id", bool(rf.get("family_id")))

db = ap.SessionLocal()
row = db.query(models.RefreshToken).filter_by(jti=rf["jti"]).one()
import hashlib
check("DB stores sha256(token), not token", bytes(row.token_hash) == hashlib.sha256(tok["refresh_token"].encode()).digest()
      and tok["refresh_token"].encode() not in bytes(row.token_hash), len(bytes(row.token_hash)))
db.close()

r = login("noroles", "wrong")
check("wrong password 401", r.status_code == 401, r.status_code)
r = login("nosuchuser", "x")
check("unknown user 401", r.status_code == 401, r.status_code)
r = login("disabled", "disabled-pw")
check("disabled user login 403", r.status_code == 403, f"{r.status_code} {r.text}")
long_pw = "A" * 100
r = login("noroles", long_pw)
check("100-byte wrong password -> 401 (not 500)", r.status_code == 401, f"{r.status_code} {r.text[:80]}")

print("== /auth/me and RBAC ==")
r = c.get("/auth/me", headers=H(tok["access_token"]))
check("/auth/me for user with no roles 200", r.status_code == 200, f"{r.status_code} {r.text}")

ta = login("admin", "admin-pw").json()
check("admin access token carries roles=['admin']", claims(ta["access_token"])["roles"] == ["admin"], claims(ta["access_token"])["roles"])
r = c.get("/auth/me", headers=H(ta["access_token"]))
check("/auth/me for admin 200", r.status_code == 200, f"{r.status_code} {r.text[:120]}")
r = c.post("/auth/admin-only", headers=H(ta["access_token"]))
check("/auth/admin-only for admin 200", r.status_code == 200, f"{r.status_code} {r.text[:120]}")
tv = login("viewer", "viewer-pw").json()
r = c.post("/auth/admin-only", headers=H(tv["access_token"]))
check("/auth/admin-only for viewer 403", r.status_code == 403, f"{r.status_code} {r.text[:120]}")
r = c.post("/auth/admin-only", headers=H(tok["access_token"]))
check("/auth/admin-only for no-role user 403", r.status_code == 403, f"{r.status_code} {r.text[:120]}")
r = c.post("/auth/scanner-only", headers=H(ta["access_token"]))
check("/auth/scanner-only for admin 200", r.status_code == 200, f"{r.status_code} {r.text[:120]}")

# root cause, outside HTTP
db = ap.SessionLocal()
u = db.query(models.User).filter_by(username="admin").one()
try:
    ap.User.from_orm(u)
    check("User.from_orm(admin ORM row) works", True)
except Exception as e:
    check("User.from_orm(admin ORM row) works", False, f"{type(e).__name__}: {str(e).splitlines()[0]} / {str(e).splitlines()[1] if len(str(e).splitlines())>1 else ''}")
db.close()

print("== token type confusion / expiry / tampering ==")
r = c.get("/auth/me", headers=H(tok["refresh_token"]))
check("refresh token rejected as access 401", r.status_code == 401, r.status_code)
exp_tok, _ = ap.create_access_token(uid_none, "noroles", [], expires_delta=timedelta(seconds=-1))
r = c.get("/auth/me", headers=H(exp_tok))
check("expired access token 401", r.status_code == 401, f"{r.status_code} {r.text}")
forged = jwt.encode({"sub": "noroles", "user_id": uid_none, "type": "access", "exp": int(time.time()) + 600}, "wrong-key-wrong-key-wrong-key-wrong", algorithm="HS256")
r = c.get("/auth/me", headers=H(forged))
check("token signed with other key 401", r.status_code == 401, r.status_code)
hdr = jwt.get_unverified_header(tok["access_token"])
none_tok = ".".join([
    __import__("base64").urlsafe_b64encode(b'{"alg":"none","typ":"JWT"}').rstrip(b"=").decode(),
    tok["access_token"].split(".")[1], ""])
r = c.get("/auth/me", headers=H(none_tok))
check("alg=none token 401", r.status_code == 401, r.status_code)

print("== refresh rotation and family replay ==")
t0 = login("noroles", "noroles-pw").json()
# README form: JSON body
r = c.post("/auth/refresh", headers=H(t0["access_token"]), json={"refresh_token": t0["refresh_token"]})
check("README form (JSON body) accepted", r.status_code == 200, f"{r.status_code} {r.text[:150]}")
r = c.post("/auth/refresh", params={"refresh_token": t0["refresh_token"]})
check("refresh without access token accepted", r.status_code == 200, f"{r.status_code} {r.text[:100]}")
r = c.post("/auth/refresh", headers=H(t0["access_token"]), params={"refresh_token": t0["refresh_token"]})
check("refresh (query param + bearer) 200", r.status_code == 200, f"{r.status_code} {r.text[:150]}")
t1 = r.json()
check("rotation keeps family_id", claims(t1["refresh_token"])["family_id"] == claims(t0["refresh_token"])["family_id"])
check("rotation issues new jti", claims(t1["refresh_token"])["jti"] != claims(t0["refresh_token"])["jti"])
r = c.post("/auth/refresh", headers=H(t1["access_token"]), params={"refresh_token": t0["refresh_token"]})
check("replay of used refresh token 401", r.status_code == 401, f"{r.status_code} {r.json()}")
r = c.post("/auth/refresh", headers=H(t1["access_token"]), params={"refresh_token": t1["refresh_token"]})
check("descendant after replay revoked 401", r.status_code == 401, f"{r.status_code} {r.json()}")
db = ap.SessionLocal()
fam = claims(t0["refresh_token"])["family_id"]
rows = db.query(models.RefreshToken).filter_by(family_id=fam).all()
check("all family rows revoked_at set", all(x.revoked_at is not None for x in rows), [(x.used_at is not None, x.revoked_at is not None) for x in rows])
db.close()
r = c.get("/auth/me", headers=H(t1["access_token"]))
check("access token from revoked family still accepted (info)", r.status_code == 200, f"{r.status_code}")

print("== refresh after access-token expiry (the 7-day promise) ==")
t2 = login("noroles", "noroles-pw").json()
r = c.post("/auth/refresh", headers=H(exp_tok), params={"refresh_token": t2["refresh_token"]})
check("refresh with valid refresh token + expired access token 200", r.status_code == 200, f"{r.status_code} {r.text}")

print("== access token as refresh / cross-user ==")
r = c.post("/auth/refresh", headers=H(t2["access_token"]), params={"refresh_token": t2["access_token"]})
check("access token used as refresh 401", r.status_code == 401, r.status_code)
tv2 = login("viewer", "viewer-pw").json()

print("== DB-side expires_at ==")
t3 = login("noroles", "noroles-pw").json()
db = ap.SessionLocal()
row = db.query(models.RefreshToken).filter_by(jti=claims(t3["refresh_token"])["jti"]).one()
row.expires_at = datetime.now(timezone.utc) - timedelta(seconds=1)
db.commit(); db.close()
r = c.post("/auth/refresh", headers=H(t3["access_token"]), params={"refresh_token": t3["refresh_token"]})
check("DB expires_at in past -> 401 Token has expired", r.status_code == 401 and "expired" in r.text, f"{r.status_code} {r.text}")

print("== hash mismatch with same jti (needs signing key) ==")
t4 = login("noroles", "noroles-pw").json()
cl = claims(t4["refresh_token"])
reordered = jwt.encode(dict(reversed(list(cl.items()))), common.os.environ["JWT_SECRET"], algorithm="HS256")
check("re-encoded token differs as a string", reordered != t4["refresh_token"])
r = c.post("/auth/refresh", headers=H(t4["access_token"]), params={"refresh_token": reordered})
check("hash mismatch -> 401 family revoked", r.status_code == 401 and "revoked" in r.text, f"{r.status_code} {r.text}")
r = c.post("/auth/refresh", headers=H(t4["access_token"]), params={"refresh_token": t4["refresh_token"]})
check("genuine token after hash-mismatch revocation -> 401", r.status_code == 401, f"{r.status_code} {r.text}")

print("== logout ==")
t5 = login("noroles", "noroles-pw").json()
r = c.post("/auth/logout", headers=H(t5["access_token"]))
check("logout 200", r.status_code == 200, r.status_code)
r = c.get("/auth/me", headers=H(t5["access_token"]))
check("access token rejected after logout (docstring: 'Revoke current access token')", r.status_code == 401, f"{r.status_code}")
r = c.post("/auth/refresh", headers=H(t5["access_token"]), params={"refresh_token": t5["refresh_token"]})
check("refresh token rejected after logout", r.status_code == 401, f"{r.status_code}")

print("== disable user after issuance ==")
t6 = login("noroles", "noroles-pw").json()
db = ap.SessionLocal(); u = db.query(models.User).filter_by(username="noroles").one(); u.disabled = True; db.commit(); db.close()
r = c.get("/auth/me", headers=H(t6["access_token"]))
check("disabled after issuance -> 401", r.status_code == 401, r.status_code)
db = ap.SessionLocal(); u = db.query(models.User).filter_by(username="noroles").one(); u.disabled = False; db.commit(); db.close()

print("== DB query on access-token validation (README: 'no database call') ==")
from sqlalchemy import event
counter = {"n": 0}
def _cnt(*a, **k):
    counter["n"] += 1
event.listen(ap.engine, "before_cursor_execute", _cnt)
t7 = login("noroles", "noroles-pw").json()
counter["n"] = 0
r = c.get("/auth/me", headers=H(t7["access_token"]))
check("GET /auth/me issues 0 SQL statements", counter["n"] == 0, f"status={r.status_code} sql_statements={counter['n']}")
event.remove(ap.engine, "before_cursor_execute", _cnt)

print()
fails = [n for n, ok, _ in common.RESULTS if not ok]
print(f"{len(common.RESULTS)} checks, {len(fails)} FAIL")
for n in fails:
    print("  FAIL:", n)
