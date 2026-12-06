#!/bin/bash
# Written by an AI model (z45), not read by a person. Re-runs z45's checks and records wall times.
cd "$(dirname "$0")"; O=$(mktemp)   # this folder and a temporary file (0.9.0: were the reviewer's absolute path and /tmp/z45_ci_out.txt)
run() { local t0=$(date +%s.%N); "$@" > "$O" 2>&1; local rc=$?; local t1=$(date +%s.%N);
        printf "%-55s rc=%d %6.1fs | %s\n" "$*" $rc $(echo "$t1 - $t0" | bc) "$(grep -v 'stack size' "$O" | tail -1 | cut -c1-150)"; }
run nice -n 10 python3 descent.py
run nice -n 10 python3 test_B.py 600 20000 45 3
run nice -n 10 python3 test_B.py 1500 3000 47 2 sq
run nice -n 10 python3 test_P.py 420 3000 400
run nice -n 10 python3 test_P_ct.py test_P_420_3000.jsonl 40
run nice -n 10 python3 test_P_closed.py
run nice -n 10 python3 test_P_an.py 60 2e11
run nice -n 10 python3 test_P_sha.py
run nice -n 10 python3 step_c_mine.py
run nice -n 10 python3 symbol_check.py
run nice -n 10 python3 recount.py 30000 G
run nice -n 10 python3 hyp_h.py 20000000
run nice -n 10 python3 member_check.py
run nice -n 10 python3 wz_examples.py
run nice -n 10 python3 tors_reduction.py
