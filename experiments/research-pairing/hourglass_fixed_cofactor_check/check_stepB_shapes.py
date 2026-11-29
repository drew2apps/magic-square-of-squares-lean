# Written by an AI model, not read by a person.
"""Review script 2(a), second part: Step B of FIXED_COFACTOR.md section 3 against the independent brute force.

The weights below 50 of check_brute_vs_solveM.py exercise Step B only once, so here the weight is unrestricted:
in brute_lines.txt take every case (M, q, l), every pair of lines a, b with deviations prime to q, every sign s with
t = |x_a + s x_b| divisible by q, and every third line c with v_q(x_c) = v_q(t) (then the weight t / x_c is prime
to q).  That is a weighted configuration of Step-B shape (the two unweighted lines have n = l, the weighted one has
n < l).  For every distinct (M, weight) obtained, solve_M(M, coef3 = weight) is compared with the complete
brute-force set E(M, weight) defined in check_brute_vs_solveM.py (all q of the list, l <= 3, sum and difference
type, all positions of the weighted line among three distinct lines).
Run from the repository root:
    python3 -I experiments/research-pairing/hourglass_fixed_cofactor_check/check_stepB_shapes.py"""
import sys, math, pathlib
from collections import defaultdict
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / 'hourglass_fixed_cofactor'))
from bf_common import *
import hgm

cases = load_cases(HERE / 'brute_lines.txt')
need = defaultdict(set); plants = 0
for (M, q, l), L in cases.items():
    if l == 0: continue
    xs = [2*u*v for (u, v) in L]; vs = [val(x, q) for x in xs]
    for a in range(len(xs)):
        if vs[a]: continue
        for b in range(a+1, len(xs)):
            if vs[b]: continue
            for s in (1, -1):
                t = abs(xs[a] + s*xs[b]); vt = val(t, q)
                if vt == 0: continue
                for c in range(len(xs)):
                    if vs[c] != vt: continue
                    g = math.gcd(t, xs[c]); need[M].add((t//g, xs[c]//g)); plants += 1
print("Step-B-shaped weighted relations found by brute force:", plants, "; distinct (M, weight):",
      sum(len(v) for v in need.values()), "; cofactors M involved:", len(need))
# complete expected sets for exactly these weights: one pass over all triples of the cases of these M
R = defaultdict(list)
for (M, q, l), L in cases.items():
    if l == 0 or M not in need: continue
    xs = [2*u*v for (u, v) in L]; n = len(xs); want = need[M]
    for a in range(n):
        for b in range(a+1, n):
            for s, t in ((1, xs[a] + xs[b]), (-1, abs(xs[a] - xs[b]))):
                for c in range(n):
                    if c == a or c == b: continue
                    g = math.gcd(t, xs[c]); lam = (t//g, xs[c]//g)
                    if lam in want: R[(M, lam)].append((q, l, a, b, c, s))
tot = dict((k, 0) for k in TOT_KEYS); beyond_list = []
for M in sorted(need):
    for lam in sorted(need[M]):
        compare_solve_M(hgm, cases, M, lam, R[(M, lam)], tot, beyond_list)
ok = print_tot(tot, beyond_list)
ok &= tot['stepB0'] > 0 and tot['stepBpos'] > 0 and tot['expected'] >= plants - tot['identities']
print("# matches" if ok else "# DIFFERS")
