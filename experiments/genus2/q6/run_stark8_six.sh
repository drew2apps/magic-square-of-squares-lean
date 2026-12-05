#!/bin/bash
# Written by an AI model (g2), not read by a person. star_k.py (d = 8, mod p) for the six-cell K0 classes with the
# centre and two antipodal pairs; resumable (per-class output + per-system cache).
P=$1
for K in "-1,-1;-1,0;0,-1;0,0;0,1;1,0" "-1,-1;-1,0;0,-1;0,0;0,1;1,1" "-1,-1;-1,0;-1,1;0,0;1,-1;1,0" "-1,-1;-1,0;-1,1;0,0;1,-1;1,1" "-1,-1;-1,0;0,0;0,1;1,-1;1,0" "-1,-1;-1,0;0,0;0,1;1,-1;1,1"; do
  tag=$(echo "$K" | tr -d ',;-'); out=stark8_six_${tag}_p$P.txt
  if grep -q "^RESULT" $out 2>/dev/null; then continue; fi
  (ulimit -v 3000000; timeout 20000 nice -n 10 python3 star_k.py 8 "$K" $P > $out.raw 2>&1; grep -E "^K0|INSPECTION|survivor|genus of candidate|RESULT|Error|error" $out.raw | cut -c1-300 > $out)
done
echo DONE
