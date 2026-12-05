#!/bin/bash
# Written by an AI model (g2), not read by a person. Sequential queue (one heavy job at a time).
cd /home/claude/conductor/g2/q1
while pgrep -f "portfolio.py 4" > /dev/null; do sleep 30; done
(cd fpsearch && ./run_all.sh 11)
(cd families && timeout 7200 python3 kummer_rows.py 10 > kummer_rows10.txt 2>&1)
echo QUEUE-DONE > queue_done.txt
