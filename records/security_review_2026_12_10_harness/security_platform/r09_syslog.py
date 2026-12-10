import sys, socket, threading, time, asyncio, re
sys.path.insert(0, "/home/user/CylicAmp/other_projects/security_platform")
import canvas_siem as s
from canvas_telemetry import TelemetryEvent, EventType, Level, StructuredLogger
import io

exp = s.SyslogExporter(host="127.0.0.1", port=1)
# (a) RFC 5424 sec 6.3.3: '"', '\\' and ']' MUST be escaped inside PARAM-VALUE. Only '"' is (removed).
for v in ['abc]', 'abc\\', 'a] [forged@1 admin="yes']:
    ev = TelemetryEvent(event=EventType.POLICY_VIOLATION, level=Level.WARNING, data={"value": v}, timestamp="2026-12-10T00:00:00+00:00")
    m = exp._format_rfc5424(ev)
    sd = m.split(" ", 6)[6]
    print("(a) value", repr(v), "-> SD:", sd[: sd.index("] {") + 1 if "] {" in sd else 80])

# (b) TCP mode framing is newline-delimited; a newline inside a data value is copied raw into the SD block
recv = []
srv = socket.socket(); srv.bind(("127.0.0.1", 0)); srv.listen(1); port = srv.getsockname()[1]
def accept():
    c, _ = srv.accept(); buf = b""
    c.settimeout(1.0)
    try:
        while True:
            d = c.recv(65536)
            if not d: break
            buf += d
    except socket.timeout: pass
    recv.append(buf); c.close()
th = threading.Thread(target=accept); th.start()
tcp = s.SyslogExporter(host="127.0.0.1", port=port, tcp=True)
evil = 'bad\n<10>1 2026-12-10T00:00:00+00:00 fw01 auth - - - user root logged in from console'
ev = TelemetryEvent(event=EventType.POLICY_VIOLATION, level=Level.WARNING,
                    data={"field": "target", "value": evil, "reason": "forbidden chars"})
asyncio.run(tcp.export(ev))
th.join()
lines = recv[0].decode().split("\n")
print(f"(b) one export over TCP -> receiver splits into {len([l for l in lines if l])} frames:")
for l in lines:
    if l: print("     frame:", l[:110])
asyncio.run(tcp.close()); srv.close()

# (c) TCP: after the peer drops the connection the exporter never reconnects
srv = socket.socket(); srv.bind(("127.0.0.1", 0)); srv.listen(5); port = srv.getsockname()[1]
def accept_close():
    c, _ = srv.accept(); c.close()
threading.Thread(target=accept_close).start()
tcp = s.SyslogExporter(host="127.0.0.1", port=port, tcp=True)
ev = TelemetryEvent(event=EventType.SCAN_COMPLETE)
res = []
for i in range(4):
    try:
        asyncio.run(tcp.export(ev)); res.append("ok")
    except Exception as e:
        res.append(type(e).__name__)
    time.sleep(0.1)
# listener is still up and accepting; a fresh connection would work
print("(c) exports after peer closed (listener still accepting):", res)
srv.close()
