# Written by an AI model, not read by a person.
"""L8 (round 18), (HC2): combine hgfix_k1 sweep parts with hgfix.py into the statistics of sweep.py.
Experiment (tier D), not counted.  For LO < p^k <= HI:
  k = 1: the COUNTS lines of the hgfix_k1 parts given (all parts 0..NP-1 of one LO HI must be present), plus
         hgfix.solve_fixed(p, 1) for every prime the C code deferred;
  k >= 2: hgfix.solve_fixed(p, k) for every prime p = 1 mod 4 with LO < p^k <= HI (PARI primes, as sweep.py).
Prints the lines of sweep.py (same words), then the number of deferred primes, and "# matches" when no
configuration and no zero C were met.
usage (repository root): python3 -I experiments/seven_squares/fixed_cofactor_sweeps_extended/hc2_driver.py LO HI PARTFILE..."""
import sys, os, re
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(REPO, 'experiments', 'seven_squares', 'hourglass_fixed_prime_power'))
from hgfix import solve_fixed, pari
LO, HI = int(sys.argv[1]), int(sys.argv[2])
tot = dict(pk=0, with_cand=0, cands=0, fourth=0, tests=0, zeroC=0, sols=0)
allsols = []; deferred = []; parts = set(); NP = None; maxk = 1
for f in sys.argv[3:]:
    for line in open(f):
        if line.startswith('DEFER '): deferred.append(int(line.split()[1]))
        elif line.startswith('SOL '): allsols.append(line.strip())
        elif line.startswith('COUNTS '):
            d = dict(x.split('=') for x in line.split()[1:])
            assert int(d['LO']) == LO and int(d['HI']) == HI, (f, d)
            j, n = (int(x) for x in d['part'].split('/')); NP = NP or n; assert n == NP and j not in parts; parts.add(j)
            for k in tot: tot[k] += int(d[k])
assert parts == set(range(NP)), 'missing parts'
def add(st, sols):
    tot['pk'] += 1; tot['with_cand'] += (st['cands'] > 0); tot['cands'] += st['cands']
    for k in ('fourth', 'tests', 'zeroC'): tot[k] += st[k]
    tot['sols'] += len(sols); allsols.extend('SOLUTION %s' % (s,) for s in sols)
for p in sorted(set(deferred)):
    add(*reversed(solve_fixed(p, 1)))
import math
r = math.isqrt(HI)
for p in pari.primes([5, r]):
    p = int(p)
    if p % 4 != 1: continue
    k = 2
    while p**k <= HI:
        if p**k > LO: sols, st = solve_fixed(p, k); add(st, sols); maxk = max(maxk, k)
        k += 1
print("Written by an AI model, not read by a person.")
print("B =", HI, "lo =", LO)
print("prime powers p^k treated:", tot['pk'], " largest k:", maxk)
print("p^k with at least one candidate prime q:", tot['with_cand'], " candidate (p^k, q) pairs:", tot['cands'])
print("fourth-power norms met in the q-free step:", tot['fourth'])
print("exact relation evaluations:", tot['tests'], " zero C (must be 0):", tot['zeroC'])
print("configurations found:", tot['sols'])
for s in allsols: print(s)
print("primes deferred by hgfix_k1 to hgfix.solve_fixed:", len(set(deferred)), "  C parts:", NP)
print("# matches" if tot['sols'] == 0 and tot['zeroC'] == 0 else "# DIFFERS")
