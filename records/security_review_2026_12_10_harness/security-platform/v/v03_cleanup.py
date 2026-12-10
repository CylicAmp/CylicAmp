"""SP-03 with real processes: a stand-in engine logs every argv; 'run' hangs (traps TERM like a container that
ignores the proxied signal would), 'rm' answers like docker does for an unknown name (stderr + exit 1)."""
import asyncio, os, sys
sys.path.insert(0, "/home/user/CylicAmp/other_projects/security_platform")
import canvas_security as cs
D = os.path.dirname(os.path.abspath(__file__)); log = os.path.join(D, "sp03_argv.log"); eng = os.path.join(D, "sp03_engine.sh")
open(log, "w").close()
with open(eng, "w") as f:
    f.write('#!/bin/sh\necho "$@" >> %s\nif [ "$1" = rm ]; then echo "Error response from daemon: No such container: $3" >&2; exit 1; fi\n'
            'trap "" TERM\nexec sleep 5 >/dev/null\n' % log)
os.chmod(eng, 0o755)
c = cs.ContainerizedScannerConnector({"container_engine": eng, "image_name": "img", "timeout_term": 0.5, "timeout_kill": 0.5})
try:
    r = asyncio.run(c.search(["1.1.1.1"]))
    print("search returned: success=%s findings=%s error=%s" % (r.success, [(f.target, f.raw_output) for f in r.findings], r.error))
except Exception as e:
    print("search raised", type(e).__name__, e)
print("engine argv log:"); print(open(log).read().rstrip())
