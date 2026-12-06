#!/bin/bash
# Written by an AI model (z51), not read by a person. The full runs of review z51, in order, with times.
cd "$(dirname "$0")"   # this folder (0.9.0: was the reviewer's absolute path)
run() { s=$(date +%s); nice -n 10 python3 -I "$@" > "$OUT" 2>&1; echo "$* : exit $?, $(( $(date +%s) - s )) s" >> final_runs.log; }
: > final_runs.log
OUT=p_vs_xf_700.txt run p_vs_xf.py 700 200
OUT=xf8_union_30000.txt run xf8_union.py 30000
OUT=l_laws_6000.txt run l_laws.py 6000 300
OUT=xf7/rootno_60.txt run xf7/rootno.py 60
OUT=xf4_composite_300_480.txt run xf4_composite.py 300 480
OUT=r223/check223.txt run r223/check223.py
OUT=fixes/check_applied_nf.txt run fixes/check_applied_nf.py
OUT=goal4/reconcile.txt run goal4/reconcile.py
date -u >> final_runs.log
