#!/bin/bash
# Written by an AI model (g2), not read by a person. starP.py mod 32003 (evidence, fast) and over Q (exact) for the
# four two-pair classes without the centre (config coordinates of configs2n_d8_g2.json); resumable (per-case cache).
CLASSES=("-1,1;0,-1;0,1;1,-1;1,0;1,1" "-1,0;0,-1;0,1;1,-1;1,0;1,1" "-1,-1;-1,1;0,1;1,-1;1,0;1,1" "-1,0;-1,1;0,-1;1,-1;1,0;1,1")
for p in 32003 0; do
  for K in "${CLASSES[@]}"; do
    out=starP_$(echo "$K" | md5sum | cut -c1-8)_$( [ $p = 0 ] && echo QQ || echo p$p ).txt
    if grep -q "^RESULT" $out 2>/dev/null; then continue; fi
    (ulimit -v 3000000; timeout 30000 nice -n 10 python3 starP.py "$K" $p $( [ $p = 0 ] && echo 300 || echo 120 ) > $out 2>&1)
  done
done
echo DONE-STARP
