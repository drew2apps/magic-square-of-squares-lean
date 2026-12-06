# Written by an AI model (m3p), not read by a person.
# Cross-check of the model used in as148_conics.py against a statement of Auel-Singer (Prop. 4.3 as read: the
# components of the preimages of lines on the magic quartic del Pezzo surfaces are smooth of genus 17, degree 16,
# or genus 5, degree 8). In the plane model a line of dP4_S lies over the conic tangent to the five lines of S.
# For every 5-set S with no three concurrent lines: genus 1 + 2^(r-2)(b-4) and degree 2^r (H.C = 2^r, because the
# map V -> P^2 pulls O(1) back to 2H and a component has degree 2^r over the conic).
import itertools, sympy as sp, mpmath as mp
from collections import Counter
mp.mp.dps = 60
cells = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
def conc(T):
    return any((b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0]) == 0 for a, b, c in itertools.combinations(T, 3))
u0, u1, u2, t = sp.symbols('u0 u1 u2 t')
mons = [u0**2, u1**2, u2**2, u0*u1, u0*u2, u1*u2]
cnt = Counter()
for S in itertools.combinations(cells, 5):
    if conc(S): continue
    M = sp.Matrix([[m.subs({u0: 1, u1: i, u2: j}) for m in mons] for (i, j) in S])
    ns = M.nullspace(); assert len(ns) == 1
    Qd = sum(c*m for c, m in zip(ns[0], mons))
    H = sp.hessian(Qd, (u0, u1, u2)) / 2
    A = H.adjugate()
    # numeric: parametrise conic x^T A x = 0 via an approximate point; group intersection points numerically
    An = mp.matrix([[mp.mpf(sp.N(A[k, l], 70)) for l in range(3)] for k in range(3)])
    # find a point: intersect with line x2 = 0 ... use generic line x = P0 + s*P1, solve quadratic
    P0 = mp.matrix([1, mp.mpf('0.31'), mp.mpf('-0.27')]); P1 = mp.matrix([0, 1, mp.mpf('0.613')])
    f = lambda X, Y: (X.T * An * Y)[0]
    a2, a1, a0 = f(P1, P1), 2*f(P0, P1), f(P0, P0)
    s0 = (-a1 + mp.sqrt(a1*a1 - 4*a2*a0)) / (2*a2)
    Q = P0 + s0*P1  # a point of the conic (complex)
    # parametrise: x(s) = Q + s*D, second intersection; conic points = line through Q with direction (1, s, 0)-ish
    pts = []
    for ci, (i, j) in enumerate(cells):
        l = mp.matrix([1, i, j])
        # points of conic on line l: solve on the line, then map to parameter = slope from Q
        # param of conic from Q: for direction d(s) = (0,1,s) + Q-independent, x = Q + mu d, mu = -2 f(Q,d)/f(d,d)
        # the slope parameter of a point X != Q is the s with X - Q parallel to (c, 1, s) projectively; use cross ratio
        # simpler: take two points of l, solve quadratic on l
        # basis of l: two vectors orthogonal to l
        if (i, j) != (0, 0):
            V1 = mp.matrix([-i, 1, 0]) if i != 0 else mp.matrix([-j, 0, 1])
            V2 = mp.matrix([-j, 0, 1]) if i != 0 else mp.matrix([0, 1, 0])
        else:
            V1 = mp.matrix([0, 1, 0]); V2 = mp.matrix([0, 0, 1])
        B1 = V1 + mp.mpf('0.377')*V2; B2 = mp.mpf('0.523')*V1 - V2
        c2, c1, c0 = f(B2, B2), 2*f(B1, B2), f(B1, B1)
        dsc = c1*c1 - 4*c2*c0
        if abs(dsc) < mp.mpf(10)**-40:
            sols = [(-c1/(2*c2), 2)]
        else:
            sq = mp.sqrt(dsc); sols = [((-c1+sq)/(2*c2), 1), ((-c1-sq)/(2*c2), 1)]
        for sv, m in sols:
            X = B1 + sv*B2
            X = X / X[0] if abs(X[0]) > mp.mpf(10)**-30 else X / (X[1] if abs(X[1]) > mp.mpf(10)**-30 else X[2])
            pts.append((X, ci, m))
    groups = []
    for X, ci, m in pts:
        for g in groups:
            if mp.norm(X - g[0]) < mp.mpf(10)**-35:
                g[1][ci] ^= (m % 2); break
        else:
            v = [0]*9; v[ci] = m % 2; groups.append([X, v])
    vv = [v for _, v in groups if any(v) and not all(v)]
    b = len(vv); basis = []
    for x in [int(''.join(map(str, v)), 2) for v in vv] + [511]:
        for bb in basis: x = min(x, x ^ bb)
        if x: basis.append(x)
    r = len(basis) - 1
    g = 1 + sp.Rational(2)**(r-2)*(b-4) if r >= 1 else 'unramified'
    cnt[(b, r, g, 2**r)] += 1
print('5-sets with no three concurrent lines:', sum(cnt.values()))
print('(b, r, genus, degree) : number of 5-sets', dict(cnt))
