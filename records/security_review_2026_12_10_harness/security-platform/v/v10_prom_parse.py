"""SP-10: feed StructuredLogger.prometheus_exposition() output to prometheus_client's text parser."""
import io, sys
sys.path.insert(0, "/home/user/CylicAmp/other_projects/security_platform")
from canvas_telemetry import StructuredLogger, EventType
from prometheus_client.parser import text_string_to_metric_families

def parse(label, text):
    try:
        out = [(s.name, s.labels, s.value) for fam in text_string_to_metric_families(text) for s in fam.samples]
        print(f"{label}: parsed -> {out}")
    except Exception as e:
        print(f"{label}: parser error {type(e).__name__}: {str(e)[:100]}")

# value with a quote + newline that forges a second sample (no trailing garbage this time)
lg = StructuredLogger(stream=io.StringIO())
lg.connector_failure(connector='x"} 0\ncanvas_security_cleanup_failure_total{service="forged', error="e")
text = lg.prometheus_exposition(); print(text)
parse("injected label value", text)
# a plain value with a double quote (no attack), e.g. a connector named a"b
lg = StructuredLogger(stream=io.StringIO()); lg.connector_failure(connector='a"b', error="e")
parse('connector a"b', lg.prometheus_exposition())
# caller-supplied 'service' label
lg = StructuredLogger(stream=io.StringIO()); lg.emit(EventType.PLATFORM_ERROR, labels={"service": "other"})
t = lg.prometheus_exposition(); print(t.splitlines()[-1]); parse("duplicate service label", t)
# control: an ordinary label set parses
lg = StructuredLogger(stream=io.StringIO()); lg.connector_failure(connector="container_scanner", error="e")
parse("ordinary labels (control)", lg.prometheus_exposition())
