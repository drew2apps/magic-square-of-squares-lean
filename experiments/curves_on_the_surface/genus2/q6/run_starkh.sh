#!/bin/bash
# Written by an AI model (g2), not read by a person. Hybrid star (centre pairs + Klein lines off the centre) at d = 8,
# mod p, for the six-cell classes with one antipodal pair and Klein lines; resumable.
P=$1
for K in "-1,-1;-1,0;-1,1;0,-1;0,0;1,0" "-1,-1;-1,0;-1,1;0,-1;0,0;1,1" "-1,-1;-1,0;-1,1;0,-1;0,0;1,-1" "-1,-1;-1,0;-1,1;0,0;1,-1;1,0"; do
  tag=$(echo "$K" | tr -d ',;-'); out=starkh_${tag}_p$P.txt
  if grep -q "^RESULT" $out 2>/dev/null; then continue; fi
  (ulimit -v 3000000; timeout 30000 nice -n 10 python3 star_kh.py 8 "$K" $P > $out.raw 2>&1; grep -E "^K0|INSPECTION|survivor|genus of candidate|RESULT|Error|error" $out.raw | cut -c1-300 > $out)
done
echo DONE
