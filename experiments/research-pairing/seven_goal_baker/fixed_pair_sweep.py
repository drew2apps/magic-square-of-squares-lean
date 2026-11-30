# Written by an AI model, not read by a person.
"""Fixed pairs of primes, many exponents: hgfix.solve_fixed(p, k) restricted to a list of primes q.

For the 11 primes 1 mod 4 below 100 and every exponent k <= KS (default 100; 95 s), run the exact procedure of
Theorem HC (two-prime form, ../hourglass_fixed_prime_power/hgfix.py, used as a library) for the prime power p^k
with the candidate primes q restricted to the other 10 primes of the list; for each such q the largest h to try
is H(q) = max over 1 <= t <= 2k of floor(v_q(Re pi^(2t)) / 2), floor(v_q(Im pi^(2t)) / 2) (Step B (i), (ii) of
Theorem HC; no factoring is needed because q is given).  Step A of solve_fixed does not depend on the list
(it finds every q for which the side identity holds), so for side supports the result is for all primes q.

Result claimed if the count of configurations is 0:  for p, q in the list (p != q) there is no seven-square
configuration with centre root p^k q^l with min(k, l) <= KS (both orders of the pair are run).  It depends on
Theorem HC and on hgfix.solve_fixed with a supplied list (the code path of control_e2e.py there).
Control: a planted weighted solution with a large exponent must be found (3 plants with k >= 20).

Run from the repository root:  python3 -I experiments/research-pairing/seven_goal_baker/fixed_pair_sweep.py [KS]
"""
import sys, random
from fractions import Fraction as Fr
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bk, hgfix
from bk import gauss_prime, gconj, vint

KS = int(sys.argv[1]) if len(sys.argv) > 1 else 100
PL = [5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97]

def Hmax(pw, k, q):
    H = 0
    for t in range(1, 2*k + 1):
        for v in pw[2*t]:
            if v != 0 and v % (q*q) == 0:
                H = max(H, vint(v, q)//2)
    return H

ok = True
print("Written by an AI model, not read by a person.")
tot_solve = 0; tot_tests = 0; tot_fourth = 0; tot_pairs_with_H = 0; nsol = 0; maxH = 0; zeroC = 0
for p in PL:
    pi = gauss_prime(p)
    pw = bk.gpowers(pi, 4*KS)
    for k in range(1, KS + 1):
        ql = {}
        for q in PL:
            if q == p: continue
            H = Hmax(pw, k, q)
            if H: ql[q] = H; maxH = max(maxH, H)
        tot_pairs_with_H += len(ql)
        sols, st = hgfix.solve_fixed(p, k, qlist=ql)
        tot_solve += 1; tot_tests += st['tests']; tot_fourth += st['fourth']; zeroC += st['zeroC']
        nsol += len(sols)
        for s in sols: print("CONFIGURATION", s)
print("primes:", PL)
print("exponents k = 1 ..", KS, "; calls of solve_fixed:", tot_solve)
print("(p, k, q) with H(q) >= 1:", tot_pairs_with_H, "; largest H:", maxH)
print("Step A fourth-power norms:", tot_fourth, "; exact relation evaluations:", tot_tests, "; zero combinations:", zeroC)
print("configurations found:", nsol)
if nsol or zeroC: ok = False

# control: planted weighted solutions with large exponents
random.seed(7)
planted = 0; found = 0
for (p, q, k, l) in [(5, 13, 20, 13), (13, 5, 21, 33), (17, 29, 24, 20)]:
    pi = gauss_prime(p); sg = gauss_prime(q)
    pw = bk.gpowers(pi, 4*k); sw = bk.gpowers(sg, 4*l)
    lines = random.choice(hgfix.configs_2a(k, l) + hgfix.configs_2b(k, l))
    eps = random.choice(hgfix.EPS)
    xs = [hgfix.xdev(p, k, pw, q, l, sw, m, n) for (m, n) in lines]
    lam = Fr(-(eps[0]*xs[0] + eps[1]*xs[1]), eps[2]*xs[2])
    sols, st = hgfix.solve_fixed(p, k, coef3=(lam.numerator, lam.denominator), qlist={q: l})
    planted += 1
    found += any(s[2] == q and s[3] == l and s[4] == sg and s[5] == lines and s[6] == eps for s in sols)
print("control: planted weighted solutions with k >= 20:", planted, "found:", found)
if planted != found: ok = False
print("# matches" if ok else "# DIFFERS")
