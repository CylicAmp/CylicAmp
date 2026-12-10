"""Connector: allowlists never enforced; scanner exit code ignored; cleanup name mismatch;
partial execution before a bad target; cleanup rc ignored."""
import asyncio, sys, os
sys.path.insert(0, "/home/user/CylicAmp/other_projects/security_platform")
from unittest.mock import patch
import canvas_security as cs

async def main():
    # (a) engine/image allowlist configured, connector still runs a different engine and image
    cfg = {"container_engine": "/bin/echo", "image_name": "evil:latest",
           "allowed_engines": ["docker"], "allowed_images": ["security-scanner-image:latest"]}
    c = cs.ContainerizedScannerConnector(cfg)
    r = await c.search(["127.0.0.1"])
    print("(a) disallowed engine+image executed:", r.success, repr(r.findings[0].raw_output))

    # (b) scanner process fails (exit 1, nothing on stdout) -> reported as success with an empty finding
    c = cs.ContainerizedScannerConnector({"container_engine": "/bin/false", "image_name": "x"})
    r = await c.search(["8.8.8.8"])
    print("(b) failing scanner:", "success=", r.success, "failed=", r.failed, "error=", r.error,
          "raw_output=", repr(r.findings[0].raw_output))
    # same through the platform
    p = cs.EnhancedSecurityPlatform({"connectors": {"container_scanner": {"enabled": True,
                                     "container_engine": "/bin/false"}}})
    pr = await p.run_enhanced_scan(["8.8.8.8"])
    cr = pr.connector_results[0]
    print("(b') platform result for failing scanner: success=", cr.success, "failed=", cr.failed, "error=", cr.error)

    # (c) timeout path: the run command never names the container, cleanup removes 'scan-<target>'
    calls = []
    class Hang:
        pid = 999999; returncode = None
        async def communicate(self):
            await asyncio.sleep(5); return b"", b""
        async def wait(self):
            return 0
    class Done:
        pid = 1; returncode = 1
        async def communicate(self):
            return b"", b"Error: No such container: scan-1.1.1.1\n"
    seq = [Hang(), Done()]
    async def fake_exec(*cmd, **kw):
        calls.append(list(cmd)); return seq.pop(0)
    c = cs.ContainerizedScannerConnector({"container_engine": "docker", "image_name": "img",
                                          "timeout_term": 0.01, "timeout_kill": 0.01})
    with patch("asyncio.create_subprocess_exec", fake_exec), patch("os.killpg"), patch("os.getpgid", return_value=1):
        r = await c.search(["1.1.1.1"])
    print("(c) run cmd    :", calls[0])
    print("(c) cleanup cmd:", calls[1])
    print("(c) '--name' in run cmd:", any(a.startswith("--name") for a in calls[0]))
    print("(c) cleanup rc=1 ('No such container') still returns:", r.success, [f.raw_output for f in r.findings])

    # (d) second target invalid: first target's scan already ran, its result is thrown away
    ran = []
    class Ok:
        pid = 1; returncode = 0
        async def communicate(self): return b"22/tcp open ssh", b""
    async def fake_exec2(*cmd, **kw):
        ran.append(cmd[-1]); return Ok()
    p = cs.EnhancedSecurityPlatform({"connectors": {"container_scanner": {"enabled": True, "image_name": "img"}}})
    with patch("asyncio.create_subprocess_exec", fake_exec2):
        pr = await p.run_enhanced_scan(["10.0.0.5", "bad;target"])
    cr = pr.connector_results[0]
    print("(d) scans executed:", ran, "-> platform findings:", cr.findings, "failed:", cr.failed, "error:", cr.error)

asyncio.run(main())
