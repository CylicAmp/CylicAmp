import sys, io, asyncio, json
sys.path.insert(0, "/home/user/CylicAmp/other_projects/security_platform")
import canvas_siem as s, canvas_telemetry as t, canvas_security as cs
from canvas_telemetry import TelemetryEvent, EventType, Level, StructuredLogger

# (a) Prometheus exposition: label values not escaped; caller 'service' label duplicates the built-in one
lg = StructuredLogger(stream=io.StringIO())
lg.connector_failure(connector='x"} 0\ncanvas_security_cleanup_failure_total{service="canvas_security"} 999999', error="e")
lg.emit(EventType.PLATFORM_ERROR, labels={"service": "other"})
print("(a) exposition:\n" + "\n".join("    " + l for l in lg.prometheus_exposition().splitlines()))

# (b) event data keys overwrite the event's own level/event/timestamp in every exporter payload
ev = TelemetryEvent(event=EventType.CLEANUP_FAILURE, level=Level.CRITICAL, data={"level": "INFO", "event": "scan_complete"})
print("(b) to_dict of a CRITICAL cleanup_failure carrying data{level,event}:", {k: ev.to_dict()[k] for k in ("level", "event")})

# (c) CEF: '\r' not escaped in extension values; cs1 (service) not escaped at all; colliding keys
ev = TelemetryEvent(event=EventType.POLICY_VIOLATION, level=Level.WARNING, service="svc x=1",
                    data={"value": "a\rb", "error": "E1", "reason": "R1", "finding_count": 3, "zombie_count": 7})
print("(c) CEF:", repr(s.CEFFormatter.format(ev)))

# (d) docstring usage examples
try:
    StructuredLogger(pipeline=s.SIEMPipeline([]))
    print("(d1) StructuredLogger(pipeline=...) ok")
except TypeError as e:
    print("(d1) canvas_siem docstring 'StructuredLogger(pipeline=pipeline)':", e)
print("(d2) StructuredLogger has emit_async:", hasattr(StructuredLogger, "emit_async"))
p = cs.EnhancedSecurityPlatform({})
try:
    asyncio.run(p.run_enhanced_scan(["127.0.0.1"], logger=StructuredLogger()))
    print("(d3) run_enhanced_scan(logger=) ok")
except TypeError as e:
    print("(d3) canvas_telemetry docstring 'run_enhanced_scan(targets, logger=logger)':", e)
