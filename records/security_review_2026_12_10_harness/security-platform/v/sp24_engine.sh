#!/bin/sh
[ "$1" = run ] || exit 0
setsid sleep 30 &
echo $! > /tmp/claude-0/-home-user-CylicAmp/98ad5857-685b-52cf-858d-0ceafb944d3b/scratchpad/secreview/security-platform/v/sp24_helper.pid
exit 0
