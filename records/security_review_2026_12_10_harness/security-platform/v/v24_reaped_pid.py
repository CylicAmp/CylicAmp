"""SP-24 with real processes (no mocks).
The 'engine' starts a helper that inherits stdout and exits at once, so communicate() waits on the pipe
until timeout_term while the engine itself is already exited and reaped (returncode set).
(1) the helper, in the engine's process group, survives the group kill;
(2) if the engine's PID has been reused by an unrelated process before the timeout, that process's group is signalled."""
import asyncio, os, subprocess, sys, time
sys.path.insert(0, "/home/user/CylicAmp/other_projects/security_platform")
import canvas_security as cs
D = os.path.dirname(os.path.abspath(__file__))
eng = os.path.join(D, "sp24_engine.sh")
with open(eng, "w") as f:
    f.write("#!/bin/sh\n[ \"$1\" = run ] || exit 0\nsleep 30 &\necho $! > %s/sp24_helper.pid\nexit 0\n" % D)
os.chmod(eng, 0o755)

seen = {}
real_exec = asyncio.create_subprocess_exec
async def spy_exec(*a, **k):
    p = await real_exec(*a, **k)
    if a[1] == "run": seen["proc"] = p
    return p

async def scenario(reuse: bool, helper_cmd: str = "sleep 30"):
    with open(eng, "w") as f:
        f.write("#!/bin/sh\n[ \"$1\" = run ] || exit 0\n%s &\necho $! > %s/sp24_helper.pid\nexit 0\n" % (helper_cmd, D))
    c = cs.ContainerizedScannerConnector({"container_engine": eng, "image_name": "img", "timeout_term": 2.0, "timeout_kill": 0.5})
    decoy = None
    async def reuse_pid():
        nonlocal decoy
        while "proc" not in seen or seen["proc"].returncode is None:
            await asyncio.sleep(0.05)
        pid = seen["proc"].pid
        for _ in range(20):
            if not (reuse and not os.path.exists(f"/proc/{pid}")): break
            with open("/proc/sys/kernel/ns_last_pid", "w") as f: f.write(str(pid - 1))
            d = subprocess.Popen(["sleep", "600"], start_new_session=True)
            if d.pid == pid: decoy = d; break
            d.kill(); d.wait(); seen.setdefault("misses", []).append(d.pid)
    asyncio.create_task(reuse_pid())
    from unittest.mock import patch
    with patch("asyncio.create_subprocess_exec", spy_exec):
        r = await c.search(["10.0.0.9"])
    proc = seen.pop("proc")
    helper = int(open(os.path.join(D, "sp24_helper.pid")).read())
    alive = os.path.exists(f"/proc/{helper}") and open(f"/proc/{helper}/stat").read().split()[2] != "Z"
    print(f"[helper '{helper_cmd}', {'try pid reuse' if reuse else 'no reuse'}] engine pid={proc.pid} returncode={proc.returncode} finding={r.findings[0].raw_output!r}; "
          f"helper pid={helper} pgid-was-engine-pid={os.getpgid(helper) == proc.pid if alive else 'n/a'} alive after timeout handling={alive}")
    if alive: os.kill(helper, 9)
    if decoy is not None:
        rc = decoy.poll()
        print(f"             decoy got pid {decoy.pid} (== engine pid: {decoy.pid == proc.pid}); decoy state after search: "
              f"{'KILLED by signal %d' % -rc if rc is not None and rc < 0 else 'alive'}")
        if rc is None: decoy.kill(); decoy.wait()
    elif reuse:
        print("             engine pid could not be reused while the helper still held it as pgid/sid (decoy attempts above)")

asyncio.run(scenario(reuse=False))
asyncio.run(scenario(reuse=True))
print("-- helper leaves the engine's session (setsid) but keeps the stdout pipe open:")
asyncio.run(scenario(reuse=True, helper_cmd="setsid sleep 30"))
