"""Claim canvas_siem.py:232-234: 'set tcp=True and configure your forwarder to receive UDP'. Forwarder set up as told (UDP listener)."""
import sys, socket, asyncio
sys.path.insert(0, "/home/user/CylicAmp/other_projects/security_platform")
import canvas_siem as s
from canvas_telemetry import TelemetryEvent, EventType
u = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); u.bind(("127.0.0.1", 0)); port = u.getsockname()[1]; u.settimeout(1.0)
exp = s.SyslogExporter(host="127.0.0.1", port=port, tcp=True)
try:
    asyncio.run(exp.export(TelemetryEvent(event=EventType.SCAN_COMPLETE))); print("tcp=True export returned normally")
except Exception as e:
    print("tcp=True export to the UDP forwarder port:", type(e).__name__, e)
try:
    print("UDP forwarder received:", u.recvfrom(4096)[0][:30])
except socket.timeout:
    print("UDP forwarder received: nothing")
asyncio.run(s.SyslogExporter(host="127.0.0.1", port=port).export(TelemetryEvent(event=EventType.SCAN_COMPLETE)))
print("control tcp=False -> UDP forwarder received:", u.recvfrom(4096)[0][:30])
