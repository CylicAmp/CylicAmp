"""Replays the Dockerfile's /app permission steps (chown -R scanner:scanner /app && chmod -R o-w /app)
on a scratch copy, then acts as uid 10001 (the image's USER). Directory fd opened before dropping root
so the scratchpad's parent directories (mode 700) do not interfere."""
import os, shutil
S = "/tmp/claude-0/-home-user-CylicAmp/98ad5857-685b-52cf-858d-0ceafb944d3b/scratchpad/secreview/security_platform/docker_sim/app"
dfd = os.open(S, os.O_RDONLY)
os.setgid(10001); os.setuid(10001)
fd = os.open("canvas_security.py", os.O_WRONLY | os.O_APPEND, dir_fd=dfd)
os.write(fd, b"\n# written by uid 10001 at runtime\n"); os.close(fd)
fd = os.open("planted.py", os.O_WRONLY | os.O_CREAT, 0o644, dir_fd=dfd); os.write(fd, b"x=1\n"); os.close(fd)
print("uid", os.getuid(), ": appended to canvas_security.py and created planted.py in /app")
