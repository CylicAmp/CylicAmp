"""SP-04: put a throwaway decoy (own session, so pgid == pid) at PID 12345, run the repo's UNMODIFIED test,
then report whether the decoy survived. Aborts if PID 12345 is already in use."""
import os, subprocess, sys, time
if os.path.exists("/proc/12345"):
    sys.exit("PID 12345 already in use; abort")
with open("/proc/sys/kernel/ns_last_pid", "w") as f:
    f.write("12344")
decoy = subprocess.Popen(["sleep", "600"], start_new_session=True)
if decoy.pid != 12345:
    decoy.kill(); sys.exit(f"decoy got pid {decoy.pid}, not 12345; abort")
print("decoy pid", decoy.pid, "pgid", os.getpgid(decoy.pid), "cmd", open(f"/proc/{decoy.pid}/cmdline").read().replace("\0", " "))
env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
t0 = time.time()
r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider",
                    "test_canvas_security.py::test_cleanup_failure_isolation"],
                   cwd="/home/user/CylicAmp/other_projects/security_platform", env=env,
                   capture_output=True, text=True)
print("pytest rc", r.returncode, "|", [l for l in r.stdout.splitlines() if "passed" in l or "failed" in l], "| %.1fs" % (time.time() - t0))
rc = decoy.poll()
if rc is None:
    print("decoy still alive"); decoy.kill(); decoy.wait()
else:
    print("decoy was terminated by the test: returncode", rc, "(negative = killed by signal %d)" % -rc)
