#!/bin/bash
# Written by an AI model (z52), not read by a person.
# z52: hgfix_k1.c (both parts) against hc2_indep.py (k = 1, the primes of the window given one by one: its "range" mode
# with KMIN = 1 walks every prime from 5, which is not practical here) on windows (LO, HI] above 10^9.
# usage (repository root): bash reviews/checks/z52/z52_hc2_window.sh LO HI [LO HI ...]   exits 1 on a difference
T=$(mktemp -d); gcc -O2 -Wall -o $T/hgfix_k1 experiments/seven_squares/fixed_cofactor_sweeps_extended/hgfix_k1.c -lm || exit 2; bad=0
while [ $# -ge 2 ]; do LO=$1; HI=$2; shift 2
  c=$( { $T/hgfix_k1 sweep $LO $HI 0 2; $T/hgfix_k1 sweep $LO $HI 1 2; } | python3 -I -c "
import sys
t={}
for l in sys.stdin:
    d=dict(x.split('=') for x in l.split()[1:])
    assert d['deferred']=='0'
    for k in ('pk','with_cand','cands','fourth','tests','zeroC','sols'): t[k]=t.get(k,0)+int(d[k])
print(' '.join('%s=%d'%(k,t[k]) for k in ('pk','with_cand','cands','fourth','tests','zeroC','sols')))")
  P=$(python3 -I -c "
from sympy import primerange
print(','.join(str(p) for p in primerange($LO + 1, $HI + 1) if p % 4 == 1))")
  py=$(python3 -I -B experiments/seven_squares/fixed_cofactor_sweeps_extended/hc2_indep.py primes 1 "$P" | head -1 | sed 's/^COUNTS //; s/ maxk=1$//')
  if [ "$c" = "$py" ]; then echo "($LO, $HI]: equal: $c"; else echo "($LO, $HI]: DIFFER: C $c / Python $py"; bad=1; fi
done
rm -rf $T; exit $bad
