#!/bin/bash
# Written by an AI model (g2), not read by a person. star_kt.py over Q (and mod 32003) for the four seven-cell K0
# classes with the centre, two antipodal pairs and two lone cells (#1,8,9; #2,10; #21,26,74; #4,13,14,71).
for p in 0 32003; do
for K in "-1,-1;-1,0;-1,1;0,-1;0,0;0,1;1,-1" "-1,-1;-1,0;-1,1;0,-1;0,0;0,1;1,0" "-1,-1;-1,0;-1,1;0,-1;0,0;1,-1;1,1" "-1,-1;-1,0;-1,1;0,-1;0,0;1,0;1,1"; do
  out=starkt_seven_$(echo "$K" | md5sum | cut -c1-8)_$( [ $p = 0 ] && echo QQ || echo p$p ).txt
  if grep -q "^RESULT" $out 2>/dev/null; then continue; fi
  (ulimit -v 3000000; timeout 30000 nice -n 10 python3 star_kt.py "$K" $p 600 > $out 2>&1)
done; done
echo DONE-SEVEN
