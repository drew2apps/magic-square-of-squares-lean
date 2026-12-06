#!/bin/bash
# Written by an AI model (z47), not read by a person. CI-style reruns in the scratch copy z47/rp (sequential).
W=${MSS_WORKSPACE:?set MSS_WORKSPACE, the folder of the scratch copies of the reviewer (docs/MOVED_IN_0.9.0.md)}; cd $W/z47/rp
run() {  # name, script (relative to rp), expected output, args...
  local name=$1 scr=$2 exp=$3; shift 3
  local t0=$(date +%s.%N)
  nice -n 10 python3 -I -B $scr "$@" > $W/z47/ci/$name.out 2> $W/z47/ci/$name.err
  local ex=$?; local t1=$(date +%s.%N)
  local c="no-ref"; if [ -n "$exp" ]; then grep -v '^PARI stack size' $W/z47/ci/$name.out | cmp -s - $exp && c=identical || c=DIFFERS; fi
  printf "%-22s exit %s  %6.1f s  %s\n" $name $ex $(echo "$t1 - $t0" | bc) $c >> $W/z47/ci/ci.log
}
mkdir -p $W/z47/ci; : > $W/z47/ci/ci.log
E=seven_goal_eliminations; M=seven_goal_modular; C=seven_goal_cones; B=seven_goal_baker
run elim_control  $E/elim_control.py  $E/elim_control.txt
run repro_round12 $E/repro_round12.py $E/repro_round12.txt
run mod8          $M/mod8.py          $M/mod8.txt
run identities    $M/identities.py    $M/identities.txt
run web_identities $C/web_identities.py $C/web_identities.txt
run web_planted   $C/web_planted.py   $C/web_planted.txt
run two_term      $B/two_term.py      $B/two_term.txt
run lte_first_step $B/lte_first_step.py $B/lte_first_step.txt
cp seven_goal_residual/update13.txt $W/z47/ci/update13.delivered
run update13      seven_goal_residual/update13.py $W/z47/ci/update13.delivered
cmp -s seven_goal_residual/residual_k6_l6_round13.txt $W/int16/experiments/research-pairing/seven_goal_residual/residual_k6_l6_round13.txt && echo "update13 residual file identical" >> $W/z47/ci/ci.log || echo "update13 residual file DIFFERS" >> $W/z47/ci/ci.log
echo done >> $W/z47/ci/ci.log
