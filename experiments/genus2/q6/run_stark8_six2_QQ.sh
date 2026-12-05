#!/bin/bash
# Written by an AI model (g2), not read by a person. Exact (over Q) rerun of star_k.py for the four six-cell K0
# classes with the centre and two antipodal pairs (configs #61,64; #47,58,59; #46,56,57; #76,78); resumable.
for K in "-1,-1;-1,0;0,-1;0,0;0,1;1,0" "-1,-1;-1,0;0,-1;0,0;0,1;1,1" "-1,-1;-1,0;-1,1;0,0;1,-1;1,0" "-1,-1;-1,0;-1,1;0,0;1,-1;1,1"; do
  out=stark8_six2_$(echo "$K" | md5sum | cut -c1-8)_QQ.txt
  if grep -q "^RESULT" $out 2>/dev/null; then continue; fi
  (ulimit -v 3000000; timeout 30000 nice -n 10 python3 star_k.py 8 "$K" > $out.raw 2>&1; grep -E "^K0|INSPECTION|survivor|RESULT|Error|error" $out.raw | cut -c1-400 > $out)
done
echo DONE-SIX2-QQ
