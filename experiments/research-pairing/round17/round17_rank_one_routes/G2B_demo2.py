"""Written by an AI model, not read by a person.

G2B_demo2.py: the routes G2B-B+, G2B-B-, G2B-D (and G2B-W) at single pairs, with PARI (NOT the exact arithmetic of
ea_dm.py: these curves have one rational point of order 2, resp. torsion Z/4 x Z/2, and ea_dm.py's descent is
written for torsion exactly E[2]).  Run from the repository root:

    python3 -I experiments/research-pairing/round17_rank_one_routes/G2B_demo2.py > .../G2B_demo2.txt

Per (pair, route): PARI's proved upper bound for the rank (ellrank, effort 1; the lower bound is not used: it
depends on PARI's random state, review item 1); torsion (elltors); the section, its 2-part, and that the
candidate generator is not divisible by any prime <= 97 modulo torsion (ellisdivisible: saturation at these primes
only; NO lower bound for the height is proved, so saturation at larger primes is NOT certified); the values of the
2-isogeny map; K and the threshold; and the finite list checked at the ratio itself in exact rational arithmetic
(ellmul over Q): for every pair of the list the equation of the route fails.
Pairs: those of the 11 (r <= 120) and of the 4 (r <= 500) without a route after round 16 where B+, B-, D or W has
rank bound 1.
Needs cypari2.  Nothing printed depends on PARI's random state.  About 1 minute.
"""
print('Written by an AI model, not read by a person.')
import sys
from pathlib import Path
from fractions import Fraction as Fr
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import G2B_lib as G  # noqa: E402
import G2B_routes as RT  # noqa: E402
pari = G.pari
ok = True
PR = [p for p in range(3, 98) if pari.isprime(p)]
THR = {'V': 16, 'W': 5, 'B+': 20, 'B-': 20, 'D': 20}
CASES = [((56, 39), 'D'), ((73, 40), 'B-'), ((104, 25), 'B-'), ((104, 33), 'D'), ((104, 61), 'B-'), ((113, 48), 'W'),
         ((113, 48), 'B+'), ((113, 48), 'D'), ((119, 8), 'W'), ((120, 71), 'D'), ((25, 24), 'W'),
         ((407, 126), 'B+'), ((407, 126), 'B-'), ((407, 126), 'D')]
for (r, s), name in CASES:
    A = RT.analyse(name, r, s, primes=PR)
    R = RT.route(name, r, s)
    m, n = R['mn']
    good = A['hi'] == 1 and A['h'] > 0.1 and not A['div'] and A['K'] < THR[name]
    exp_t = {'W': [4, 2], 'B+': [2], 'B-': [2], 'D': [2]}[name]
    good = good and A['tors'] == exp_t
    if name in ('B+', 'B-'):
        good = good and A['two'] == 1 and A['alpha'] == [False, False, False]
    if name == 'D':
        good = good and A['two'] == 0 and A['alpha'] == [False, True, False]
    if name == 'W':
        good = good and A['two'] == 0
    # the finite list at the ratio, exactly
    a2, a4, a6 = R['E']
    E = pari.ellinit([0, a2, 0, a4, a6])
    P = [pari(Fr(R['G'][0]).numerator) / Fr(R['G'][0]).denominator, pari(Fr(R['G'][1]).numerator) / Fr(R['G'][1]).denominator]
    X = lambda j: pari.ellmul(E, P, j)[0]
    bad = []
    if name == 'W':
        X2, X4 = X(2), X(4)
        eqs = [m * m * X4 - n * n * X2, m * m * X2 - n * n * X4, X2 * X4 - m ** 4, X2 * X4 - n ** 4]
        bad = [i for i, e in enumerate(eqs) if e == 0]
        lst = [(2, 1)]
    else:
        lst = RT.pair_list('any', THR[name] - 0.001)
        for (a, b) in lst:
            if name == 'D':
                e = X(a) + X(b) - R['A']
            else:
                c = n * n * (pari(m * m + n * n) / 2) ** 2
                e = X(a) * X(b) - c * c
            if e == 0:
                bad.append((a, b))
    good = good and not bad
    ok = ok and good
    print('pair (%3d, %3d) route %-2s ratio (%d, %d): rank upper bound %d (and >= 1: the section has positive height); torsion %s; section = 2^%d gen + torsion; gen divisible by a prime <= 97: %s; alpha squares: %s; hhat(section) = %.4f; K = %.3f (< %d); list %d pairs, equation holds at: %s => hypotheses as far as tested: %s' % (
        r, s, name, m, n, A['hi'], A['tors'], A['two'], A['div'] or 'none', A.get('alpha', '-'), A['h'], A['K'], THR[name], len(lst), bad or 'none', good))
    sys.stdout.flush()
print('# matches' if ok else '# DIFFERS')
