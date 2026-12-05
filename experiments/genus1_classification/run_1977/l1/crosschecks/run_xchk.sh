#!/bin/bash
# Written by an AI model, not read by a person. RUN_1977 sec. 4 cross-checks: shard K of 3 over the 20 slopes
# (line_cert.py, p = 67108859, seed 7), then (shard K only) REF17's program on its share of the first 10 slopes.
cd "$(dirname "$0")"; K=$1; PY=../../flintenv/bin/python3; G=../g1e_kit
read -a S < slopes20.txt
for i in "${!S[@]}"; do [ $((i % 3)) -eq $K ] || continue; c=${S[$i]}
  [ -s lc_p67108859_c$c.txt ] && grep -q VERDICT lc_p67108859_c$c.txt && continue
  ( cd $G && nice -n 10 $PY -I -B line_cert.py $c $((5-2*c)) --p 67108859 --seed 7 --json ../xchk/lc_p67108859_c$c.json ) > lc_p67108859_c$c.txt 2>&1
done
for i in 0 1 2 3 4 5 6 7 8 9; do [ $((i % 3)) -eq $K ] || continue; c=${S[$i]}
  [ -s ref17_c$c.txt ] && grep -qi "special" ref17_c$c.txt && continue
  nice -n 10 $PY -I -B ref17_on_slope.py $G/ref17_line.py $G/new24_exact.json 67108763 pp 2026120301 $c > ref17_c$c.txt 2>&1
done
