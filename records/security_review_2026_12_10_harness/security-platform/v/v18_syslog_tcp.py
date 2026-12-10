"""SP-18 without artificial delays: (1) concurrent first exports, unpatched socket, many trials;
(2) after the peer drops, a NEW exporter on the same listener works while the old one keeps failing."""
import sys, asyncio, socket, threading, time
sys.path.insert(0, "/home/user/CylicAmp/other_projects/security_platform")
import canvas_siem as s
from canvas_telemetry import TelemetryEvent, EventType
ev = TelemetryEvent(event=EventType.SCAN_COMPLETE)

srv = socket.socket(); srv.bind(("127.0.0.1", 0)); srv.listen(512); port = srv.getsockname()[1]
conns = []; stop = False
def acc():
    srv.settimeout(0.2)
    while not stop:
        try: c, _ = srv.accept(); conns.append(c)
        except socket.timeout: pass
th = threading.Thread(target=acc); th.start()
errs = {}
async def trial():
    exp = s.SyslogExporter(host="127.0.0.1", port=port, tcp=True)
    rs = await asyncio.gather(*[exp.export(ev) for _ in range(4)], return_exceptions=True)
    for r in rs:
        if isinstance(r, Exception): errs[type(r).__name__] = errs.get(type(r).__name__, 0) + 1
    await exp.close()
TRIALS = 200
async def run_all():
    for _ in range(TRIALS): await trial()
try:
    asyncio.run(run_all())
finally:
    time.sleep(0.5); stop = True; th.join()
print(f"SP-18 race, no patching: {TRIALS} exporters x 4 concurrent first exports -> {len(conns)} TCP connections (no race would give {TRIALS}); failed exports: {errs}")
for c in conns: c.close()
srv.close()

# reconnect
srv = socket.socket(); srv.bind(("127.0.0.1", 0)); srv.listen(8); port = srv.getsockname()[1]
got = []
def server():
    c, _ = srv.accept(); c.close()                  # first connection: peer drops it
    srv.settimeout(2.0)
    try:
        while True:
            c, _ = srv.accept(); got.append(c.recv(4096)); c.close()
    except socket.timeout: pass
th = threading.Thread(target=server); th.start()
old = s.SyslogExporter(host="127.0.0.1", port=port, tcp=True)
res = []
for i in range(4):
    try: asyncio.run(old.export(ev)); res.append("ok")
    except Exception as e: res.append(type(e).__name__)
    time.sleep(0.1)
new = s.SyslogExporter(host="127.0.0.1", port=port, tcp=True)
asyncio.run(new.export(ev)); asyncio.run(new.close())
th.join()
print("SP-18 old exporter after peer drop:", res, "| new exporter on same listener delivered:", len(got), "message(s), first bytes", got[0][:20] if got else None)
srv.close()
