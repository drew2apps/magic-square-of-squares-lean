#!/bin/bash
# Written with Claude (an AI model). Tier D. Certified runs: r <= 22 to 2^334 (~1e100), then r 23..40 to 2^101 (~1e30).
cd .
./batch.sh 333 1 200 batch_L333_r22_cert.jsonl $(cat rank2_r22.txt | cut -d" " -f2-)
./batch.sh 100 1 120 batch_L100_r23_40_cert.jsonl $(cat rank2_r23_40.txt)
