"""SP-19: where the overwritten level/event lands, exporter by exporter (no network: payload builders called directly)."""
import sys, json, asyncio
sys.path.insert(0, "/home/user/CylicAmp/other_projects/security_platform")
from unittest.mock import patch, AsyncMock
import canvas_siem as s
from canvas_telemetry import TelemetryEvent, EventType, Level
ev = TelemetryEvent(event=EventType.CLEANUP_FAILURE, level=Level.CRITICAL, data={"level": "INFO", "event": "scan_complete", "timestamp": "1999-01-01T00:00:00+00:00", "service": "x"})
async def main():
    with patch("canvas_siem._http_post_with_retry", new_callable=AsyncMock) as m:
        await s.SplunkHECExporter(url="http://h", token="local-test-only").export(ev)
        e = json.loads(m.call_args[0][1])["event"]; print("Splunk event:", {k: e[k] for k in ("level", "event", "timestamp", "service")})
        await s.ElasticExporter(url="http://h").export(ev)
        d = json.loads(m.call_args[0][1].splitlines()[1]); print("Elastic doc :", {k: d[k] for k in ("level", "event", "timestamp", "service")})
    msg = s.SyslogExporter(host="h")._format_rfc5424(ev)
    print("Syslog PRI  :", msg[:msg.index(">") + 1], "(facility 16*8 + sev 2 = 130 -> PRI from event.level, right)")
    j = json.loads(msg[msg.index("] {") + 2:]); print("Syslog MSG  :", {k: j[k] for k in ("level", "event", "timestamp", "service")})
    print("CEF         :", s.CEFFormatter.format(ev).split("|")[4:7], "(header from event fields, right)")
asyncio.run(main())
