"""Written by an AI model, not read by a person.

Plane cubics over which the surface V of magic squares of squares could carry a curve of genus 1 (section 11 of
MOONSHOT_M3.md, M3-17).

By M3-15, if a curve of genus 1 of V~ lies over a cubic Gamma of the plane (E : al : be), then
  * Gamma is rational and the cover has exactly four branch points on its normalisation; they lie over four
    distinct special points of the arrangement (triple or double points), which form a set P;
  * on every cell line l the divisor cut by Gamma (degree 3) has an odd number of points of odd contact, all at
    points of P; so P meets every cell line, and
      - if l contains exactly one point x of P:  Gamma.l = x + 2y   (the residual quadratic has discriminant 0);
      - if l contains exactly two points x, x' of P:  Gamma.l = 2x + x' or x + 2x'  (the residual linear form
        vanishes at x or at x');
      - if l contains three points of P: no further condition.
(These are necessary conditions; smooth cubics are excluded because 3 is odd and they would need b = 0.)
For every set P of four special points that meets all nine lines and is not contained in a line, the script forms
the 6-dimensional space of cubics through P and computes a Groebner basis over Q of the conditions above (quadrics
in six unknowns).  If the leading monomials contain a pure power of each unknown, the conditions have no common
zero in the projective space of cubics.  Otherwise, if three points of P lie on a line L0 (then it is the line
al = 0 or be = 0), the script adds the condition that the cubic does not contain L0 and checks that the ideal
becomes the unit ideal: every solution is then reducible (L0 times a conic), and lines and conics are treated in
sd_genus1.py and sd_conics.py.  Any other case is printed for inspection.
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m3_bombieri_lang/sd_cubics.py
Needs sympy.  A few minutes.
"""
import itertools
import sys
import time

import sympy as sp

CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
LV = [sp.Matrix([1, i, j]) for (i, j) in CELLS]


def norm(v):
    v = list(v)
    lead = next(x for x in v if x != 0)
    return tuple(sp.Rational(x) / lead for x in v)


pts = {}
for i1, i2 in itertools.combinations(range(9), 2):
    x = norm(LV[i1].cross(LV[i2]))
    pts.setdefault(x, set()).update({i1, i2})
SPECIAL = sorted(pts, key=str)
assert len(SPECIAL) == 20
E, A, B, t = sp.symbols('E A B t')
MONS = [E**i * A**j * B**(3 - i - j) for i in range(4) for j in range(4 - i)]
YS = sp.symbols('y1:7')


def on_line(k, x):
    return (LV[k].T * sp.Matrix(x))[0] == 0


def direction(k, base):
    l = LV[k]
    for v in ([0, -l[2], l[1]], [-l[2], 0, l[0]], [-l[1], l[0], 0]):
        v = sp.Matrix(v)
        if any(c != 0 for c in v.cross(sp.Matrix(base))):
            return v
    raise ValueError


def conditions(P):
    M = sp.Matrix([[m.subs({E: x[0], A: x[1], B: x[2]}) for m in MONS] for x in P])
    ns = M.nullspace()
    assert len(ns) == 6
    F = sum(YS[k] * sum(ns[k][n] * MONS[n] for n in range(10)) for k in range(6))
    eqs = []
    for k in range(9):
        on = [x for x in P if on_line(k, x)]
        if len(on) >= 3:
            continue
        if len(on) == 1:
            base = on[0]
            d = direction(k, base)
            Ft = sp.Poly(sp.expand(F.subs({E: base[0] + t * d[0], A: base[1] + t * d[1], B: base[2] + t * d[2]},
                                          simultaneous=True)), t)
            c = [Ft.coeff_monomial(t**n) for n in range(4)]
            assert sp.expand(c[0]) == 0
            eqs.append(sp.expand(c[2]**2 - 4 * c[1] * c[3]))              # x + 2y
        else:
            # F(lam x + mu x') = lam mu (a1 lam + a2 mu): contact 2 at x iff a1 = 0, at x' iff a2 = 0
            x1, x2 = on
            lam = sp.symbols('lam')
            Ft = sp.Poly(sp.expand(F.subs({E: lam * x1[0] + t * x2[0], A: lam * x1[1] + t * x2[1],
                                           B: lam * x1[2] + t * x2[2]}, simultaneous=True)), lam, t)
            assert Ft.coeff_monomial(lam**3) == 0 and Ft.coeff_monomial(t**3) == 0
            eqs.append(sp.expand(Ft.coeff_monomial(lam**2 * t) * Ft.coeff_monomial(lam * t**2)))
    return eqs, F


if __name__ == '__main__':
    out = []
    ok = True
    t0 = time.time()
    ncover = nempty = nline = 0
    bad = []
    for P in itertools.combinations(SPECIAL, 4):
        if any(not any(on_line(k, x) for x in P) for k in range(9)):
            continue
        if any(all(on_line(k, x) for x in P) for k in range(9)):
            continue
        # four collinear points (on a line that is not a cell line) give reducible cubics only if the line is a
        # component; three collinear points are allowed
        ncover += 1
        eqs, F = conditions(P)
        G = sp.groebner(eqs, *YS, order='grevlex', domain=sp.QQ)
        lead = [sp.Poly(g, *YS).monoms(order='grevlex')[0] for g in G.exprs]
        pure = all(any(m[v] > 0 and sum(m) == m[v] for m in lead) for v in range(6))
        if pure:
            nempty += 1
        else:
            # three points of P on a line L0: an irreducible cubic through them does not contain L0, i.e. it does
            # not vanish at a fourth point of L0.  Add  w * F(fourth point) = 1  and test for the unit ideal.
            done = False
            for trio in itertools.combinations(P, 3):
                if sp.Matrix(trio[0]).cross(sp.Matrix(trio[1])).dot(sp.Matrix(trio[2])) == 0:
                    x4 = [sp.Rational(2) * a_ + sp.Rational(3) * b_ for a_, b_ in zip(trio[0], trio[1])]
                    assert norm(x4) not in [norm(x) for x in P]
                    val = sp.expand(F.subs({E: x4[0], A: x4[1], B: x4[2]}, simultaneous=True))
                    w_ = sp.symbols('w_')
                    G2 = sp.groebner(list(G.exprs) + [w_ * val - 1], *YS, w_, order='grevlex', domain=sp.QQ)
                    if list(G2.exprs) == [1]:
                        nline += 1
                        done = True
                    break
            if not done:
                bad.append((P, len(eqs), len(G.exprs)))
        print('%d sets done, %d without solution [%.0f s]' % (ncover, nempty, time.time() - t0), file=sys.stderr, flush=True)
    out.append('sets P of four special points meeting all nine cell lines (not on one cell line): %d' % ncover)
    out.append('sets for which the conditions have no common zero among the cubics through P: %d' % nempty)
    out.append('sets with three collinear points for which every solution contains the line through them (unit '
               'ideal after adding w * F(fourth point of the line) = 1): %d' % nline)
    out.append('sets left for inspection: %d' % len(bad))
    for P, ne, ng in bad:
        out.append('   P = %s: %d conditions, Groebner basis of %d elements' % ([tuple(str(c) for c in x) for x in P], ne, ng))
    print('\n'.join(out))
    print('# matches' if not bad else '# DIFFERS')
