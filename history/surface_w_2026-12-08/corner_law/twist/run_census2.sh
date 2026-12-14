#!/bin/bash
# Written with Claude (an AI model). push4_twist census driver, part 2: R0 <= r <= R.
cd .
R0=$1; R=$2
for k in 5233 2753 3761 12377; do
  timeout 4000 python3 -I twist_sel.py $k $R0 $R 200 census_k${k}_r${R0}_${R}.jsonl > census_k${k}_r${R0}_${R}.log 2>&1
done
