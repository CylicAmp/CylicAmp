#!/bin/sh
echo "$@" >> /tmp/claude-0/-home-user-CylicAmp/98ad5857-685b-52cf-858d-0ceafb944d3b/scratchpad/secreview/security-platform/v/sp03_argv.log
if [ "$1" = rm ]; then echo "Error response from daemon: No such container: $3" >&2; exit 1; fi
trap "" TERM
exec sleep 5 >/dev/null
