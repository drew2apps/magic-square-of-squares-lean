#!/bin/bash
# Written by an AI model, not read by a person.
# Runs a list of jobs one after the other.  Each argument is a quoted string "SCRIPT ARGS...", e.g.
#   bash experiments/research-pairing/round17_tensor_scan/run_chain2.sh "ts_new24_support.py 67108757 1 1" \
#        "ts_new20_compute.py 67108859 24 1 -1"
# (repository root).  No job is skipped; the scripts append their dimensions to results_*.jsonl.
D=experiments/research-pairing/round17_tensor_scan
export OPENBLAS_NUM_THREADS=1
for job in "$@"; do
  python3 -I -u $D/$job
done
