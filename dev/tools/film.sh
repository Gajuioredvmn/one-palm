#!/bin/bash
# film.sh spec.json [nobuild]
cd /home/claude/wx; [ -z "$2" ] && bash re.sh
for i in $(seq 60); do grep -q 好了 r/fsrv.log 2>/dev/null && break; sleep 2; done
timeout 280 python3 fs.py @$1
