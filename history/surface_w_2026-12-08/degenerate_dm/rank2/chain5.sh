#!/bin/bash
# Written with Claude (an AI model). Tier D. r = 23..40 to 2^101; skipped r <= 22 fibres (isogeny fix) to 2^101; classes to 2^61.
cd .
./batch.sh 100 1 90 batch_L100_r23_40_cert.jsonl $(cat rank2_r23_40.txt)
./batch.sh 100 1 120 batch_L100_r22rest2_cert.jsonl $(cat rank2_r22_rest2.txt)
./batch_class.sh 60 1 45 batch_class_L60.jsonl $(cat rank2_classes_args.txt)
