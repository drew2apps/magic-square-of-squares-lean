"""Written by an AI model (p18), not read by a person.

Controls for sdx.py on tensors whose behaviour is known (MOONSHOT_M3.md 10.4; m3v's v1_regularity.py and
v1b_controls.py; REVIEW_M3 CK3-2):
  omega_4 (m = 4, trivial character): regular on V~            -> must satisfy all line and all exact node rows;
  omega_3 (m = 3, character of the four corner cells (+-1,0), (0,+-1)): regular on the smooth locus, simple poles
          along the 64 exceptional curves over (E:alpha:beta) = (0:1:1), (0:1:-1) only
                                                               -> line rows hold; exact node rows fail exactly there;
  omega_3^2 (m = 6, trivial character): double poles there     -> the same pattern;
  omega_4 * l_(1,0) / l_(0,0) (m = 4): a pole along the centre line -> its line rows fail (it is not in H_4).
Homogeneous forms (m3v): with w = x cross dx, x = (E, alpha, beta),
  omega_4 = N4 / (E^2 prod_8 l),  N4 = E^2 w0^4 - alpha^2 w1^4 - beta^2 w2^4 - 3(alpha^2+beta^2) w1^2 w2^2
                                      - 4 alpha beta w1 w2 (w1^2 + w2^2) + 3 E^2 w1^2 w2^2,
  omega_3 = (E w0^3 + alpha w1^3 + beta w2^3) sqrt(prod_corners l) / (E prod_8 l),
prod_8 = product of the eight cells other than the centre.  Phi = eta * prod_l l^(e_l) is written in the normal-form
basis of sdx.Space (rewriting x0 w0 = -x1 w1 - x2 w2) and multiplied by the condition rows modulo p.
"""
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sdx  # noqa: E402

p = 1000000007


def pmul(A, B):
    """product of polynomials in (x; w) stored as dicts {(a0,a1,a2,g0,g1,g2): coeff}."""
    C = defaultdict(int)
    for ka, va in A.items():
        for kb, vb in B.items():
            C[tuple(x + y for x, y in zip(ka, kb))] += va * vb
    return {k: v for k, v in C.items() if v}


def lin(c):
    return {(1, 0, 0, 0, 0, 0): c[0], (0, 1, 0, 0, 0, 0): c[1], (0, 0, 1, 0, 0, 0): c[2]}


def mono(a=(0, 0, 0), g=(0, 0, 0), c=1):
    return {tuple(a) + tuple(g): c}


def padd(*Ps):
    C = defaultdict(int)
    for P in Ps:
        for k, v in P.items():
            C[k] += v
    return {k: v for k, v in C.items() if v}


def normal_form(P):
    """rewrite x0 w0 -> -x1 w1 - x2 w2 until every monomial has a0 = 0 or g0 = 0."""
    P = dict(P)
    out = defaultdict(int)
    while P:
        k, v = P.popitem()
        a0, a1, a2, g0, g1, g2 = k
        if a0 == 0 or g0 == 0:
            out[k] += v
            continue
        for k2 in ((a0 - 1, a1 + 1, a2, g0 - 1, g1 + 1, g2), (a0 - 1, a1, a2 + 1, g0 - 1, g1, g2 + 1)):
            P[k2] = P.get(k2, 0) - v
            if P[k2] == 0:
                del P[k2]
    return {k: v for k, v in out.items() if v}


def vector(sp, P):
    P = normal_form(P)
    idx = {(sp.alphas[ia], sp.gammas[ig]): c for c, (ia, ig) in enumerate(sp.unk)}
    v = np.zeros(sp.n, dtype=np.int64)
    for k, c in P.items():
        v[idx[(k[:3], k[3:])]] = c % p
    return v


def apply(rows, v):
    """1 if some row of the block is not orthogonal to v modulo p."""
    vo = v.astype(object)
    return [int(any(x % p for x in (B.astype(object).dot(vo)))) if B.shape[0] else 0 for B in rows]


CORNER = [sdx.CELLS.index(c) for c in ((1, 0), (-1, 0), (0, 1), (0, -1))]
CENTRE = sdx.CELLS.index((0, 0))
prod8 = mono()
for k in range(9):
    if k != CENTRE:
        prod8 = pmul(prod8, lin(sdx.LINES[k]))
prodcorner = mono()
for k in CORNER:
    prodcorner = pmul(prodcorner, lin(sdx.LINES[k]))
E2, al2, be2 = mono((2, 0, 0)), mono((0, 2, 0)), mono((0, 0, 2))
N4 = padd(mono((2, 0, 0), (4, 0, 0)), mono((0, 2, 0), (0, 4, 0), -1), mono((0, 0, 2), (0, 0, 4), -1),
          mono((0, 2, 0), (0, 2, 2), -3), mono((0, 0, 2), (0, 2, 2), -3),
          mono((0, 1, 1), (0, 3, 1), -4), mono((0, 1, 1), (0, 1, 3), -4), mono((2, 0, 0), (0, 2, 2), 3))
N3 = padd(mono((1, 0, 0), (3, 0, 0)), mono((0, 1, 0), (0, 3, 0)), mono((0, 0, 1), (0, 0, 3)))
pts = sdx.triple_points()
names = ['(%d:%d:%d)' % pt for pt, tr in pts]


def report(name, m, T, Phi):
    sp = sdx.Space(m, T, p)
    v = vector(sp, Phi)
    lines = apply(sp.all_line_rows(), v)
    ex = apply(sp.all_node_rows(exact=True), v)
    nu = apply(sp.all_node_rows(exact=False), v)
    print('%s (m = %d, T = %s): violated line conditions on cell lines %s; exact node conditions violated at %s; '
          'nu >= m violated at %s' % (name, m, sdx.tname(T),
                                      [sdx.CELLS[i] for i in range(9) if lines[i]] or 'none',
                                      [names[k] for k in range(8) if ex[k]] or 'none',
                                      [names[k] for k in range(8) if nu[k]] or 'none'), flush=True)


# omega_4: Phi = omega_4 * prod_9 l^2 = N4 * prod_8
report('omega_4', 4, (), pmul(N4, prod8))
# omega_3: eta = omega_3 / sqrt(prod_T l) = N3 / (E prod_8); G = prod_corner l^2 prod_edge l E; Phi = N3 * prod_corner
report('omega_3', 3, tuple(sorted(CORNER)), pmul(N3, prodcorner))
# omega_3^2 (trivial character, m = 6): eta = N3^2 prod_corner / (E^2 prod_8^2); G = prod_9 l^3; Phi = N3^2 prod_corner E prod_8
report('omega_3^2', 6, (), pmul(pmul(pmul(N3, N3), prodcorner), pmul(lin((1, 0, 0)), prod8)))
# omega_4 * l_(1,0) / E: Phi = N4 * prod_8 * l_(1,0) / E is not a polynomial; use Phi' = N4 * prod_8 * l_(1,0) with
# G' = G * E (one more pole along E = 0, beyond the allowance): test as an element of the m = 4 ansatz with the
# degree raised by one is not possible in sdx.Space, so test instead omega_4 * E / l_(1,0): Phi = N4 * prod_8 * E / l_(1,0)
P10 = sdx.CELLS.index((1, 0))
prod7 = mono()
for k in range(9):
    if k not in (CENTRE, P10):
        prod7 = pmul(prod7, lin(sdx.LINES[k]))
report('omega_4 * E / l_(1,0)', 4, (), pmul(pmul(N4, prod7), lin((1, 0, 0))))
