# Written by an AI model, not read by a person.
"""Compare the counters of the C sweep with the Python reference hgm.solve_M on all cofactors M <= B (default 3000).
Usage (repository root):  gcc -O2 -o hgm_sweep experiments/research-pairing/hourglass_fixed_cofactor/hgm_sweep.c -lm
                          ./hgm_sweep 0 3000 > c_out.txt ; python3 -I .../compare_c.py c_out.txt 3000"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hgm import *
B = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
tot = dict(M=0, tau=0, pairs0=0, triples=0, fourth=0, pairs=0, cand=0, testsB=0, flagged=0, zero=0, vsum=0, pure=0); nsol = 0
import hgm
for M in range(5, B+1):
    fac = eligible(M)
    if not fac: continue
    sols, st = solve_M(M, fac); nsol += len(sols)
    tot['M'] += 1; tot['tau'] += st['tau']; tot['pairs0'] += st.get('pairs0', 0)
    for k in ('triples', 'fourth', 'pairs', 'cand', 'flagged', 'zero', 'vsum', 'pure'): tot[k] += st[k]
    tot['testsB'] += st['testsB']
line = [l for l in open(sys.argv[1]) if l.startswith('COUNTERS')][-1].split()
c = dict(x.split('=') for x in line[1:])
ok = nsol == 0
for k in tot:
    print(k, "python", tot[k], "C", c[k]); ok &= (int(c[k]) == tot[k])
ok &= tot["vsum"] > 0 and tot["fourth"] > 0
print("# matches" if ok else "# DIFFERS")
