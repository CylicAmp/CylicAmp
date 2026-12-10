import sys, io, asyncio, subprocess, time, json
sys.path.insert(0, "/home/user/CylicAmp/other_projects/security_platform")
import canvas_siem as s, canvas_security as cs
from canvas_telemetry import TelemetryEvent, EventType, StructuredLogger
# NDJSON: value with newline stays one line
buf = io.StringIO(); lg = StructuredLogger(stream=buf)
lg.policy_violation("target", "a\nb", "bad")
print("NDJSON lines for one event with newline in value:", buf.getvalue().count("\n"), json.loads(buf.getvalue())["value"] == "a\nb")
# drop-oldest really drops oldest
async def q():
    p = s.SIEMPipeline([], queue_size=2)
    evs = [TelemetryEvent(event=EventType.SCAN_COMPLETE, data={"i": i}) for i in range(3)]
    for e in evs: await p.send(e)
    return [p._queue.get_nowait().data["i"] for _ in range(p._queue.qsize())]
print("queue after sending 0,1,2 into size-2 queue:", asyncio.run(q()))
# real zombie child of this process
child = subprocess.Popen(["true"]); time.sleep(0.3)
print("count_zombies with one real un-waited child:", cs.HostProcessTelemetry.count_zombies()); child.wait()
print("after wait:", cs.HostProcessTelemetry.count_zombies())
