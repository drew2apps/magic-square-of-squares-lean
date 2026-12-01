#!/bin/bash
# Written by an AI model, not read by a person.
# Runs ts_new20_compute.py for a list of jobs "PRIME M S N" given as arguments (one quoted string per job), one after
# the other; skips a job whose line is already in results_eigen.jsonl.  Usage (repository root):
#   bash experiments/research-pairing/round17_tensor_scan/run_chain.sh "67108757 24 1 1" "67108747 24 1 1"
D=experiments/research-pairing/round17_tensor_scan
export OPENBLAS_NUM_THREADS=1
for job in "$@"; do
  set -- $job
  python3 -I -u $D/ts_new20_compute.py $1 $2 $3 $4
done
