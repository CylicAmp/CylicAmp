"""SP-12 support: what the CEF tests actually see, and what test_exporter_failure_does_not_block_other_exporters lets through."""
import sys, asyncio, time
sys.path.insert(0, "/home/user/CylicAmp/other_projects/security_platform")
from unittest.mock import AsyncMock
import canvas_siem as s
from canvas_telemetry import TelemetryEvent, EventType, Level
ev = TelemetryEvent(event=EventType.SCAN_TIMEOUT, level=Level.WARNING, service="test", data={"reason": "key=value"}, timestamp="2026-08-30T12:00:00+00:00")
ext = s.CEFFormatter.format(ev).split("|", 7)[7]
print("real escaping   : ext=%r  'reason' in ext: %s" % (ext, "reason" in ext))
real = s._esc_ext; s._esc_ext = lambda v: v
ext0 = s.CEFFormatter.format(ev).split("|", 7)[7]; s._esc_ext = real
print("escaping removed: ext=%r  test's assertion expression -> %s" % (ext0,
      ("key\\=value" in ext0 or "key=value" not in ext0.split("reason")[1:][0] if "reason" in ext0 else True)))
hdr = s.CEFFormatter.format(TelemetryEvent(event=EventType.SCAN_TIMEOUT)).split("|")[:7]
print("header fields the pipe test formats:", hdr, "-> any '|' inside a field:", any("|" in f for f in hdr))

async def main():
    exp1 = AsyncMock(spec=s.SplunkHECExporter); exp1.export.side_effect = RuntimeError("Splunk down")
    exp2 = AsyncMock(spec=s.SyslogExporter)
    p = s.SIEMPipeline([exp1, exp2], queue_size=10)
    t0 = time.monotonic(); await p._ship(ev)
    print("exporter-failure test body: exp2.export.called=%s call_count=%d (1 event), elapsed %.1fs" % (exp2.export.called, exp2.export.call_count, time.monotonic() - t0))
import logging; logging.disable(logging.CRITICAL)
asyncio.run(main())
