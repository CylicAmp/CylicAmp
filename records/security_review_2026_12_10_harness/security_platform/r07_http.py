"""_http_post_with_retry against local fake servers (127.0.0.1 only)."""
import sys, asyncio, json
sys.path.insert(0, "/home/user/CylicAmp/other_projects/security_platform")
import canvas_siem as s
from canvas_telemetry import TelemetryEvent, EventType

async def serve(reply: bytes):
    hits = {"n": 0, "req": b""}
    async def h(r, w):
        hits["n"] += 1
        data = await r.read(65536)
        hits["req"] = data
        if reply: w.write(reply); await w.drain()
        w.close()
    srv = await asyncio.start_server(h, "127.0.0.1", 0)
    return srv, srv.sockets[0].getsockname()[1], hits

async def case(label, reply, exporter_factory):
    srv, port, hits = await serve(reply)
    exp = exporter_factory(port)
    try:
        await exp.export(TelemetryEvent(event=EventType.SCAN_COMPLETE))
        out = "returned normally (treated as delivered)"
    except Exception as e:
        out = f"raised {type(e).__name__}: {e}"
    srv.close(); await srv.wait_closed()
    print(f"{label}: connections={hits['n']} -> {out}")
    return hits

async def main():
    splunk = lambda port: s.SplunkHECExporter(url=f"http://127.0.0.1:{port}", token="local-test-only")
    elastic = lambda port: s.ElasticExporter(url=f"http://127.0.0.1:{port}")
    await case("(a) server closes without any response", b"", splunk)
    await case("(b) server answers 301 redirect      ", b"HTTP/1.1 301 Moved Permanently\r\nLocation: https://x/\r\nContent-Length: 0\r\n\r\n", splunk)
    await case("(c) server answers 503 (retry claim)  ", b"HTTP/1.1 503 Service Unavailable\r\nContent-Length: 0\r\n\r\n", splunk)
    body = json.dumps({"took": 1, "errors": True, "items": [{"index": {"status": 400, "error": {"type": "mapper_parsing_exception"}}}]}).encode()
    await case("(d) Elastic bulk 200 with errors:true ", b"HTTP/1.1 200 OK\r\nContent-Type: application/json\r\nContent-Length: %d\r\n\r\n" % len(body) + body, elastic)
    # (e) verify_tls is never read
    import inspect
    src = inspect.getsource(s)
    print("(e) occurrences of 'verify_tls' in canvas_siem.py:", src.count("verify_tls"), "(declaration only)")
    print("    _MAX_RETRIES referenced outside its declaration:", src.count("_MAX_RETRIES") - 1)

asyncio.run(main())
