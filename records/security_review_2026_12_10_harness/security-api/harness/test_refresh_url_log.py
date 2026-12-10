"""Where does the refresh token travel? Run uvicorn with its default access log
and look for the token in the log line."""
import os, time, threading, logging, io
os.environ["NO_PROXY"] = "127.0.0.1,localhost"; os.environ["no_proxy"] = "127.0.0.1,localhost"
import common
api, ap, routes, models, pow_, powc = common.load()
import uvicorn, httpx
app = common.make_app(api)
common.add_user(ap, models, "noroles", "noroles-pw")
buf = io.StringIO()
srv = uvicorn.Server(uvicorn.Config(app, host="127.0.0.1", port=58124, log_level="info", access_log=True))
th = threading.Thread(target=srv.run, daemon=True); th.start()
while not srv.started:
    time.sleep(0.05)
h = logging.StreamHandler(buf); logging.getLogger("uvicorn.access").addHandler(h)
U = "http://127.0.0.1:58124"
t = httpx.post(U + "/auth/token", data={"username": "noroles", "password": "noroles-pw"}).json()
r = httpx.post(U + "/auth/refresh", params={"refresh_token": t["refresh_token"]},
               headers={"Authorization": f"Bearer {t['access_token']}"})
time.sleep(0.3)
line = [l for l in buf.getvalue().splitlines() if "/auth/refresh" in l][0]
print("refresh status:", r.status_code)
print("access-log line (truncated):", line[:140], "...")
common.check("refresh token absent from the server access log", t["refresh_token"] not in buf.getvalue(),
             "full refresh token appears in the access log line")
srv.should_exit = True; th.join(timeout=5)
