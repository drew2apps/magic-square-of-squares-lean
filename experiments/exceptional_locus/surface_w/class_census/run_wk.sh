#!/bin/sh
# Written with Claude (an AI model). wall_r3: MIX2's fine-class census (fc3, unchanged) on W_k, T = pi*tau0^2, pi = $1 + $2 i, r from $3 to $4 in chunks of 1000, primes l < 1000.
# fc3 factors with primes < 400,000: valid only while sqrt(2k) r^2 < 1.6e11.
cd <workspace>/wall_r3/mix_frontier
mkdir -p outk
lo=$3
while [ $lo -le $4 ]; do hi=$((lo+999)); f=outk/k_${1}_${2}_R${lo}_${hi}_L1000.log
  if ! grep -q SUMMARY "$f" 2>/dev/null; then ./fc3 $1 $2 $lo $hi 1000 > "$f" 2> "${f%.log}.err"; fi
  lo=$((lo+1000)); done
echo DONE $1 $2 $3 $4 >> outk/DONE
