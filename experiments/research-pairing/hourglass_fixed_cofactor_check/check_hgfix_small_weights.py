# Written by an AI model, not read by a person.
"""Review script 2(b), first part: hgfix.solve_fixed against the brute force and against hgm.solve_M, for every
prime power p^k <= 700 (p = 1 mod 4) and every weight of the list Lambda of check_brute_vs_solveM.py (reduced
fractions (x1 + x2)/x3 with numerator and denominator < 50, prime to q, that occur in brute_lines.txt).  Also
solve_fixed(p, k) with weight 1 (qlist = None, its own candidate list): no solution expected.
Definitions of the expected sets: fx_common.py.
Run from the repository root:
    python3 -I experiments/research-pairing/hourglass_fixed_cofactor_check/check_hgfix_small_weights.py"""
import sys, math, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / 'hourglass_fixed_cofactor'))
sys.path.insert(0, str(HERE.parent / 'hourglass_fixed_prime_power'))
from fx_common import *
import hgm, hgfix
cases = load_cases(HERE / 'brute_lines.txt')
pp = prime_powers(cases)
Lam = set()
for (M, q, l), L in cases.items():
    if l == 0: continue
    xs = [2*u*v for (u, v) in L]
    for a in range(len(xs)):
        for b in range(a+1, len(xs)):
            t = xs[a] + xs[b]
            for c in range(len(xs)):
                if c == a or c == b: continue
                g = math.gcd(t, xs[c]); nu = t//g; de = xs[c]//g
                if nu < 50 and de < 50 and nu % q and de % q: Lam.add((nu, de))
Lam = sorted(Lam)
ppset = set(M for (M, p, k) in pp)
R = weighted_relations({key: L for key, L in cases.items() if key[0] in ppset}, set(Lam))
one = 0
for (M, p, k) in pp:
    s, st = hgfix.solve_fixed(p, k); one += len(s)
print("prime powers p^k <= 700:", len(pp), "; weights:", len(Lam), "; solve_fixed solutions with weight 1:", one)
tot = dict((k, 0) for k in FKEYS)
for (M, p, k) in pp:
    for lam in Lam:
        compare_fixed(hgfix, hgm, cases, M, p, k, lam, R.get((M, lam), ()), tot)
ok = print_fixed(tot) and one == 0
print("# matches" if ok else "# DIFFERS")
