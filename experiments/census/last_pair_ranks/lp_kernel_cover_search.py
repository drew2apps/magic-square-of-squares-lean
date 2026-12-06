#!/usr/bin/env python3
"""Written by an AI model, not read by a person.

A targeted point search: the 2-coverings of F (the full-2-torsion curve of the class of E(14, +d), resp. E(23, -d),
of (627,364)) that belong to the kernel of the Cassels-Tate pairing on Sel^2(F) and are not torsion classes.  If the
rank is 2, these twelve coverings (three classes modulo the 2-torsion, four translates each) are exactly the ones
that carry the rational points.  PARI's ell2cover gives a basis of Sel^2 only, so lp_cover_search.py did not
necessarily look at them.  "computed (PARI)"; a search: it can show rank 2 (a point of infinite order, checked
exactly on F), never rank 0.

    python3 -I experiments/census/last_pair_ranks/lp_kernel_cover_search.py [height bound, default 300000]

For a class (a1, a2): x - r1 = a1 u^2, x - r2 = a2 v^2, x - r3 = a1 a2 w^2.  The conic a1 u^2 - a2 v^2 = (r2 - r1) z^2
is parametrised (qfsolve, qfparam), which gives the quartic Y^2 = a1 a2 (a1 u(p,q)^2 + (r1 - r3) z(p,q)^2); it is
minimised and reduced (hyperellminimalmodel, hyperellred) and searched (hyperellratpoints).  A point is mapped back
to (p : q), then x = r1 + a1 (u/z)^2, and tested exactly: (x - r1)(x - r2)(x - r3) a rational square, y != 0.
The kernel classes are those printed by lp_theta4.py step (A) (recomputed here with the same functions).
"""
import sys, random, time, pathlib
from fractions import Fraction as Fr
from math import isqrt
AV = list(sys.argv)
ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'scripts' / 'census' / 'g1_full'))
import rank_indep as RI, rank_second as R2
import cypari2
pari = cypari2.Pari()
H = int(AV[1]) if len(AV) > 1 else 300000
CURVES = {'E(14,+d)[627,364]': (-199774115933228932, 71538173569198332, 128235942364030596),
          'E(23,-d)[627,364]': (-281076185895814404, -261967375367361668, 543043561263176068)}
def is_sq(x):
    x = Fr(x)
    if x < 0: return False
    a, b = isqrt(x.numerator), isqrt(x.denominator)
    return a * a == x.numerator and b * b == x.denominator
def kernel(es):
    bad, loc, sel, kum, enc, places = R2.full_selmer2(es, random.Random(1))
    Ds = [R2.DFull(es, a) for a in sel]
    M = [[Ds[i].pairing(b)[0] for b in sel] for i in range(len(sel))]
    rows = [sum((0 if v == 1 else 1) << j for j, v in enumerate(rw)) for rw in M]
    sq = lambda c: RI.sqfree_part(Fr(c).numerator * Fr(c).denominator)
    tors = {(sq(kum(e)[0]), sq(kum(e)[1])) for e in es} | {(1, 1)}
    ker = set()
    for mask in range(1 << len(sel)):
        if all(bin(mask & r).count('1') % 2 == 0 for r in rows):
            d1 = d2 = 1
            for i in range(len(sel)):
                if mask >> i & 1: d1 *= sel[i][0]; d2 *= sel[i][1]
            ker.add((RI.sqfree_part(d1), RI.sqfree_part(d2)))
    return sorted(ker - tors, key=lambda c: (abs(c[0]), abs(c[1]), c)), len(sel), len(ker)
def search(es, a):
    r1, r2, r3 = es; a1, a2 = a
    G = pari.matdiagonal([a1, -a2, r1 - r2])
    sol = pari.qfsolve(G)
    assert str(pari.type(sol)) == 't_COL', 'the conic has no point'
    P = pari.qfparam(G, sol)                       # (u, v, z) = P (p^2, pq, q^2)
    x = pari('x')
    u = P[0, 0] * x**2 + P[0, 1] * x + P[0, 2]; z = P[2, 0] * x**2 + P[2, 1] * x + P[2, 2]
    Q = a1 * a2 * (a1 * u**2 + (r1 - r3) * z**2)
    Q = Q * pari.denominator(pari.content(Q))**2
    c = pari.content(Q); Q = Q / pari.core(c, 1)[1]**2          # remove the square part of the content
    W, m1 = pari('(q)->my(m, w = hyperellminimalmodel(q, &m)); [w, m]')(Q)
    Wr, m2 = pari('(w)->my(m, r = hyperellred(w, &m)); [r, m]')(W)
    pts = pari.hyperellratpoints(Wr, H)
    out = []
    for pt in pts:
        v = pari.matrix(2, 1, [pt[0], 1])
        v = m1[1] * (m2[1] * v)
        p_, q_ = Fr(str(v[0, 0])), Fr(str(v[1, 0]))
        ev = lambda f: sum(Fr(str(pari.polcoef(f, k))) * p_**k * q_**(2 - k) for k in range(3))
        uu, zz = ev(u), ev(z)
        if zz == 0: continue
        X = r1 + a1 * (uu / zz)**2
        yy2 = (X - r1) * (X - r2) * (X - r3)
        assert is_sq(yy2), 'a point of the covering does not map to the curve: the model is wrong'
        if yy2 != 0: out.append(X)
    return len(pts), out, max(len(str(abs(int(cf)))) for cf in pari.Vec(Wr[0]))
total_inf = 0
for name, es in CURVES.items():
    ker, dim, nk = kernel(es)
    print('%s: dim Sel^2(F) = %d, kernel of the pairing of order %d; coverings searched (kernel minus torsion): %d, height bound %d' % (name, dim, nk, len(ker), H))
    for a in ker:
        t = time.time()
        n, good, sz = search(es, a)
        total_inf += len(good)
        print('  class (%d, %d): reduced quartic with coefficients of at most %d digits; points found %d; of infinite order on F: %d%s'
              % (a[0], a[1], sz, n, len(good), ('   x = %s' % good[0]) if good else ''), flush=True)
print('points of infinite order found: %d' % total_inf)
print('# matches' if total_inf == 0 else '# DIFFERS')
