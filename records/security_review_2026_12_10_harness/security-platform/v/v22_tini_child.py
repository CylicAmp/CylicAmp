"""Runs under tini -g as the platform would in the image: starts a long scan through the connector, writes the scan pid, waits."""
import asyncio, os, sys
sys.path.insert(0, "/home/user/CylicAmp/other_projects/security_platform")
import canvas_security as cs
D = os.path.dirname(os.path.abspath(__file__)); eng = os.path.join(D, "sp22_engine.sh")
with open(eng, "w") as f:
    f.write("#!/bin/sh\necho $$ > %s/sp22_scan.pid\nexec sleep 60\n" % D)
os.chmod(eng, 0o755)
print("platform python pid", os.getpid(), "pgid", os.getpgrp(), flush=True)
asyncio.run(cs.ContainerizedScannerConnector({"container_engine": eng, "image_name": "img", "timeout_term": 120}).search(["10.0.0.5"]))
