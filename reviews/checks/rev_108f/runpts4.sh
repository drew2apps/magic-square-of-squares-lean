#!/bin/bash
# rev_108f: last point (Q(zeta8), predicted 3/2). Written with Claude (an AI model).
cd .
while pgrep -f "mypts.py \(2,1,2,\('-46'" > /dev/null; do sleep 10; done
P="(2,1,2,('-22','0'),('4','4'))"
echo "START $P $(date -u +%H:%M:%S)" >> pts.log
timeout 600 python3 -I mypts.py "$P" >> pts.log 2>> pts.err
echo "END $(date -u +%H:%M:%S)" >> pts.log
echo ALLDONE3 >> pts.log
