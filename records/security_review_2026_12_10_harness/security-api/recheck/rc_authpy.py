"""Re-check F24 and the auth.py half of F13 (auth.py loaded standalone; it has no relative imports)."""
import os, sys, importlib.util, warnings
warnings.filterwarnings("ignore")
sys.dont_write_bytecode = True
os.environ["JWT_SECRET"] = "local-test-only-local-test-only-ABCDEFGH"
os.environ["TEST_USERS"] = "admin:$2b$12$abcdefghijklmnopqrstuuSomeDummyHashValueForTestOnly00,analyst:x"
spec = importlib.util.spec_from_file_location("authpy", "/home/user/CylicAmp/security/api/auth.py")
a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
print("TEST_USERS set ->", "_USERS_DB =", a._USERS_DB, "| get_user('admin') =", a.get_user("admin"))

from fastapi import FastAPI
from fastapi.testclient import TestClient
app = FastAPI(); app.include_router(a.auth_router)
c = TestClient(app, raise_server_exceptions=False)
r = c.post("/auth/token", data={"username": "admin", "password": "x"}); print("login admin (TEST_USERS):", r.status_code, r.text)

# inject a user by code to test the rest
a._USERS_DB["admin"] = a.UserInDB(username="admin", hashed_password=a.get_password_hash("admin-pw"), roles=[a.Role.ADMIN])
r = c.post("/auth/token", data={"username": "admin", "password": "admin-pw"}); print("login injected admin:", r.status_code)
rt = r.json()["refresh_token"]
ok = sum(c.post("/auth/refresh", params={"refresh_token": rt}).status_code == 200 for _ in range(5))
print(f"auth.py same refresh token accepted {ok}/5 times")
for n in (72, 73, 100):
    r = c.post("/auth/token", data={"username": "admin", "password": "A" * n}); print(f"auth.py login password 'A'*{n}:", r.status_code, r.text[:60])
