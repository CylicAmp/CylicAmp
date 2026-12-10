import sys, asyncio, time
sys.path.insert(0, "/home/user/CylicAmp/other_projects/security_platform")
from unittest.mock import AsyncMock, patch
import canvas_siem as s
from canvas_telemetry import TelemetryEvent, EventType, Level

class Rec(s.SIEMExporter):
    def __init__(self, fail=False, delay=0.0): self.n = 0; self.fail = fail; self.delay = delay
    async def export(self, ev):
        if self.delay: await asyncio.sleep(self.delay)
        if self.fail: raise RuntimeError("down")
        self.n += 1

async def main():
    ev = TelemetryEvent(event=EventType.SCAN_COMPLETE)
    # (a) one dead exporter -> healthy exporter receives the same event 4 times
    for order in ("dead,healthy", "healthy,dead"):
        dead, ok = Rec(fail=True), Rec()
        exps = [dead, ok] if order == "dead,healthy" else [ok, dead]
        p = s.SIEMPipeline(exps)
        slept = []
        async def fake_sleep(d): slept.append(d)
        with patch("canvas_siem.asyncio.sleep", fake_sleep):
            await p._ship(ev)
        print(f"(a) exporters [{order}]: healthy exporter received {ok.n} copies of 1 event; backoff sleeps {slept} = {sum(slept)} s per event")

    # (b) stop() says 'Flush remaining events' -- queued events are discarded
    ok = Rec()
    p = s.SIEMPipeline([ok]); p.start()
    for _ in range(5): await p.send(ev)
    await p.stop()
    print(f"(b) sent 5, stop() returned: exported={ok.n}, left in queue={p._queue.qsize()}")

    # (c) with one slow exporter the drain loop is the bottleneck: 1 s/event dead exporter real time
    dead, ok = Rec(fail=True), Rec()
    p = s.SIEMPipeline([dead, ok], queue_size=3); p.start()
    t0 = time.monotonic()
    for _ in range(10): await p.send(ev)
    await asyncio.sleep(0.2)
    await p.stop()
    print(f"(c) queue_size=3, 10 events sent while one exporter is down: healthy exporter got {ok.n} events in {time.monotonic()-t0:.1f}s")

asyncio.run(main())
