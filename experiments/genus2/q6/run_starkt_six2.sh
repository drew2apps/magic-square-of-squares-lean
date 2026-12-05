#!/bin/bash
# Written by an AI model (g2), not read by a person. star_kt.py with the shape-I line lemma, mod 32003 and over Q,
# for the four six-cell classes with the centre and two antipodal pairs (#61,64; #47,58,59; #46,56,57; #76,78).
for p in 32003 0; do
for K in "-1,-1;-1,0;0,-1;0,0;0,1;1,0" "-1,-1;-1,0;0,-1;0,0;0,1;1,1" "-1,-1;-1,0;-1,1;0,0;1,-1;1,0" "-1,-1;-1,0;-1,1;0,0;1,-1;1,1"; do
  out=starkt_six2_$(echo "$K" | md5sum | cut -c1-8)_$( [ $p = 0 ] && echo QQ || echo p$p ).txt
  if grep -q "^RESULT" $out 2>/dev/null; then continue; fi
  (ulimit -v 3000000; timeout 30000 nice -n 10 python3 star_kt.py "$K" $p 600 lineodd > $out 2>&1)
done; done
echo DONE-SIX2
