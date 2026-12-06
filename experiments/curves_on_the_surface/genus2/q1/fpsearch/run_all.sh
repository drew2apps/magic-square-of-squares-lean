#!/bin/bash
# Written by an AI model (g2), not read by a person. Driver: all 13 D4-classes of basis triples, prime $1.
p=$1
for tr in $(cat triples.txt | tail -1); do
  a=$(echo $tr | cut -d, -f1); b=$(echo $tr | cut -d, -f2); c=$(echo $tr | cut -d, -f3)
  ./sextic_k3 $p $a $b $c 6 2>> summary_p$p.txt > hits_p${p}_${a}${b}${c}.txt
  python3 post.py $p $a $b $c < hits_p${p}_${a}${b}${c}.txt >> post_p$p.txt 2>&1
done
echo DONE >> post_p$p.txt
