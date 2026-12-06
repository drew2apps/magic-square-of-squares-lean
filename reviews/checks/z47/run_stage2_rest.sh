#!/bin/bash
# Written by an AI model (z47), not read by a person. Rest of stage 2 (from 415), chunks of 25, types II/III with the smaller Sylvester matrix.
cd "$(dirname "$0")"   # this folder (0.9.0: was the reviewer's absolute path)
for s in $(seq 415 25 967); do
  e=$((s+25)); t0=$(date +%s)
  Z47_ELIM=auto timeout 1200 nice -n 10 python3 -I -B z47_stage2_check.py rp/seven_goal_eliminations stage2_all_sel.txt $s $e > stage2_rest_$s.txt 2>> stage2_all.err
  echo "rest chunk $s-$e exit $? $(( $(date +%s) - t0 )) s $(date -u +%H:%M)" >> stage2_all.log
done
echo done >> stage2_all.log
