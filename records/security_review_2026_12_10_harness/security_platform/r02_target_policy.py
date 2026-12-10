import sys, asyncio
sys.path.insert(0, "/home/user/CylicAmp/other_projects/security_platform")
from unittest.mock import patch
import canvas_security as cs
p = cs.ProcessExecutionPolicy({})
for t in ["--privileged", "-sV", "-iL", "--", "-6", "env", "id", "python3", "::1", "2001:db8::1", "10.0.0.0/24"]:
    try:
        p.validate_target(t); print(f"validate_target({t!r}) -> accepted")
    except ValueError as e:
        print(f"validate_target({t!r}) -> rejected")
for a in ["--privileged", "-sV"]:
    try:
        p.validate_argument(a); print(f"validate_argument({a!r}) -> accepted")
    except ValueError:
        print(f"validate_argument({a!r}) -> rejected")
# argv the connector builds for a dash target: the target lands where the container's command/args go
seen = []
class Ok:
    pid = 1; returncode = 0
    async def communicate(self): return b"", b""
async def fx(*cmd, **kw): seen.append(list(cmd)); return Ok()
c = cs.ContainerizedScannerConnector({"image_name": "canvas-scanner"})
with patch("asyncio.create_subprocess_exec", fx):
    asyncio.run(c.search(["--version", "env"]))
for s in seen: print("argv:", s)
