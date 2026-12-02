"""Written by an AI model (g1c), not read by a person.

G1-BMY: a Miyaoka-type inequality for the G-orbit of a curve of geometric genus 1 on the surface V of 3x3 magic
squares of squares (Auel-Singer's V in P^8; (Z/2)^8-cover of P^2 branched on the nine cell lines; 256 nodes), from
Langer's BMY inequality for log canonical pairs (math/0012180, Thm 0.1; local bound Cor 7.8; finite maps Lemma 7.1;
as read through a page reader).  Exact rational arithmetic (fractions / sympy).

Part 1 recomputes the invariants used (special points, e(V), e_orb(V), K^2) from the arrangement.
Part 2 states the two inequalities as polynomials in alpha and checks them symbolically against a hand derivation.
Part 3 positive controls: known curves (with their own e(D~)) must satisfy the inequalities for every alpha.
Part 4 the consequence for genus-1 curves avoiding the exceptional curves (n_P = 0): degree <= 4 under (L_alpha).
Part 5 kill test of the bookkeeping: for a single irreducible curve on a smooth surface with only nodes, the same
        bookkeeping reproduces Miyaoka's inequality (PRIMS 44 (2008), Thm 1.3 (i), as read) identically.
Part 6 a table: for which d and triple-point data (S1 = sum nu_P, S2 = sum nu_P^2) some alpha violates one of the
        inequalities (ignoring the lc hypothesis), and the smallest such alpha.
Run: python3 bmy_bound.py   (seconds)
"""
import itertools
from fractions import Fraction as Fr
import sympy as sp

out = []
ok = True
# ---------------- Part 1: arrangement and invariants ----------------
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
LV = {c: sp.Matrix([1, c[0], c[1]]) for c in CELLS}
def norm(v):
    lead = next(x for x in v if x != 0)
    return tuple(sp.nsimplify(x / lead) for x in v)
pts = {}
for c1, c2 in itertools.combinations(CELLS, 2):
    pts.setdefault(norm(LV[c1].cross(LV[c2])), set()).update({c1, c2})
T = {x: s for x, s in pts.items() if len(s) == 3}
Dp = {x: s for x, s in pts.items() if len(s) == 2}
assert len(T) == 8 and len(Dp) == 12 and len(pts) == 20
# Euler numbers: e(P^2 minus lines) = 3 - e(union); e(union) = 9*2 - sum over points (k-1)
e_union = 9 * 2 - sum(len(s) - 1 for s in pts.values())
e_open = 3 - e_union
e_lines_open = sum(2 - sum(1 for x, s in pts.items() if c in s) for c in CELLS)
N = 256
eV = e_open * N + e_lines_open * (N // 2) + len(Dp) * (N // 4) + len(T) * (N // 8)
eorbV = Fr(eV) - Fr(1, 2) * 256
K2 = Fr(9, 4) * N
out.append('Part 1: e(P2 - lines) = %d, sum e(line minus special pts) = %d, e(V) = %d, e(V~) = %d, e_orb(V) = %s, '
           'K_V^2 = %s, c2(V~) = %d' % (e_open, e_lines_open, eV, eV + 256, eorbV, K2, eV + 256))
ok &= (eV + 256 == 768 and eorbV == 384 and K2 == 576)
# triple points per cell line (used in Part 6)
tp_on_line = {c: [x for x, s in T.items() if c in s] for c in CELLS}
out.append('         triple points per cell line: ' + ', '.join('%s:%d' % (c, len(v)) for c, v in tp_on_line.items()))

# ---------------- Part 2: the inequalities ----------------
al, d, chi, S1x, S2x, dl = sp.symbols('alpha d chi S1x S2x delta')
# chi = e(D~)/256, S1x = sum_x n_x / 256, S2x = sum_x n_x^2 / 256 (sums over the 256 nodes)
# Version V: pair (V, alpha D_V).  LHS (K_V + alpha D_V)^2 ; RHS 3 e_orb with the bounds (B1), (B2)
LHS_V = 576 + 2 * al * 384 * d + al**2 * 256 * d**2
delta_D = (384 * d + 256 * d**2 + 256 * chi - 256 * S2x / 2) / 2          # 2 delta = K.D + D~^2 + e(D~)
RHS_V = 3 * (384 - al * 256 * chi + al**2 * delta_D + al * 256 * S1x / 2 + al**2 * 256 * S2x / 8)
F_V = sp.expand((RHS_V - LHS_V) / 256)
# Version V~: pair (V~, alpha D)
LHS_T = 576 + 2 * al * 384 * d + al**2 * (256 * d**2 - 256 * S2x / 2)
RHS_T = 3 * (768 - al * 256 * chi + al**2 * delta_D)
F_T = sp.expand((RHS_T - LHS_T) / 256)
hand_V = sp.Rational(9, 4) - 3 * al * d - 3 * al * chi + sp.Rational(3, 2) * al * S1x \
    + al**2 * (sp.Rational(9, 4) * d + d**2 / 2 + sp.Rational(3, 2) * chi) - sp.Rational(3, 8) * al**2 * S2x
hand_T = sp.Rational(27, 4) - 3 * al * d - 3 * al * chi + al**2 * (sp.Rational(9, 4) * d + d**2 / 2
                                                                    + sp.Rational(3, 2) * chi) - al**2 * S2x / 4
ok &= sp.expand(F_V - hand_V) == 0 and sp.expand(F_T - hand_T) == 0
out.append('Part 2: (3 e_orb - (K+alpha D)^2)/256 >= F, with')
out.append('   F_V  = ' + str(F_V))
out.append('   F_V~ = ' + str(F_T))
out.append('   (chi = e(D~)/256; S1x, S2x = sum over nodes of n_x, n_x^2, divided by 256); equal to the hand forms: %s'
           % (sp.expand(F_V - hand_V) == 0 and sp.expand(F_T - hand_T) == 0))

def minval(F, subs, lo=Fr(0), hi=Fr(1)):
    """min of the quadratic F(alpha) over [lo, hi], exact."""
    q = sp.Poly(sp.expand(F.subs(subs)), al)
    c = [sp.Rational(x) for x in q.all_coeffs()]
    while len(c) < 3:
        c = [0] + c
    A, B, Cc = c
    cand = [sp.Rational(lo), sp.Rational(hi)]
    if A != 0:
        v = -B / (2 * A)
        if lo <= v <= hi:
            cand.append(v)
    vals = [(A * x**2 + B * x + Cc, x) for x in cand]
    return min(vals)

# ---------------- Part 3: positive controls ----------------
# (name, d, chi, S1x, S2x).  n_x = D.E_x, constant over the 32 nodes over a triple point.
controls = [
    ('alpha=0 (64 conics, genus 0; three (1,1,1) passages, n=4 at 3x32 nodes)', 1, Fr(128, 256), Fr(3*32*4, 256), Fr(3*32*16, 256)),
    ('a=b (32 curves of genus 5; one triple point, n=4)', 1, Fr(32*(2-10), 256), Fr(32*4, 256), Fr(32*16, 256)),
    ('a+b=sqrt3 (4 curves of genus 49; no triple point)', 1, Fr(4*(2-98), 256), 0, 0),
    ('Gamma_+ conic (32 curves of genus 5; no triple point)', 2, Fr(32*(2-10), 256), 0, 0),
    ('general leaf (1 curve of genus 2305; dual of a smooth cubic, no triple point)', 6, Fr(2-2*2305, 256), 0, 0),
]
out.append('Part 3: positive controls (min over alpha in [0,1] must be >= 0):')
for name, dd, c, s1, s2 in controls:
    mV = minval(F_V, {d: dd, chi: c, S1x: s1, S2x: s2})
    mT = minval(F_T, {d: dd, chi: c, S1x: s1, S2x: s2})
    out.append('   %-80s min F_V = %s at alpha=%s; min F_V~ = %s at alpha=%s' % (name, mV[0], mV[1], mT[0], mT[1]))
    ok &= mV[0] >= 0 and mT[0] >= 0
# mutation: drop the node penalty 3/2 alpha S1x from F_V -> does the conic control notice?
Fm = F_V - sp.Rational(3, 2) * al * S1x
mm = minval(Fm, {d: 1, chi: Fr(1, 2), S1x: Fr(3, 2), S2x: 6})
out.append('   mutation (node term dropped), conic control: min = %s at alpha = %s (negative = the term is needed)' % mm)

# ---------------- Part 4: genus 1, no node passages ----------------
out.append('Part 4: genus 1 (chi = 0), C disjoint from the exceptional curves (S1x = S2x = 0):')
for dd in range(1, 13):
    q = sp.expand(F_V.subs({d: dd, chi: 0, S1x: 0, S2x: 0}))
    roots = [r for r in sp.solve(q, al) if r.is_real]
    roots = sorted(roots, key=lambda r: float(r))
    at = q.subs(al, sp.Rational(3, 2 * dd))
    out.append('   d=%2d: F_V(alpha) = %s; negative for alpha in %s; F_V(3/(2d)) = %s'
               % (dd, q, '(%.4f, %.4f)' % (float(roots[0]), float(roots[1])) if len(roots) == 2 and roots[0] != roots[1] else 'none', at))
    ok &= (at < 0) == (dd >= 5)

# ---------------- Part 5: Miyaoka kill test ----------------
# single irreducible curve C of geometric genus g with delta nodes on a smooth surface with invariants K2, c2:
K2s, c2s, x, Csq, g = sp.symbols('K2 c2 x Csq g')
dlt = (Csq + x - (2 * g - 2)) / 2           # adjunction for a nodal curve
e_orb_bound = c2s - al * (2 - 2 * g) + al**2 * dlt
mine = sp.expand(3 * e_orb_bound - (K2s + 2 * al * x + al**2 * Csq))
miyaoka = sp.expand(al**2 / 2 * (Csq + 3 * x - 6 * g + 6) - 2 * al * (x - 3 * g + 3) + 3 * c2s - K2s)
out.append('Part 5: bookkeeping on a smooth surface, one nodal curve, equals Miyaoka Thm 1.3 (i): %s'
           % (sp.expand(mine - miyaoka) == 0))
ok &= sp.expand(mine - miyaoka) == 0

# ---------------- Part 6: triple-point data ----------------
out.append('Part 6: genus 1 with node passages; nu_P = n_P/4; S1 = sum nu_P, S2 = sum nu_P^2 (8 triple points);')
out.append('        in F: S1x = S1/2, S2x = 2 S2.  For each d: the largest S1 for which, with the adversarial S2 = S1^2/8,')
out.append('        no alpha in (0,1] makes F_V or F_V~ negative (so the inequalities alone give no contradiction).')
for dd in (5, 6, 8, 10, 15, 20, 30, 50, 100):
    worst = None
    # S1 ranges over [0, 3d] (each line carries sum <= d; 3*S1 <= 9d)
    steps = 120
    for k in range(steps + 1):
        s1 = Fr(3 * dd * k, steps)
        s2 = s1 * s1 / 8
        mV = minval(F_V, {d: dd, chi: 0, S1x: s1 / 2, S2x: 2 * s2})
        mT = minval(F_T, {d: dd, chi: 0, S1x: s1 / 2, S2x: 2 * s2})
        if mV[0] >= 0 and mT[0] >= 0:
            worst = s1
    out.append('   d=%3d: survivors up to S1 = %s (S1/d = %s)' % (dd, worst, None if worst is None else float(worst / dd)))
out.append('OK' if ok else 'FAILED')
print('\n'.join(out))
