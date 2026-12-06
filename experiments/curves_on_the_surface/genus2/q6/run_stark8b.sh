#!/bin/bash
# Written by an AI model (g2), not read by a person. Resumable version: one output file per K0 class (skips finished).
P=$1
n=0
grep "|True|" k0classes_d8.txt | while IFS='|' read K C N CF; do
  n=$((n+1)); out=stark8_cls${n}_p$P.txt
  if grep -q "^RESULT" $out 2>/dev/null; then continue; fi
  (ulimit -v 3000000; timeout 9000 nice -n 10 python3 star_k.py 8 "$K" $P > $out.raw 2>&1; grep -E "^K0|INSPECTION|survivor|RESULT|Error|error" $out.raw | cut -c1-300 > $out; echo "  configs $CF" >> $out)
done
echo DONE-$P
