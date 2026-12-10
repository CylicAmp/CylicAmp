"""JWT_EXPIRE_MINUTES=30: does the login response's expires_in follow the token?"""
import os, time
os.environ["JWT_EXPIRE_MINUTES"] = "30"
import common
api, ap, routes, models, pow_, powc = common.load()
from fastapi.testclient import TestClient
from jose import jwt

c = TestClient(common.make_app(api), raise_server_exceptions=False)
common.add_user(ap, models, "noroles", "noroles-pw")
t = c.post("/auth/token", data={"username": "noroles", "password": "noroles-pw"}).json()
life = jwt.get_unverified_claims(t["access_token"])["exp"] - time.time()
print(f"ACCESS_TOKEN_EXPIRE_MINUTES={ap.ACCESS_TOKEN_EXPIRE_MINUTES} token lifetime={life:.0f}s expires_in(login)={t['expires_in']}")
r = c.post("/auth/refresh", headers={"Authorization": f"Bearer {t['access_token']}"}, params={"refresh_token": t["refresh_token"]}).json()
life2 = jwt.get_unverified_claims(r["access_token"])["exp"] - time.time()
print(f"after refresh: token lifetime={life2:.0f}s expires_in(refresh)={r['expires_in']}")
common.check("login expires_in matches token lifetime", abs(t["expires_in"] - life) < 5, f"{t['expires_in']} vs {life:.0f}")
common.check("refresh expires_in matches token lifetime", abs(r["expires_in"] - life2) < 5, f"{r['expires_in']} vs {life2:.0f}")
