#!/bin/bash
# Written by an AI model (z50), not read by a person.
# Re-runs every z50 script with the final code; one process at a time; wall times to z50_times.txt
cd "$(dirname "$0")"   # this folder (0.9.0: was the reviewer's absolute path)
: > z50_times.txt
run() { local out=$1; shift; local s=$(date +%s.%N); nice -n 10 timeout 1150 python3 -I -u "$@" > "$out" 2>&1; local rc=$?; local e=$(date +%s.%N); printf "%-45s rc=%s %6.1f s\n" "$*" "$rc" "$(echo "$e - $s" | bc)" >> z50_times.txt; }
run z50_derive.txt z50_derive.py
run z50_controls.txt z50_controls.py
for a in "C2 4" "D1 4" "D1 5" "D1 6" "C1 5" "C2 6"; do set -- $a; run z50_descent_$1_k$2.txt z50_run_descent.py $1 $2; done
run z50_c2k4_torsion.txt z50_c2k4_torsion.py
for a in "D1 4 5" "D1 4 7" "D1 5 23" "D1 5 19" "D1 6 13" "D1 6 11" "C1 5 11" "C1 5 13" "C2 6 3"; do set -- $a; run z50_chab_$1_k$2_p$3.txt z50_chab.py $1 $2 $3; done
for a in "C2 6 11" "C2 6 13"; do set -- $a; Z50_DISKONLY=1 run z50_chab_diskonly_$1_k$2_p$3.txt z50_chab.py $1 $2 $3; done
run z50_linearity_check.txt z50_linearity_check.py
run z50_bookkeeping.txt z50_bookkeeping.py
run z50_genus.txt z50_genus.py
echo ALLDONE >> z50_times.txt
