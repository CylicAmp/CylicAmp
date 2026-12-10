import sys, asyncio, ssl
sys.path.insert(0, "/home/user/CylicAmp/other_projects/security_platform")
import canvas_siem as s
from canvas_telemetry import TelemetryEvent, EventType
D = "/tmp/claude-0/-home-user-CylicAmp/98ad5857-685b-52cf-858d-0ceafb944d3b/scratchpad/secreview/security_platform"
async def main():
    ctx = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH); ctx.load_cert_chain(f"{D}/cert.pem", f"{D}/key.pem")
    async def h(r, w):
        try:
            await r.read(65536); w.write(b"HTTP/1.1 200 OK\r\nContent-Length: 0\r\n\r\n"); await w.drain()
        except Exception: pass
        w.close()
    srv = await asyncio.start_server(h, "127.0.0.1", 0, ssl=ctx)
    port = srv.sockets[0].getsockname()[1]
    exp = s.SplunkHECExporter(url=f"https://127.0.0.1:{port}", token="local-test-only", verify_tls=False)
    try:
        await exp.export(TelemetryEvent(event=EventType.SCAN_COMPLETE)); print("verify_tls=False: delivered")
    except Exception as e:
        print("verify_tls=False against self-signed HEC:", type(e).__name__, str(e)[:80])
    srv.close()
asyncio.run(main())
