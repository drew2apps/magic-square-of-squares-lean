#!/bin/bash
# Written with Claude (an AI model). push4_twist: queued jobs (one heavy job at a time).
cd .
while pgrep -f run_census2.sh > /dev/null; do sleep 10; done
for k in 5233 2753 3761 12377; do
  timeout 900 python3 -I badprime_filter.py $k 8 badprime_k${k}_r8.jsonl > badprime_k${k}_r8.log 2>&1
done
timeout 3600 python3 -I twist_sel.py 5233 101 300 200 census_k5233_r101_300.jsonl > census_k5233_r101_300.log 2>&1
timeout 1800 python3 -I twist_sel.py 2753 101 200 200 census_k2753_r101_200.jsonl > census_k2753_r101_200.log 2>&1
