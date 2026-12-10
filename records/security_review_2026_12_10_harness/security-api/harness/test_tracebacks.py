"""Show the exception behind each 500 seen in test_auth_flow.py."""
import traceback
import common

api, ap, routes, models, pow_, powc = common.load()
from fastapi.testclient import TestClient

app = common.make_app(api)
c = TestClient(app, raise_server_exceptions=True)
common.add_user(ap, models, "admin", "admin-pw", roles=["admin"])
common.add_user(ap, models, "noroles", "noroles-pw", roles=[])


def last(e):
    tb = traceback.extract_tb(e.__traceback__)
    frames = [f for f in tb if "security/api" in f.filename]
    where = f"{frames[-1].filename.split('CylicAmp/')[-1]}:{frames[-1].lineno}" if frames else "?"
    return f"{type(e).__name__}: {str(e).splitlines()[0][:160]} (last repo frame {where})"


print("1) login with a 100-byte password:")
try:
    c.post("/auth/token", data={"username": "noroles", "password": "A" * 100})
except Exception as e:
    print("   ", last(e))

print("2) login with a 73-byte password:")
try:
    r = c.post("/auth/token", data={"username": "noroles", "password": "A" * 73})
    print("    status", r.status_code)
except Exception as e:
    print("   ", last(e))

print("3) get_password_hash of a 100-byte password:")
try:
    ap.get_password_hash("A" * 100)
    print("    ok")
except Exception as e:
    print("   ", last(e))

print("4) GET /auth/me for a user holding role 'admin':")
tok = c.post("/auth/token", data={"username": "admin", "password": "admin-pw"}).json()
try:
    c.get("/auth/me", headers={"Authorization": f"Bearer {tok['access_token']}"})
except Exception as e:
    print("   ", last(e))
    print("    pydantic detail:", " | ".join(str(e).splitlines()[1:3]))

print("5) POST /auth/refresh for a user holding role 'admin':")
try:
    r = c.post("/auth/refresh", headers={"Authorization": f"Bearer {tok['access_token']}"},
               params={"refresh_token": tok["refresh_token"]})
    print("    status", r.status_code)
except Exception as e:
    print("   ", last(e))
