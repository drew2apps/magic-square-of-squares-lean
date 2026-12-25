#!/bin/sh
# Written with Claude (an AI model). wall_r3: MIX2's fine-class census (fc3, unchanged) on W, r from $1 to $2 in chunks of 1000, primes l < 1000.
cd <workspace>/wall_r3/mix_frontier
lo=$1
while [ $lo -le $2 ]; do hi=$((lo+999)); f=out/w_R${lo}_${hi}_L1000.log
  if ! grep -q SUMMARY "$f" 2>/dev/null; then ./fc3 1 0 $lo $hi 1000 > "$f" 2> out/w_R${lo}_${hi}_L1000.err; fi
  lo=$((lo+1000)); done
echo DONE $1 $2 >> out/DONE
