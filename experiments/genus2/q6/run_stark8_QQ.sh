#!/bin/bash
# Written by an AI model (g2), not read by a person. Exact (over Q) rerun of star_k.py for the seven/eight-cell K0
# classes with the centre (classes 1-8 of k0classes_d8.txt); resumable (one file per class).
n=0
grep "|True|" k0classes_d8.txt | while IFS='|' read K C N CF; do
  n=$((n+1)); [ $n -gt 8 ] && break
  out=stark8_cls${n}_QQ.txt
  if grep -q "^RESULT" $out 2>/dev/null; then continue; fi
  (ulimit -v 3000000; timeout 20000 nice -n 10 python3 star_k.py 8 "$K" > $out.raw 2>&1; grep -E "^K0|INSPECTION|survivor|RESULT|Error|error" $out.raw | cut -c1-300 > $out; echo "  configs $CF" >> $out)
done
echo DONE-QQ
