"""Written by an AI model, not read by a person.

The locus where the tensors of H_m (trivial character, nine lines of the magic square) have a common null
direction.  Input: the exact basis sd_basis_m<m>.txt written by sd_exact.py.

At a point (X, Y) each tensor is a binary form of degree m in the direction (dX : dY); the forms with a given
root form a space of dimension m, so a common root forces the (dim H_m) x (m+1) matrix F(X, Y) of coefficients to
have rank <= m.  The script computes exactly (PARI, over Q) several (m+1) x (m+1) minors of F, divides each by
the highest powers of the nine lines, and takes the gcd of the residual polynomials.  If the gcd is constant,
the rank of F is m + 1 outside the nine lines and a finite set of points, so no curve other than the nine lines
is a common integral curve of H_m.
It also prints the order of vanishing of the numerators at the eight triple points (three collinear cells).
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m3_bombieri_lang/sd_locus.py [m]
Needs cypari2.  m = 4: a few seconds.
"""
import sys
import time
from pathlib import Path

import cypari2

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
pari = cypari2.Pari()
pari.allocatemem(3000 * 10**6, silent=True)
X, Y, T = pari('X'), pari('Y'), pari('T')
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
LS = [1 + (i - 3) * X + (j - 5) * Y for (i, j) in CELLS]


def tdeg(P):
    if P == 0:
        return -1
    return int(pari.poldegree(pari.subst(pari.subst(P, X, T * X), Y, T * Y), T))


def strip(P):
    mult = []
    for l in LS:
        k = 0
        while True:
            q = pari.divrem(P, l, Y)
            if q[1] != 0:
                break
            P = q[0]
            k += 1
        mult.append(k)
    return P, mult


def main(m, nminors=3):
    out = []
    rows = [pari(l) for l in (HERE / ('sd_basis_m%d.txt' % m)).read_text().splitlines()[1:]]
    rows = [r * pari.denominator(pari.content(r)) for r in rows]
    d = len(rows)
    out.append('m = %d: %d tensors; degrees of the numerators: %s' % (m, d, sorted({tdeg(r[j]) for r in rows for j in range(m + 1)})))
    # triple points: three collinear cells vanish.  In (E : a : b): rows (-i : 1 : 0), columns (-j : 0 : 1),
    # diagonals (0 : 1 : -1), (0 : 1 : 1).  Affine X = a/L, Y = b/L, L = E + 3a + 5b.
    trip = [(-1, 1, 0), (0, 1, 0), (1, 1, 0), (-1, 0, 1), (0, 0, 1), (1, 0, 1), (0, 1, -1), (0, 1, 1)]
    orders = []
    for (E, a, b) in trip:
        L = E + 3 * a + 5 * b
        x0, y0 = pari(a) / L, pari(b) / L
        n3 = sum(1 for l in LS if pari.subst(pari.subst(l, X, x0), Y, y0) == 0)
        assert n3 == 3
        o = min(int(pari.valuation(pari.subst(pari.subst(r[j], X, x0 + T * X), Y, y0 + T * Y), T))
                for r in rows for j in range(m + 1) if r[j] != 0)
        orders.append(o)
    e = m // 2
    out.append('order of vanishing of the numerators at the eight triple points: %s  (denominator: order %d; '
               'so the homogeneous degree of the tensor there is >= %d, and nu = 4*degree + 3m >= %d)'
               % (orders, 3 * e, min(orders) - 3 * e, 4 * (min(orders) - 3 * e) + 3 * m))
    t0 = time.time()
    res = []
    choices = [list(range(m + 1)), list(range(d - m - 1, d)), list(range(m)) + [d - 1]]
    for idx in choices[:nminors]:
        idx = sorted(set(idx))
        if len(idx) != m + 1 or max(idx) >= d:
            continue
        M = pari.matrix(m + 1, m + 1, [rows[i][j] for i in idx for j in range(m + 1)])
        det = pari.matdet(M)
        r, mult = strip(det)
        out.append('minor of the tensors %s: total degree %d = (multiplicities of the nine lines %s, sum %d) + '
                   'residual of degree %d' % ([i + 1 for i in idx], tdeg(det), mult, sum(mult), tdeg(r)))
        print(out[-1], '[%.0f s]' % (time.time() - t0), file=sys.stderr, flush=True)
        res.append(r)
    g = res[0]
    for r in res[1:]:
        g = pari.gcd(g, r)
    gd = tdeg(g) if g != 0 else -1
    out.append('gcd of the residual polynomials: total degree %d' % gd)
    ok = (gd == 0)
    print('\n'.join(out))
    print('# matches' if ok else '# DIFFERS')


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 4)
