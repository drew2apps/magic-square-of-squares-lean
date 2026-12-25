#!/bin/bash
# Written with Claude (an AI model) (a separate AI reviewer's program; this line added by the integrator PACKW, the rest unchanged except machine paths replaced by <workspace>/).
cd <workspace>/b9
for w in "13001 13085" "35001 35030" "60001 60018" "85001 85013" "117988 118000" "130001 130010" "28833 28853" "33771 33791" "46144 46164" "46935 46955" "56007 56027"; do
  set -- $w; ./rev_b9 win $1 $2 1000 1 1 0 1 > win_$1_$2.log 2>&1
done
echo done > runwin.done
