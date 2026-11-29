# Written by an AI model, not read by a person.
"""Review script 2(a): an independent brute force against hgm.solve_M.

Data: brute_lines.txt, written by brute_lines.c (direct walk over u^2 + v^2 = (M q^l)^2, no Gaussian factorisation)
for every M <= 700 with all prime factors 1 mod 4, q in {5,13,17,29,37,41}, q not dividing M, l <= 3 (l = 0 once).

Part 0  integrity of the data: every pair satisfies the equation; the count equals (tau(M)(2l+1) - 1)/2
        (tau(M) = prod(2k_i + 1), from trial division of M); for every case with centre root <= 30000 the list is
        recomputed here in pure Python by a direct loop.
Part 1  the problem itself (weight 1): pairs of deviations x1 < x2 with x1 + x2 also a deviation (expected: none),
        and solve_M(M) for every eligible M <= 700 (expected: no solution).
Part 2  the weakened problem: Lambda = every reduced fraction (x1 + x2)/x3 that occurs (three distinct lines of one
        case, l >= 1) with numerator and denominator < 50 and prime to that case's q.  For EVERY eligible M <= 700 and
        EVERY weight in Lambda, solve_M(M, coef3 = weight) is compared with the brute-force set
            E(M, weight) = { (q, l, {x_a, x_b}, x_c) : den (x_a +- x_b) = num x_c, three distinct lines, q in the
                             list, q not dividing M num den, 1 <= l <= 3, x_a and x_b both prime to q,
                             and the relation is not an identity of Gaussian squares }.
        "x_a, x_b prime to q" is exactly the set the procedure of FIXED_COFACTOR.md section 3 claims to list when the
        weight sits on the third line: both unweighted lines have n = l; the weighted line has n = l (Step A, which
        solve_M runs with the weight in all three positions) or n < l (Step B).  Relations whose two unweighted
        lines are not both prime to q are either q-multiples of smaller ones or have the weight on one of the two
        n = l lines of a Step-B shape; solve_M must NOT return them.  "Identity": the weighted Gaussian squares
        themselves sum to zero (Lemma 2 fails for weights); solve_M counts these as 'zero' and skips them.
        Solutions of solve_M outside the brute-force window (other q, l > 3, q dividing num*den) are checked
        directly (three distinct lines of the centre root M q^l and the weighted relation) and counted.
Run from the repository root:
    python3 -I experiments/research-pairing/hourglass_fixed_cofactor_check/check_brute_vs_solveM.py"""
import sys, math, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / 'hourglass_fixed_cofactor'))
from bf_common import *
import hgm

cases = load_cases(HERE / 'brute_lines.txt')
ok = True
# ---------------- Part 0
Ms = sorted(set(M for (M, q, l) in cases))
nlines = 0; npy = 0
for (M, q, l), L in cases.items():
    e = M * q**l
    assert all(u > v > 0 and u*u + v*v == e*e for (u, v) in L) and len(set(L)) == len(L)
    f = trial_factor(M); assert all(r % 4 == 1 for r in f)
    tau = 1
    for r, k in f.items(): tau *= 2*k + 1
    if len(L) != (tau*(2*l + 1) - 1)//2: ok = False; print("COUNT MISMATCH", M, q, l)
    if e <= 30000:
        npy += 1
        if lines_direct(e) != sorted(L, reverse=True): ok = False; print("LIST MISMATCH", M, q, l)
    nlines += len(L)
elig = [M for M in range(5, 701) if all(r % 4 == 1 for r in trial_factor(M))]
if Ms != elig: ok = False; print("M LIST MISMATCH")
for M in elig:
    for q in QS:
        for l in (1, 2, 3):
            if (M % q != 0) != ((M, q, l) in cases): ok = False; print("CASE MISSING", M, q, l)
print("Part 0: cases", len(cases), "eligible M", len(elig), "lines", nlines, "; recomputed in pure Python:", npy, "cases")
# ---------------- Part 1
pairs = 0; rel1 = 0; eqdev = 0
for (M, q, l), L in cases.items():
    xs = sorted(2*u*v for (u, v) in L); S = set(xs)
    if len(S) != len(xs): eqdev += 1
    for a in range(len(xs)):
        for b in range(a+1, len(xs)):
            pairs += 1
            if xs[a] + xs[b] in S: rel1 += 1
alg1 = 0
for M in elig:
    s, st = hgm.solve_M(M); alg1 += len(s)
print("Part 1 (weight 1): pairs of distinct deviations", pairs, "; x1 + x2 = x3 holds for", rel1,
      "; cases with two lines of equal deviation:", eqdev, "; solve_M solutions over the", len(elig), "cofactors:", alg1)
if rel1 or alg1 or eqdev: ok = False
# ---------------- Part 2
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
print("Part 2: weights collected:", len(Lam), " (weight 1 among them:", (1, 1) in Lam, ")")
R = weighted_relations(cases, set(Lam))

tot = dict((k, 0) for k in TOT_KEYS); beyond_list = []
for M in elig:
    for lam in Lam:
        compare_solve_M(hgm, cases, M, lam, R.get((M, lam), ()), tot, beyond_list)
ok &= print_tot(tot, beyond_list)
print("# matches" if ok else "# DIFFERS")
