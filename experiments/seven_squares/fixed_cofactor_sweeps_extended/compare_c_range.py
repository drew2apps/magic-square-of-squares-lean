# Written by an AI model, not read by a person.
"""L8 (round 18), (HC1): compare_c.py of hourglass_fixed_cofactor on a range LO < M <= HI instead of M <= B: the
COUNTERS line of `hgm_sweep LO HI` against hgm.solve_M on every eligible M of the range. Used near 10^8, where the
sweep was extended, to check the C program there against the Python reference.
usage (repository root): hgm_sweep LO HI > out.txt; python3 -I experiments/seven_squares/fixed_cofactor_sweeps_extended/compare_c_range.py out.txt LO HI"""
import sys, os
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(REPO, 'experiments', 'seven_squares', 'hourglass_fixed_cofactor'))
from hgm import *
LO, HI = int(sys.argv[2]), int(sys.argv[3])
tot = dict(M=0, tau=0, pairs0=0, triples=0, fourth=0, pairs=0, cand=0, testsB=0, flagged=0, zero=0, vsum=0, pure=0); nsol = 0
for M in range(max(5, LO + 1), HI + 1):
    fac = eligible(M)
    if not fac: continue
    sols, st = solve_M(M, fac); nsol += len(sols)
    tot['M'] += 1; tot['tau'] += st['tau']; tot['pairs0'] += st.get('pairs0', 0)
    for k in ('triples', 'fourth', 'pairs', 'cand', 'flagged', 'zero', 'vsum', 'pure'): tot[k] += st[k]
    tot['testsB'] += st['testsB']
line = [l for l in open(sys.argv[1]) if l.startswith('COUNTERS')][-1].split()
c = dict(x.split('=') for x in line[1:])
assert int(c['lo']) == LO and int(c['hi']) == HI
ok = nsol == 0
for k in tot:
    print(k, "python", tot[k], "C", c[k]); ok &= (int(c[k]) == tot[k])
print("# matches" if ok else "# DIFFERS")
