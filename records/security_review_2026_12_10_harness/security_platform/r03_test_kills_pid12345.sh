#!/bin/bash
# Put a throwaway sleeper (own session) at PID 12345, then run the repo's unmodified test.
if ps -p 12345 >/dev/null; then echo "pid 12345 already in use; abort"; exit 2; fi
echo 12344 > /proc/sys/kernel/ns_last_pid 2>/dev/null || { echo "cannot set ns_last_pid"; exit 2; }
setsid sleep 600 &
SPID=$!
# setsid may fork; find the sleeper
sleep 0.2
P=$(pgrep -f "^sleep 600$" | head -1)
echo "sleeper pid=$P pgid=$(ps -o pgid= -p $P | tr -d ' ')"
if [ "$P" != "12345" ]; then echo "sleeper did not get pid 12345; abort"; kill $P; exit 2; fi
cd /home/user/CylicAmp
python3 -m pytest -q -p no:cacheprovider "other_projects/security_platform/test_canvas_security.py::test_cleanup_failure_isolation" 2>&1 | grep -E "passed|failed"
if ps -p 12345 >/dev/null; then echo "sleeper 12345 still alive"; kill 12345; else echo "sleeper 12345 was KILLED by the test"; fi
