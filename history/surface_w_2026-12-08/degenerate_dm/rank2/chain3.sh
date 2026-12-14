#!/bin/bash
# Written with Claude (an AI model). Tier D. After the r <= 22 run: r = 23..40 to 2^41, then survivor rank-2 classes to 2^41.
cd .
while pgrep -f "batch.sh 333" > /dev/null; do sleep 5; done
./batch.sh 40 1 60 batch_L40_r23_40_cert.jsonl $(cat rank2_r23_40.txt)
./batch_class.sh 40 1 45 batch_class_L40.jsonl $(cat rank2_classes_args.txt)
