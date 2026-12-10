"""Independent re-check of SP-01, SP-02, SP-23 against the repo code (no mocks for a, b)."""
import asyncio, os, subprocess, sys
sys.path.insert(0, "/home/user/CylicAmp/other_projects/security_platform")
import canvas_security as cs

async def main():
    # SP-01: allowlist configured, engine/image outside it
    cfg = {"container_engine": "/bin/echo", "image_name": "evil:latest",
           "allowed_engines": ["docker"], "allowed_images": ["security-scanner-image:latest"]}
    c = cs.ContainerizedScannerConnector(cfg)
    try:
        c.policy.validate_engine_and_image(c.engine, c.image)
        print("SP-01 policy object on same config: accepted")
    except ValueError as e:
        print("SP-01 policy object on same config: rejects ->", e)
    r = await c.search(["127.0.0.1"])
    print("SP-01 connector.search on same config: success=%s output=%r" % (r.success, r.findings[0].raw_output))

    # SP-02: the real docker CLI with its daemon unreachable (DOCKER_HOST points at a missing socket)
    os.environ["DOCKER_HOST"] = "unix:///nonexistent/docker.sock"
    p = subprocess.run(["docker", "run", "--rm", "--network=none", "img", "8.8.8.8"], capture_output=True, text=True)
    print("SP-02 direct docker run: rc=%d stderr=%r" % (p.returncode, p.stderr.strip()[:90]))
    c = cs.ContainerizedScannerConnector({"container_engine": "docker", "image_name": "img"})
    r = await c.search(["8.8.8.8"])
    print("SP-02 connector on same command: success=%s failed=%s error=%s raw_output=%r" % (r.success, r.failed, r.error, r.findings[0].raw_output))
    plat = cs.EnhancedSecurityPlatform({"connectors": {"container_scanner": {"enabled": True, "image_name": "img"}}})
    pr = await plat.run_enhanced_scan(["8.8.8.8"])
    cr = pr.connector_results[0]
    print("SP-02 platform: success=%s failed=%s error=%s findings=%s" % (cr.success, cr.failed, cr.error, [(f.target, f.raw_output) for f in cr.findings]))

    # SP-23: real processes; first target is scanned (side effect file), second target invalid
    marker = os.path.join(os.path.dirname(__file__), "sp23_marker.txt")
    if os.path.exists(marker): os.remove(marker)
    eng = os.path.join(os.path.dirname(__file__), "sp23_engine.sh")
    with open(eng, "w") as f:
        f.write('#!/bin/sh\necho "scanned $5" >> %s\necho "22/tcp open ssh"\n' % marker)
    os.chmod(eng, 0o755)
    plat = cs.EnhancedSecurityPlatform({"connectors": {"container_scanner": {"enabled": True, "container_engine": eng, "image_name": "img"}}})
    pr = await plat.run_enhanced_scan(["10.0.0.5", "bad;target"])
    cr = pr.connector_results[0]
    print("SP-23 marker file (scans that ran):", open(marker).read().strip().splitlines())
    print("SP-23 platform result: findings=%s failed=%s error=%s" % (cr.findings, cr.failed, cr.error))

asyncio.run(main())
