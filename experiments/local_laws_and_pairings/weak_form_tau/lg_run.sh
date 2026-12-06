#!/bin/sh
# Written by an AI model, not read by a person.
# lg_run.sh: compiles lg_sieve.c and runs the production sieve in blocks of m (LG.md section 11).  Run from the repository
# root:  sh experiments/local_laws_and_pairings/weak_form_tau/lg_run.sh   (one process; about 15 minutes for the block m <= 3*10^8
# on one core).  Needs lg_sieve_cfg/ (python3 -I experiments/local_laws_and_pairings/weak_form_tau/lg_tables.py).
# A block is complete when its line appears in lg_sieve_out/status.txt; survivors: lg_sieve_out/surv_*.txt.
D=experiments/local_laws_and_pairings/weak_form_tau
O=$D/lg_sieve_out
mkdir -p $O
gcc -O2 -Wall -o $O/lg_sieve $D/lg_sieve.c -lm || exit 1
prev=0
for X in 300000000 400000000 500000000 600000000 700000000 800000000; do
  for S in A B; do
    $O/lg_sieve $D/lg_sieve_cfg/prod$S.cfg $prev $X $O/surv_${S}_$X.txt $O/log_${S}_$X.txt || exit 1
    echo "complete: config prod$S, $prev < m <= $X" >> $O/status.txt
  done
  prev=$X
done
