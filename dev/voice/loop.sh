#!/bin/bash
cd /home/claude/tts; for i in $(seq 1 60); do nice -n 5 ./run.sh gen.py >> gen.log 2>&1 && break; echo "重開 $i" >> gen.log; sleep 3; done
