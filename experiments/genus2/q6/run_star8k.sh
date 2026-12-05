#!/bin/bash
# Written by an AI model (g2), not read by a person. K0-only centre-star test at d = 8 for every K0 class containing the centre.
P=$1
grep "|True|" k0classes_d8.txt | while IFS='|' read K C N CF; do
  (ulimit -v 3000000; timeout 7200 nice -n 10 python3 star8k.py "$K" $P 2>&1 | grep -E "^K0|INSPECTION|Error|error" | cut -c1-400; echo "  configs $CF")
done
echo DONE-$P
