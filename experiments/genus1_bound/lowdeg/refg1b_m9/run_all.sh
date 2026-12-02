#!/bin/bash
# Written by an AI model (g1f), not read by a person.
# Re-run of REFG1B's exact SymPy exclusion of the 9 quintic configurations missing from G1C's list (copies of
# REFG1B's scripts, unchanged except the path in m9_patD_run.py).  Sequential, niced, memory-capped.
cd "$(dirname "$0")"  # was /home/claude/conductor/g1f/lowdeg/refg1b_m9 (i20)
ulimit -v 3000000
{
echo "Written by an AI model (g1f), not read by a person. Output of run_all.sh (re-run of REFG1B's scripts)."
echo "start $(date -u)"
for N in 1 2 8 9 4 7; do nice -n 10 python3 -I orig_m9_hand.py $N; echo "exit $N: $? $(date -u +%H:%M:%S)"; done
nice -n 10 python3 -I orig_cfg1_reduced.py; echo "exit cfg1: $? $(date -u +%H:%M:%S)"
nice -n 10 python3 -I orig_cfg2_reduced.py; echo "exit cfg2: $? $(date -u +%H:%M:%S)"
for N in 5 3 6; do nice -n 10 python3 -I m9_patD_run.py $N; echo "exit patD $N: $? $(date -u +%H:%M:%S)"; done
echo "end $(date -u)"
} > rerun_all.txt 2>&1
