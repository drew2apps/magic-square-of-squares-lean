#!/bin/bash
# Written with Claude (an AI model). push4_twist census driver: fake 2-Selmer sets of W_k fibres, r <= R.
cd .
R=$1
for k in 5233 2753 3761 12377; do
  timeout 3000 python3 -I twist_sel.py $k 1 $R 200 census_k${k}_r${R}.jsonl > census_k${k}_r${R}.log 2>&1
done
