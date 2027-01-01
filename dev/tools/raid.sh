cd /home/claude/wx; for i in 1 2 3 4 5 6 7 8; do UNTIL=5 timeout 400 python3 dfull_s.py 3 .75 > r/raid_$1_$i.log 2>&1; tail -2 r/raid_$1_$i.log | head -1 | cut -c1-120; done
