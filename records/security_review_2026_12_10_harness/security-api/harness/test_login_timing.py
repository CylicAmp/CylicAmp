"""Login response time: existing user + wrong password vs unknown user."""
import time, statistics
import common
api, ap, routes, models, pow_, powc = common.load()
from fastapi.testclient import TestClient
c = TestClient(common.make_app(api), raise_server_exceptions=False)
common.add_user(ap, models, "alice", "alice-pw")
def t(u):
    xs = []
    for _ in range(8):
        s = time.perf_counter(); r = c.post("/auth/token", data={"username": u, "password": "wrong"}); xs.append(time.perf_counter() - s)
        assert r.status_code == 401
    return statistics.median(xs) * 1000
known, unknown = t("alice"), t("nobody-here")
print(f"median 401 latency: existing user {known:.1f} ms, unknown user {unknown:.1f} ms")
common.check("login latency does not reveal whether the username exists", abs(known - unknown) < 0.25 * max(known, unknown),
             f"{known:.1f} ms vs {unknown:.1f} ms")
