"""Written by an AI model, not read by a person.

M3-11: graphs of maps of degree 2 (base curves of bidegree (1,2): t = N(x)/D(x); by the exchange of x and t also
(2,1)) that avoid the eight crossing points (0,0), (oo,oo), (0,oo), (oo,0), (+-1,+-1) of the two graphs of one
form.  By the parity lemma M3-9 of MOONSHOT_M3.md (d_x + d_t = 3 is odd), such a curve with b <= 4 on X5 or on
X_exc has exactly four odd points; they are four of the 48 special points (16 triple points, 32 crossing points
of D_{0,8} with D_{L,U}), each of the eight branch graphs contains exactly one of them, and on each graph the
pulled-back cubic is (linear factor at that point) x (a square).  This script enumerates, exactly over
Q(zeta_24), all sets of four special points that cover the eight graphs once each and have distinct
x-coordinates, forms the pencil of curves t = N/D through them, and computes the gcd in the pencil parameter of
the eight discriminants of the residual quadratics.  A curve as above can exist only where the gcd has a root
(or at the member at infinity if all eight discriminants vanish there).
The coordinate xi with x = (2 xi + 1)/(xi + 2) is used so that no special point has xi = oo.
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m3_bombieri_lang/classify_12.py
Needs cypari2 (not Sage).
"""
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True                                  # leave no __pycache__ in the other folder
sys.path.insert(0, str(HERE.parent / 'xexc_curves'))
import xc_common as xc                                            # noqa: E402

pari = xc.pari
X, ONE, I, TPOL = xc.X, xc.ONE, xc.I, xc.TPOL
ZERO = 0 * ONE
lam = pari('lam')
ok = True
out = []

GR = {}
for name, s in (('+', I), ('-', -I)):
    GR['0' + name] = (s, ZERO, ZERO, ONE)
    GR['8' + name] = (ZERO, s, ONE, ZERO)
    GR['L' + name] = (ONE - s, ONE + s, ONE + s, ONE - s)
    GR['U' + name] = (ONE - s, -(ONE + s), ONE + s, -(ONE - s))
NAMES = sorted(GR)
# graphs in the coordinate xi:  t = ((2A + B) xi + (A + 2B)) / ((2C + D) xi + (C + 2D))
GXI = {k: (2 * A + B, A + 2 * B, 2 * C + D, C + 2 * D) for k, (A, B, C, D) in GR.items()}


def xi_of(x):
    """xi with x = (2 xi + 1)/(xi + 2);  x given as 'oo' or a field element."""
    if x == 'oo':
        return -2 * ONE
    assert x - 2 != 0
    return (1 - 2 * x) / (x - 2)


def on_graph(k, xi, t):
    """t = 'oo' or element; is (xi, t) on graph k?"""
    A, B, C, D = GXI[k]
    num, den = A * xi + B, C * xi + D
    assert not (num == 0 and den == 0)
    if t == 'oo':
        return den == 0
    return num - t * den == 0


# ---- the 48 special points -------------------------------------------------------------------------------------
SPECIAL = []            # (xi, t, frozenset of the two graphs, label)
for s in (I, -I):
    for other in (ONE, -ONE, ZERO, 'oo'):
        SPECIAL.append((xi_of(s), other, 'triple'))        # (x, t) = (+-i, other)
        SPECIAL.append((xi_of(other), s, 'triple'))        # (x, t) = (other, +-i)
for k in ('0+', '0-', '8+', '8-'):
    for l in ('L+', 'L-', 'U+', 'U-'):
        A, B, C, D = GXI[k]
        A2, B2, C2, D2 = GXI[l]
        q = (A * X + B) * (C2 * X + D2) - (A2 * X + B2) * (C * X + D)
        assert int(pari.poldegree(q, X)) == 2
        roots = pari.nfroots(TPOL, pari.lift(q))
        assert len(roots) == 2
        for r in roots:
            xr = pari.Mod(r, TPOL)
            den = C * xr + D
            assert den != 0
            SPECIAL.append((xr, (A * xr + B) / den, 'crossing'))
PTS = []
for xi, t, lab in SPECIAL:
    on = frozenset(k for k in NAMES if on_graph(k, xi, t))
    ok &= (len(on) == 2)
    PTS.append((xi, t, on, lab))
ok &= (len(PTS) == 48)
out.append('special points: %d (triple: %d, crossing: %d); each lies on exactly two of the eight graphs: %s'
           % (len(PTS), sum(1 for p in PTS if p[3] == 'triple'), sum(1 for p in PTS if p[3] == 'crossing'), ok))

# ---- all sets of four special points covering the eight graphs once each ------------------------------------
covers = []


def extend(chosen, covered):
    if len(covered) == 8:
        covers.append(list(chosen))
        return
    first = next(k for k in NAMES if k not in covered)
    for idx, p in enumerate(PTS):
        if first in p[2] and not (p[2] & covered):
            chosen.append(idx)
            extend(chosen, covered | p[2])
            chosen.pop()


extend([], frozenset())
out.append('sets of four special points covering the eight graphs once each: %d' % len(covers))

# ---- the pencils -------------------------------------------------------------------------------------------------
stats = Counter()
cands = []


def polys(vec):
    n2, n1, n0, d2, d1, d0 = vec
    return n2 * X**2 + n1 * X + n0, d2 * X**2 + d1 * X + d0


def discs(Np, Dp, sel):
    """the eight discriminants (in lam) of the residual quadratics; sel: graph -> xi of its special point."""
    res = []
    for k in NAMES:
        A, B, C, D = GXI[k]
        c = Np * (C * X + D) - Dp * (A * X + B)
        lin = X - sel[k]
        qr = pari.divrem(c, lin, X)
        assert qr[1] == 0
        r = qr[0]
        r2, r1, r0 = pari.polcoef(r, 2, X), pari.polcoef(r, 1, X), pari.polcoef(r, 0, X)
        res.append(r1 * r1 - 4 * r2 * r0)
    return res


for cov in covers:
    stats['covers'] += 1
    pts = [PTS[i] for i in cov]
    xis = {str(pari.lift(p[0])) for p in pts}
    if len(xis) < 4:
        stats['two points with the same x (no graph through them): skipped'] += 1
        continue
    rows = []
    for xi, t, on, lab in pts:
        if t == 'oo':
            rows.append([ZERO, ZERO, ZERO, xi * xi, xi, ONE])                     # D(xi) = 0
        else:
            rows.append([xi * xi, xi, ONE, -t * xi * xi, -t * xi, -t])           # N(xi) - t D(xi) = 0
    M = pari.matrix(4, 6, [e for r in rows for e in r])
    Kr = pari.matker(M)
    if len(Kr) != 2:
        # four points on one fibre t = c: the forms through them are (t - c) D(x), all reducible (a curve of
        # bidegree (1,2) meets a fibre t = c in two points)
        ts = {('oo' if p[1] == 'oo' else str(pari.lift(p[1] * ONE))) for p in pts}
        if len(Kr) == 3 and len(ts) == 1:
            stats['four points on one fibre t = c (kernel of dimension 3, every form reducible)'] += 1
        else:
            stats['kernel of dimension %d (not a pencil): NOT TREATED' % len(Kr)] += 1
            ok = False
        continue
    v1 = [Kr[i, 0] for i in range(6)]
    v2 = [Kr[i, 1] for i in range(6)]
    N1, D1 = polys(v1)
    N2, D2 = polys(v2)
    sel = {}
    for xi, t, on, lab in pts:
        for k in on:
            sel[k] = xi
    ds = discs(N1 + lam * N2, D1 + lam * D2, sel)
    g = 0
    for dd in ds:
        g = pari.gcd(g, dd)
    gdeg = int(pari.poldegree(g, lam)) if g != 0 else -1
    # the member at infinity
    dinf = discs(N2, D2, sel)
    inf_all_zero = all(dd == 0 for dd in dinf)
    stats['pencils examined'] += 1
    if g == 0:
        stats['all eight discriminants vanish identically on the pencil'] += 1
        cands.append((cov, 'identically'))
    elif gdeg >= 1:
        # are the common roots degenerate members (N and D with a common factor)?
        res = pari.polresultant(N1 + lam * N2, D1 + lam * D2, X)
        rem = pari.lift(pari.Mod(res**gdeg, g)) if res != 0 else 0
        if res == 0 or rem == 0:
            stats['gcd of degree >= 1 supported on degenerate members (N, D not coprime)'] += 1
        else:
            stats['gcd of degree >= 1 with a non-degenerate root'] += 1
            cands.append((cov, 'gcd degree %d' % gdeg))
    else:
        stats['gcd of the eight discriminants is constant'] += 1
    if inf_all_zero:
        res2 = pari.polresultant(N2, D2, X)
        if res2 == 0:
            stats['member at infinity: discriminants vanish, member degenerate'] += 1
        else:
            stats['member at infinity: discriminants vanish, member non-degenerate'] += 1
            cands.append((cov, 'member at infinity'))
for k in sorted(stats):
    out.append('    %s: %d' % (k, stats[k]))
out.append('candidate pencils left (a curve with b <= 4 avoiding the eight crossing points could only be '
           'there): %d' % len(cands))
for cov, why in cands[:40]:
    out.append('    points %s: %s' % (cov, why))
print('\n'.join(out))
print('# matches' if ok and not cands else '# DIFFERS')
