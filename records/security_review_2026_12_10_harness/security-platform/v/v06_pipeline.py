"""SP-06 / SP-07 controls: separate the effect of a dead exporter from a burst that never yields."""
import sys, asyncio, time, logging
sys.path.insert(0, "/home/user/CylicAmp/other_projects/security_platform")
import canvas_siem as s
from canvas_telemetry import TelemetryEvent, EventType

drops = []
class H(logging.Handler):
    def emit(self, rec):
        if "dropping oldest" in rec.getMessage(): drops.append(1)
logging.getLogger("canvas_siem").addHandler(H()); logging.getLogger("canvas_siem").propagate = False

class Rec(s.SIEMExporter):
    def __init__(self, fail=False, delay=0.0): self.got = []; self.fail = fail; self.delay = delay
    async def export(self, ev):
        if self.delay: await asyncio.sleep(self.delay)
        if self.fail: raise RuntimeError("down")
        self.got.append(ev.data.get("i"))

async def steady(dead: bool):
    drops.clear()
    ok = Rec(); exps = [Rec(fail=True), ok] if dead else [Rec(), ok]
    p = s.SIEMPipeline(exps, queue_size=5); p.start()
    t0 = time.monotonic()
    for i in range(20):                       # 20 events, one every 0.1 s, yielding between sends
        await p.send(TelemetryEvent(event=EventType.SCAN_COMPLETE, data={"i": i}))
        await asyncio.sleep(0.1)
    await asyncio.sleep(0.3)
    await p.stop()
    print(f"SP-06 steady 10 ev/s for 2 s, queue_size=5, one exporter {'DOWN' if dead else 'up  '}: "
          f"healthy exporter received {len(ok.got)} of 20 (ids {ok.got}), 'dropping oldest' warnings={len(drops)}, {time.monotonic()-t0:.1f}s")

async def burst_all_healthy():
    drops.clear()
    ok = Rec(); p = s.SIEMPipeline([Rec(), ok], queue_size=3); p.start()
    for i in range(10): await p.send(TelemetryEvent(event=EventType.SCAN_COMPLETE, data={"i": i}))
    await asyncio.sleep(0.2); await p.stop()
    print(f"control (reviewer's part c, but ALL exporters healthy): 10-event burst into queue_size=3 -> received {ok.got}, drops={len(drops)}")

async def stop_flush():
    ok = Rec(delay=0.05); p = s.SIEMPipeline([ok]); p.start()
    for i in range(5): await p.send(TelemetryEvent(event=EventType.SCAN_COMPLETE, data={"i": i}))
    await asyncio.sleep(0.07)                 # drain loop has started and shipped one event
    await p.stop()
    print(f"SP-07 drain running, 5 queued, stop(): exported {ok.got}, still in queue {p._queue.qsize()}")

async def main():
    await burst_all_healthy()
    await steady(dead=False)
    await steady(dead=True)
    await stop_flush()
asyncio.run(main())
