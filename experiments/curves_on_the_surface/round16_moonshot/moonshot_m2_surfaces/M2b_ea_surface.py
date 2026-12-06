"""Written by an AI model, not read by a person.

M2b_ea_surface.py (follow-up): the curve E_a of experiments/census/ea_dm as an elliptic surface over P^1_T on both types.
Run from the repository root:

    python3 -I experiments/research-pairing/moonshot_m2_surfaces/M2b_ea_surface.py > .../M2b_ea_surface.txt

E_a: Y^2 = (X + c)(X + 2 S m^4)(X + 2 S n^4), c = 2 S m^2 n^2.  Square type (m, n) = (T^2 - 1, 2T); twice-square
type (m, n) = (T^2 + 2T - 1, T^2 - 2T - 1).  Printed: N, the Euler number, the singular fibres (as in
M2_inventory.py), the trivial lattice, the Shioda-Tate bound; the degenerate section (t = 1: (c, 2 c k^3), resp.
t = 0: (0, 2 c m n k)) and whether it has infinite order (at T = 3/2); an upper bound for the generic rank at a
specialisation satisfying the hypothesis of Gusic-Tadic, Theorem 1.1 (arXiv:1409.7189; as in M2_gusic_tadic.py).
Needs cypari2.  Deterministic.  Under a minute.
"""
import sys
from itertools import combinations
from math import gcd
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from M2_lib import *  # noqa: E402,F401

PAIRS = [(r, s) for r in range(2, 40) for s in range(1, r) if gcd(r, s) == 1 and (r - s) % 2 == 1]


def divisor_data(P):
    fa = pari.factor(P); irr = []
    for k in range(len(fa[0])):
        g = fa[0][k]
        if g.type() == 't_POL' and pari.poldegree(g, T) > 0:
            irr.append(g / pari.content(g))
    c = abs(int(pari.content(P)))
    pr = [int(p) for p in pari.factor(c)[0]] if c > 1 else []
    cs = [1]
    for p in pr:
        cs += [x * p for x in cs]
    return irr, sorted(cs)


def hypothesis(polys, t0):
    for P in polys:
        irr, cs = divisor_data(P)
        vals = [subsT(g, t0) for g in irr]
        for k in range(1, len(irr) + 1):
            for I in combinations(range(len(irr)), k):
                v = pari(1)
                for i in I:
                    v = v * vals[i]
                for c in cs:
                    for sg in (1, -1):
                        if pari.issquare(sg * c * v):
                            return False
    return True


ok = True
for typ in ('sq', 'tw'):
    m, n = mn(typ)
    S = m * m + n * n; c = 2 * S * m * m * n * n
    e = [-c, -2 * S * m ** 4, -2 * S * n ** 4]
    ai = [-(e[0] + e[1] + e[2]), e[0] * e[1] + e[0] * e[2] + e[1] * e[2], -e[0] * e[1] * e[2]]
    sd = surface_data(ai)
    fib = '; '.join('%s%s at %s' % ('%d x ' % d if d > 1 else '', nm, p) for (p, d, nm, mv, eu) in sd['fibres'])
    N = sd['N']
    print('%s: E_a  N = %d, Euler number %d; fibres: %s; trivial lattice %d; Shioda-Tate bound %d' % (typ, N, 12 * N, fib, sd['trivial_rank'], 10 * N - sd['trivial_rank']))
    k = T * T + 1
    P = [c, 2 * c * k ** 3] if typ == 'sq' else [pari(0), 2 * c * m * n * k]
    E0 = pari.ellinit(numeric_model(ai, '3/2'))
    P0 = [subsT(P[0], '3/2'), subsT(P[1], '3/2')]
    assert pari.ellisoncurve(E0, P0)
    inf = pari.ellorder(E0, P0) == 0
    print('   degenerate section of infinite order (checked at T = 3/2): %s' % inf)
    polys = [(e[0] - e[1]) * (e[0] - e[2]), (e[1] - e[0]) * (e[1] - e[2]), (e[2] - e[0]) * (e[2] - e[1])]
    best = None; nv = 0
    for (r, s) in PAIRS:
        t0 = '%d/%d' % (r, s)
        if not hypothesis(polys, t0):
            continue
        nv += 1
        Em = pari.ellinit(pari.ellminimalmodel(pari.ellinit(numeric_model(ai, t0))))
        hi = int(pari.ellrank(Em, 1)[1])
        if best is None or hi < best[0]:
            best = (hi, r, s)
        if hi <= 1 or nv >= 30:
            break
    print('   Gusic-Tadic hypothesis holds at T = %d/%d, PARI upper bound there %d: generic rank %s' % (best[1], best[2], best[0], 'exactly 1' if (best[0] == 1 and inf) else 'in [%d, %d]' % (1 if inf else 0, best[0])))
    ok = ok and inf and best[0] == 1
print('# matches' if ok else '# DIFFERS')
