"""SP-14: replay the Dockerfile's /app steps on a scratch dir and test write access as uid/gid 10001,
BEFORE the 'lock down' line (state after COPY: root-owned, mode from build context) and AFTER it."""
import os, shutil, stat
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sp14_app")
shutil.rmtree(D, ignore_errors=True); os.mkdir(D, 0o755)
shutil.copy("/home/user/CylicAmp/other_projects/security_platform/canvas_security.py", D)
os.chmod(os.path.join(D, "canvas_security.py"), 0o644)            # mode of the file in the repo checkout
print("repo file mode:", oct(stat.S_IMODE(os.stat("/home/user/CylicAmp/other_projects/security_platform/canvas_security.py").st_mode)))

def as_scanner(label):
    dfd = os.open(D, os.O_RDONLY)
    pid = os.fork()
    if pid == 0:
        os.setgroups([]); os.setgid(10001); os.setuid(10001)
        res = []
        for what, fn in [("append canvas_security.py", lambda: os.close(os.open("canvas_security.py", os.O_WRONLY | os.O_APPEND, dir_fd=dfd))),
                         ("create planted.py",          lambda: os.close(os.open("planted.py", os.O_WRONLY | os.O_CREAT, 0o644, dir_fd=dfd)))]:
            try: fn(); res.append(f"{what}: ALLOWED")
            except PermissionError: res.append(f"{what}: denied")
        print(f"{label} (uid {os.getuid()}):", "; ".join(res)); os._exit(0)
    os.waitpid(pid, 0); os.close(dfd)

as_scanner("after COPY, before line 50")
for root, dirs, files in os.walk(D):                               # RUN chown -R scanner:scanner /app && chmod -R o-w /app
    for n in [root] + [os.path.join(root, f) for f in files]:
        os.chown(n, 10001, 10001); os.chmod(n, stat.S_IMODE(os.stat(n).st_mode) & ~stat.S_IWOTH)
os.remove(os.path.join(D, "planted.py")) if os.path.exists(os.path.join(D, "planted.py")) else None
as_scanner("after line 50 'Lock down'")
