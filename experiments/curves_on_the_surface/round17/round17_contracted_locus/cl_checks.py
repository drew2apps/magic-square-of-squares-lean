"""Written by an AI model, not read by a person.

Checks of the decoding and of the symmetry mechanism (round 17, sub-agent g1z); modulo 67108763 with the 14
tensors, and modulo 67108859 with the 9 tensors of the Klein eigenspace (+,+).  UNREVIEWED input data.
 1. Restriction to the nine cell lines.  Along a cell line f = 0 the coefficient of ds^24 (s a coordinate of the
    line) of each tensor is (c_12 / (Den/f^12)) with c_12 the coefficient of f^12 of the numerator in the
    direction of the line (the coefficients of f^0..f^11 must vanish).  The d polynomials c_12(s) form a d x 85
    matrix; rank 1 = the d restrictions are proportional with constant ratios (the map Phi contracts the line).
    Centre line x + y = 0: rank must be 1 and c_12 must be a constant times (s^3 - s)^12.
 2. All tensors vanish on the tangent lift of x = y (alpha = 0): N(x, x, 1) = 0 identically.
 3. Rank of (N; a; b) and of (N; N_x; N_y; N_u) at 20 random points of P(T); rank of the same 3 x d matrix at
    5 random points with dx = 0 (chart w = dx/dy = 0: rows A_0, d/dy A_0, A_1).
 4. The reflections.  tau: alpha <-> beta is (x, y) -> ((x+y-2)/(y-x), (x+y+2)/(y-x)); tau' = nu tau nu
    (alpha <-> -beta); sigma: x <-> y; nu: (x, y) -> (-x, -y); sigma nu (the reflection in the centre line).
    For each, the matrix T with
    eta_i(g P, dg v) = sum_j T_ij eta_j(P, v) is solved from d points and tested at 10 more (this tests that the
    space is invariant); T^2 = 1; the dimension of the (-1)-eigenspace is printed.
 5. Along the mirrors alpha = beta (y = x + 2, centre (1,-1)) and alpha = -beta (y = x - 2, centre (-1,1)):
    rank of (N; a; b) at 10 random points with u = the direction of the mirror (u = 1, the tangent lift) and at 10
    with u = the direction through the centre (not a tangent lift: that u is never 1); and the rank of (N; a)
    on the tangent lift (for a line the lift has u' = 0, so contraction by Phi means rank (N; a) = 1).
 6. Genus of the curves over the 13 lines (the nine cell lines, alpha = 0, beta = 0, alpha = beta, alpha = -beta)
    in characteristic p: s = the number of distinct points of the line on the (other) cell lines, counted modulo p;
    every component of the reduced preimage is a (Z/2)^(s-1)-cover of the line branched at these s points, of
    genus 1 + 2^(s-3) (s - 4)  (Riemann-Hurwitz; tame since p is odd).
 7. The monomials.  omega_4 (closed form of GENUS1_BOUND G1-1 (1), written in the chart) and the two basis vectors
    of the regular space of degree 20 (new20_p<prime>.npy, copied from the sibling folder): omega_4^5 lies in that
    plane, and omega_4^6 and omega_4 times each of the two lie in the span of the d tensors of degree 24
    (values at 40 random points of P(T); ranks).
Run from the repository root:  python3 -I experiments/research-pairing/round17_contracted_locus/cl_checks.py
Needs numpy, python-flint.  Last line: # matches / # DIFFERS against cl_checks.txt.
"""
import random
import sys
from math import comb
from pathlib import Path

import numpy as np
import flint

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import cl_lib as cl                                                # noqa: E402

out = []
ok = True


def taylor_line(B, j, c, mslope, p):
    """B[a, b]: coefficient of x^a y^b.  Coefficient of (y - y*)^j of B at y* = c - mslope x, as a polynomial in x."""
    n = B.shape[0]
    res = flint.nmod_poly([0], p)
    lin = flint.nmod_poly([c % p, (-mslope) % p], p)
    pw = [flint.nmod_poly([1], p)]
    for _ in range(n):
        pw.append(pw[-1] * lin)
    for b in range(j, n):
        col = flint.nmod_poly([int(v) for v in B[:, b]], p)
        if not col.is_zero():
            res += col * pw[b - j] * (comb(b, j) % p)
    return res


def den_value(x0, y0, p):
    f = (x0 ** 3 - x0) * (y0 ** 3 - y0) * ((x0 + y0) ** 3 - 4 * (x0 + y0)) % p
    return pow(f, 12, p)


def eta_values(A, P, v, p):
    """the d values eta_i(P; v) = dx^24 N_i(x, y, dy/dx) / Den."""
    x0, y0 = P
    dx, dy = v
    N = cl.eval_point(A, x0, y0, dy * pow(dx, -1, p) % p, p)[0]
    sc = pow(dx, 24, p) * pow(den_value(x0, y0, p), -1, p) % p
    return [int(c) * sc % p for c in N]


for p, which in ((cl.P_A, 14), (cl.P_B, 9)):
    A = cl.load(p, which)
    d = which
    rnd = random.Random(1711 + which)
    out.append('=== prime %d, %d tensors ===' % (p, d))
    # 1. cell lines
    Nm1 = np.zeros(A.shape[:1] + A.shape[2:], dtype=np.int64)     # N(x, y, -1) = sum_k (-1)^(24-k) A_k
    for k in range(25):
        Nm1 = (Nm1 + (-1) ** (24 - k) * A[:, k]) % p
    lines = []
    for c in (0, 2, -2):
        lines.append(('x+y=%d' % c, [lambda i, j, c=c: taylor_line(Nm1[i], j, c, 1, p)]))
    for c in (0, 1, -1):
        lines.append(('y=%d' % c, [lambda i, j, c=c: taylor_line(A[i, 24], j, c, 0, p)]))       # dx^24
        lines.append(('x=%d' % c, [lambda i, j, c=c: taylor_line(A[i, 0].T.copy(), j, c, 0, p)]))  # dy^24
    cube = flint.nmod_poly([0, p - 1, 0, 1], p) ** 12
    for name, (fn,) in lines:
        low = all(fn(i, j).is_zero() for i in range(d) for j in range(12))
        c12 = [fn(i, 12) for i in range(d)]
        Mx = flint.nmod_mat([[int(q[e]) for e in range(86)] for q in c12], p)
        rk = Mx.rank()
        extra = ''
        if name == 'x+y=0':
            prop = all((q - cube * int(q[12])).is_zero() for q in c12)    # (s^3 - s)^12 has lowest term s^12
            nzc = sum(1 for q in c12 if not q.is_zero())
            extra = '; every c_12 is a constant times (s^3 - s)^12: %s; non-zero constants: %d of %d' % (prop, nzc, d)
            ok &= prop and rk == 1 and nzc >= 1
        else:
            ok &= rk >= 2
        ok &= low
        out.append('1. cell line %s: coefficients of f^0..f^11 vanish: %s; rank of the %d restrictions: %d%s'
                   % (name, low, d, rk, extra))
    # 2. tangent lift of x = y
    S = np.zeros(2 * A.shape[-1], dtype=np.int64)
    worst = False
    for i in range(d):
        tot = np.zeros(2 * A.shape[-1], dtype=np.int64)
        for a in range(A.shape[-1]):
            tot[a:a + A.shape[-1]] += A[i, :, a, :].sum(axis=0) % p
        worst |= bool((tot % p).any())
    ok &= not worst
    out.append('2. N_i(x, x, 1) = 0 identically for all %d tensors: %s' % (d, not worst))
    # 3. ranks at random points
    r3 = [cl.rank3(A, rnd.randrange(2, p), rnd.randrange(2, p), rnd.randrange(2, p), p) for _ in range(20)]
    ok &= all(r == (3, 4, False) for r in r3)
    out.append('3. at 20 random points of P(T): (rank of (N; a; b), rank of (N; N_x; N_y; N_u), N = 0) = %s'
               % sorted(set(r3)))
    rinf = []
    for _ in range(5):
        x0, y0 = rnd.randrange(2, p), rnd.randrange(2, p)
        xp = np.array([pow(x0, i, p) for i in range(A.shape[-1])], dtype=np.int64)
        yp = np.array([pow(y0, i, p) for i in range(A.shape[-1])], dtype=np.int64)
        dyp = np.array([i * pow(y0, i - 1, p) % p if i else 0 for i in range(A.shape[-1])], dtype=np.int64)
        row0 = (A[:, 0] @ yp % p) @ xp % p
        row1 = (A[:, 0] @ dyp % p) @ xp % p
        row2 = (A[:, 1] @ yp % p) @ xp % p
        rinf.append(cl.rank_mod([row0, row1, row2], p))
    ok &= all(r == 3 for r in rinf)
    out.append('3. at 5 random points with dx = 0 (chart w = dx/dy): rank of (N~; N~_y; N~_w) = %s' % sorted(set(rinf)))
    # 4. reflections
    def tau(P, v, s=1):
        x0, y0 = P
        dx, dy = v
        x0, y0, dx, dy = s * x0, s * y0, s * dx, s * dy
        iv = pow((y0 - x0) % p, -1, p)
        P2 = ((x0 + y0 - 2) * iv % p, (x0 + y0 + 2) * iv % p)
        v2 = (((2 * y0 - 2) * dx + (2 - 2 * x0) * dy) * iv * iv % p, ((2 * y0 + 2) * dx - (2 * x0 + 2) * dy) * iv * iv % p)
        return (s * P2[0] % p, s * P2[1] % p), (s * v2[0] % p, s * v2[1] % p)

    maps = [('tau (alpha <-> beta)', lambda P, v: tau(P, v, 1)),
            ("tau' (alpha <-> -beta)", lambda P, v: tau(P, v, -1)),
            ('sigma (alpha -> -alpha)', lambda P, v: ((P[1], P[0]), (v[1], v[0]))),
            ('nu (beta -> -beta)', lambda P, v: (((-P[0]) % p, (-P[1]) % p), ((-v[0]) % p, (-v[1]) % p))),
            ('sigma nu (E -> -E)', lambda P, v: (((-P[1]) % p, (-P[0]) % p), ((-v[1]) % p, (-v[0]) % p)))]
    for name, g in maps:
        pts = [((rnd.randrange(2, p), rnd.randrange(2, p)), (rnd.randrange(2, p), rnd.randrange(2, p)))
               for _ in range(d + 10)]
        E = flint.nmod_mat([eta_values(A, P, v, p) for P, v in pts], p)          # (d+10) x d
        E2 = flint.nmod_mat([eta_values(A, *g(P, v), p) for P, v in pts], p)
        E0 = flint.nmod_mat([E.tolist()[r] for r in range(d)], p)
        # row vectors: e'(pt) = e(pt) . T^t   =>   T^t = E0^(-1) E2_0
        Tt = E0.inv() * flint.nmod_mat([E2.tolist()[r] for r in range(d)], p)
        inv_ok = (E * Tt) == E2
        ident = flint.nmod_mat(d, d, [1 if i == j else 0 for i in range(d) for j in range(d)], p)
        sq = (Tt * Tt) == ident
        dminus = d - (Tt + ident).rank()
        dplus = d - (Tt - ident).rank()
        ok &= inv_ok and sq and dminus + dplus == d
        out.append('4. %s: the span is invariant (tested at 10 further points): %s; T^2 = 1: %s; dimensions of the '
                   '(+1, -1) eigenspaces: (%d, %d)' % (name, inv_ok, sq, dplus, dminus))
    # 5. the mirrors alpha = +-beta
    for name, sh, (cx, cy) in (('alpha = beta', 2, (1, -1)), ('alpha = -beta', -2, (-1, 1))):
        rt, rp, rl, n0 = [], [], [], False
        for _ in range(10):
            x0 = rnd.randrange(3, p - 3)
            y0 = (x0 + sh) % p
            a, b, z = cl.rank3(A, x0, y0, 1, p)
            rt.append(a)
            Nv, Nx, Ny, Nu = cl.eval_point(A, x0, y0, 1, p)
            rl.append(cl.rank_mod([Nv, (Nx + Ny) % p], p))
            n0 |= z
            up = (y0 - cy) * pow(x0 - cx, -1, p) % p
            assert up != 1
            a, b, z = cl.rank3(A, x0, y0, up, p)
            rp.append(a)
            n0 |= z
        out.append('5. mirror %s, 10 random points: rank of (N; a; b) on the tangent lift (u = 1): %s; in the direction '
                   'through the centre (%d,%d): %s; N = 0 somewhere: %s; rank of (N; a) on the tangent lift '
                   '(1 would mean: Phi contracts the mirror line): %s'
                   % (name, sorted(set(rt)), cx, cy, sorted(set(rp)), n0, sorted(set(rl))))
        ok &= not n0 and max(rp) <= 2 and min(rl) == 2

    # 6. genus over the 13 lines, modulo p
    cells = {'cell (%d,%d)' % (i, j): (1, i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)}
    others = {'alpha = 0': (0, 1, 0), 'beta = 0': (0, 0, 1), 'alpha = beta': (0, 1, -1), 'alpha = -beta': (0, 1, 1)}

    def meet(l1, l2):
        c = [(l1[1] * l2[2] - l1[2] * l2[1]) % p, (l1[2] * l2[0] - l1[0] * l2[2]) % p, (l1[0] * l2[1] - l1[1] * l2[0]) % p]
        k = next(i for i in range(3) if c[i])
        iv = pow(c[k], -1, p)
        return tuple(v * iv % p for v in c)

    gen = []
    for name, l in list(cells.items()) + list(others.items()):
        pts = {meet(l, l2) for n2, l2 in cells.items() if n2 != name}
        sN = len(pts)
        g2 = 1 + (2 ** (sN - 3) * (sN - 4) if sN >= 3 else None)
        gen.append((name, sN, g2))
    ok &= [g for n, sN, g in gen if n == 'cell (0,0)'] == [1] and sum(1 for n, sN, g in gen if g <= 1) == 3
    out.append('6. (line, number s of special points modulo p, genus of the components over it): %s' % gen)

    # 7. omega_4^6 and omega_4 * (degree 20) in the span
    st20 = cl.ts.Setup(20, (), p)
    A20 = st20.arrays((np.load(HERE.parent / 'round17_tensor_scan' / ('new20_p%d.npy' % p)) % p).T.copy())

    def ev(Arr, m, x0, y0, u0):
        n = Arr.shape[-1]
        xp = np.array([pow(x0, i, p) for i in range(n)], dtype=np.int64)
        yp = np.array([pow(y0, i, p) for i in range(n)], dtype=np.int64)
        up = np.array([pow(u0, m - k, p) for k in range(m + 1)], dtype=np.int64)
        return [int(c) for c in ((Arr @ yp % p) @ xp % p) @ up % p]

    i2 = pow(2, -1, p)
    rows = []
    for _ in range(40):
        x0, y0, u0 = (rnd.randrange(2, p) for _ in range(3))
        E, al = (x0 + y0) * i2 % p, (y0 - x0) * i2 % p
        w0, w1, w2 = -(u0 - 1) * i2 % p, (1 + u0) * i2 % p, (x0 * u0 - y0) * i2 % p
        n4 = (E * E * w0 ** 4 - al * al * w1 ** 4 - w2 ** 4 - 3 * (al * al + 1) * w1 * w1 * w2 * w2
              - 4 * al * w1 * w2 * (w1 * w1 + w2 * w2) + 3 * E * E * w1 * w1 * w2 * w2) % p
        Dv = (x0 ** 3 - x0) * (y0 ** 3 - y0) * ((x0 + y0) ** 3 - 4 * (x0 + y0)) % p
        f4 = n4 * Dv % p * pow(x0 + y0, -1, p) % p               # numerator of omega_4 over D^2
        n20 = ev(A20, 20, x0, y0, u0)
        rows.append(ev(A, 24, x0, y0, u0) + [pow(f4, 6, p), f4 * n20[0] % p, f4 * n20[1] % p, pow(f4, 5, p)] + n20)
    rk = lambda cols: flint.nmod_mat([[r[c] for c in cols] for r in rows], p).rank()
    r_d, r_all, r_prod, r_20 = rk(range(d)), rk(range(d + 3)), rk(range(d, d + 3)), rk(range(d + 3, d + 6))
    ok &= r_d == d and r_all == d and r_prod == 2 and r_20 == 2
    out.append('7. ranks at 40 random points: the %d tensors: %d; with omega_4^6 and omega_4 x (two basis vectors of '
               'degree 20) added: %d; the three products alone: %d; (omega_4^5, the two basis vectors of degree 20): %d'
               % (d, r_d, r_all, r_prod, r_20))

body = 'Written by an AI model, not read by a person.\n' + '\n'.join(out) + '\n'
print(body, end='')
txt = HERE / 'cl_checks.txt'
if not ok:
    print('# DIFFERS')
elif not txt.exists():
    txt.write_text(body + '# matches\n')
    print('# matches')
else:
    print('# matches' if txt.read_text() == body + '# matches\n' else '# DIFFERS')
