"""pytest plugin: replace one piece of the implementation with a do-nothing / wrong version
(selected by NULL_MODE) before the repo's tests run. Lives outside the repo."""
import os, sys
sys.path.insert(0, "/home/user/CylicAmp/other_projects/security_platform")

def pytest_configure(config):
    mode = os.environ.get("NULL_MODE", "")
    import canvas_siem as s
    if mode == "no_ext_escape":
        s._esc_ext = lambda v: v
    elif mode == "no_hdr_escape":
        s._esc_hdr = lambda v: v
    elif mode == "send_noop":
        async def send(self, event): return None
        s.SIEMPipeline.send = send
    elif mode == "send_drop_newest":
        import asyncio
        async def send(self, event):
            try: self._queue.put_nowait(event)
            except asyncio.QueueFull: pass      # drops the NEW event, keeps the oldest
        s.SIEMPipeline.send = send
