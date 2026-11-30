#!/bin/bash
# Written by an AI model (z51), not read by a person. Rerun of L8's (HC2) to 1e9, then cmp with the committed sweeps.
cd /home/claude/conductor/pub16/repo
T=/home/claude/conductor/z51/l8
for r in "0 100000000" "100000000 1000000000"; do set -- $r
  s=$(date +%s)
  nice -n 10 "$T/hgfix_k1" sweep $1 $2 0 2 > "$T/c0_$1" && nice -n 10 "$T/hgfix_k1" sweep $1 $2 1 2 > "$T/c1_$1" && nice -n 10 python3 -I -B experiments/l8-hc-extend/hc2_indep.py range $1 $2 2 > "$T/i_$1" && python3 -I -B experiments/l8-hc-extend/hc2_rerun.py $2 $1 "$T/i_$1" "$T/c0_$1" "$T/c1_$1" > "$T/out_$1" 2> "$T/err_$1"
  echo "range $1 $2: $(( $(date +%s) - s )) s"
done
cmp "$T/out_0" experiments/research-pairing/hourglass_fixed_prime_power/sweep_0_1e8.txt && echo CMP1_OK
cmp "$T/out_100000000" experiments/research-pairing/hourglass_fixed_prime_power/sweep_1e8_1e9.txt && echo CMP2_OK
date -u
