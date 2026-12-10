#!/bin/bash
# tini -g (as in the Dockerfile ENTRYPOINT) -> platform python -> connector scan (start_new_session=True).
# SIGTERM to tini, as 'docker stop' does to PID 1; then see which processes are left.
W=$(dirname "$(readlink -f "$0")")/..
rm -f $W/v/sp22_scan.pid
TINI=$W/dl/tini-amd64; chmod +x $TINI
PYTHONDONTWRITEBYTECODE=1 $TINI -s -g -- python3 $W/v/v22_tini_child.py &
TP=$!
for i in $(seq 1 50); do [ -s $W/v/sp22_scan.pid ] && break; sleep 0.1; done
SCAN=$(cat $W/v/sp22_scan.pid)
PY=$(pgrep -P $TP python3)
echo "tini pid $TP | platform python $PY pgid $(ps -o pgid= -p $PY | tr -d ' ') | scan pid $SCAN pgid $(ps -o pgid= -p $SCAN | tr -d ' ') sid $(ps -o sid= -p $SCAN | tr -d ' ')"
kill -TERM $TP; wait $TP; echo "tini exited rc=$?"
sleep 0.3
ps -p $PY >/dev/null && echo "platform python still alive" || echo "platform python gone"
if ps -p $SCAN >/dev/null; then echo "scan process $SCAN STILL RUNNING after tini -g forwarded SIGTERM: $(ps -o pid,ppid,pgid,cmd -p $SCAN | tail -1)"; kill $SCAN; else echo "scan process gone"; fi
