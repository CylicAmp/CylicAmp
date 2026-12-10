import sys, asyncio, socket, threading, time
sys.path.insert(0, "/home/user/CylicAmp/other_projects/security_platform")
from unittest.mock import patch
import canvas_security as cs, canvas_siem as s
import enhanced_security_platform_real_connectors as m
from canvas_telemetry import TelemetryEvent, EventType

# (a) count_zombies without psutil reports 0, not "unknown"
with patch.object(cs, "_PSUTIL_AVAILABLE", False):
    print("(a) count_zombies() with psutil missing ->", cs.HostProcessTelemetry.count_zombies())

# (b) _terminate_process_group signals proc.pid's group even when the process has already exited
calls = []
class Exited:
    pid = 4242; returncode = 0
    async def wait(self): return 0
c = cs.ContainerizedScannerConnector({"timeout_kill": 0.01})
with patch("os.getpgid", side_effect=lambda p: calls.append(("getpgid", p)) or 777), \
     patch("os.killpg", side_effect=lambda g, sig: calls.append(("killpg", g, int(sig)))):
    asyncio.run(c._terminate_process_group(Exited()))
print("(b) already-exited process (returncode=0): calls =", calls)

# (c) Nmap 'non-integer port IDs are rejected': int() accepts these
for pid in ["8_0", " 80 ", "+80", "٨٠"]:
    x = f'<nmaprun><host><address addr="1.2.3.4" addrtype="ipv4"/><ports><port protocol="tcp" portid="{pid}"><state state="open"/></port></ports></host></nmaprun>'
    try:
        print(f"(c) portid={pid!r} ->", m.NmapXmlParser()._parse_sync(x)[0].port)
    except ValueError as e:
        print(f"(c) portid={pid!r} -> rejected")

# (d) SyslogExporter TCP: two concurrent exports race in _get_sock -> two connections, one socket leaked
srv = socket.socket(); srv.bind(("127.0.0.1", 0)); srv.listen(8); port = srv.getsockname()[1]
conns = []
def acc():
    srv.settimeout(1.5)
    try:
        while True:
            c_, _ = srv.accept(); conns.append(c_)
    except socket.timeout: pass
th = threading.Thread(target=acc); th.start()
real_socket = socket.socket
class SlowSock(real_socket):
    def __init__(self, *a, **k):
        time.sleep(0.2); super().__init__(*a, **k)
exp = s.SyslogExporter(host="127.0.0.1", port=port, tcp=True)
async def two():
    ev = TelemetryEvent(event=EventType.SCAN_COMPLETE)
    await asyncio.gather(exp.export(ev), exp.export(ev))
with patch("canvas_siem.socket.socket", SlowSock):
    asyncio.run(two())
th.join()
print("(d) two concurrent exports on one SyslogExporter(tcp=True): TCP connections opened =", len(conns))
for c_ in conns: c_.close()
srv.close()
