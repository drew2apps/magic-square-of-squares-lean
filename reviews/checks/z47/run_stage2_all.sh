#!/bin/bash
# Written by an AI model (z47), not read by a person. Own stage 2 on all 968 constants, in chunks of 50 (each <= 20 min).
cd "$(dirname "$0")"   # this folder (0.9.0: was the reviewer's absolute path)
for s in $(seq 120 50 960); do
  e=$((s+50)); t0=$(date +%s)
  timeout 1200 nice -n 10 python3 -I -B z47_stage2_check.py rp/seven_goal_eliminations stage2_all_sel.txt $s $e > stage2_all_$s.txt 2>> stage2_all.err
  echo "chunk $s-$e exit $? $(( $(date +%s) - t0 )) s $(date -u +%H:%M)" >> stage2_all.log
done
echo done >> stage2_all.log
