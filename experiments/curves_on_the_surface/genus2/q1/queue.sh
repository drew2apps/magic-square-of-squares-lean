#!/bin/bash
# Written by an AI model (g2), not read by a person. Sequential queue (one heavy job at a time).
cd "$(dirname "$0")"   # 0.9.0: was the session's absolute path of q1/
while pgrep -f "portfolio.py 4" > /dev/null; do sleep 30; done
(cd fpsearch && ./run_all.sh 11)
(cd families && timeout 7200 python3 kummer_rows.py 10 > kummer_rows10.txt 2>&1)
echo QUEUE-DONE > queue_done.txt
