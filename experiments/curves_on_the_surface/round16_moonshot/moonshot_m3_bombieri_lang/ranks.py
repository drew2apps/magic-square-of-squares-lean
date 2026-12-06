"""Written by an AI model, not read by a person.

M3: the rational points of the curves of genus 1 known on X5 (none is known on X_exc).

The sixteen curves over the fibres x = +-i, t = +-i (centre F4 = 0) are, over Q(i), copies of
    C:  y1^2 = t^2 - 1,  y2^2 = t      (on x = i:  F0 = t^2 - 1,  F8 = -(t^2 - 1),  L = (2 - 2i)^2 t,  U = -L),
i.e. y1^2 = s^4 - 1 with t = s^2 (xexc_curves/XEXC_CURVES.md, section 2; Auel-Singer, Propositions 3.3-3.5 as
reported there).  This script
  1. checks the restriction of the forms to x = i with sympy;
  2. computes with PARI the Jacobian E: y^2 = x^3 + 4x of y^2 = s^4 - 1, its 2-isogenous curve y^2 = x^3 - x, the
     ranks over Q (ellrank), the twist by -1 (the same curves), hence rank E(Q(i)) = rank E(Q) + rank E^(-1)(Q);
  3. computes the torsion of E over Q(i) (elltors over the number field) and lists the points of C over Q(i) with
     s in {0, oo, +-1, +-i}: their number equals the order of the torsion group, so they are all the points of C
     over Q(i) when the rank is 0; all of them have t = s^2 in {0, oo, 1, -1} (degenerate fibres).
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m3_bombieri_lang/ranks.py
Needs cypari2 and sympy (not Sage).  A few seconds.  Prints no generators.
"""
import cypari2
import sympy as sp

pari = cypari2.Pari()
pari.setrand(1)
ok = True
out = []

# 1. the forms on x = i  (m = i, n = 1, u = t, v = 1)
t = sp.symbols('t')
m, n, u, v = sp.I, 1, t, 1
F0 = sp.expand((m * v)**2 + (n * u)**2)
F8 = sp.expand((n * v)**2 + (m * u)**2)
L = sp.expand(((m + n) * (u - v))**2 + ((m - n) * (u + v))**2)
U = sp.expand(((m - n) * (u - v))**2 + ((m + n) * (u + v))**2)
F4 = sp.expand(2 * (m**2 + n**2) * (u**2 + v**2))
chk = (F0 == t**2 - 1 and F8 == 1 - t**2 and sp.expand(L - (2 - 2 * sp.I)**2 * t) == 0 and sp.expand(U + L) == 0
       and F4 == 0)
out.append('on x = i: F0 = t^2 - 1, F8 = -F0, L = (2 - 2i)^2 t, U = -L, F4 = 0: %s' % chk)
ok &= chk

# 2. ranks over Q
res = {}
for nm, co in (('y^2 = x^3 + 4x', [0, 0, 0, 4, 0]), ('y^2 = x^3 - x', [0, 0, 0, -1, 0])):
    E = pari.ellinit(co)
    r = pari.ellrank(E)
    lo, hi = int(r[0]), int(r[1])
    tw = pari.ellinit([0, 0, 0, co[3] * (-1)**2, 0])      # twist of y^2 = x^3 + a x by d is y^2 = x^3 + a d^2 x
    same = (co[3] * (-1)**2 == co[3])
    rt = pari.ellrank(tw)
    tors = [int(c) for c in pari.elltors(E)[1]]
    out.append('%s: conductor %d, j = %s, rank bounds over Q [%d, %d], torsion over Q %s; twist by -1: rank bounds '
               '[%d, %d], isomorphic to the curve itself over Q: %s'
               % (nm, int(pari.ellglobalred(E)[0]), E.j(), lo, hi, tors, int(rt[0]), int(rt[1]), same))
    ok &= (lo == hi == 0 and int(rt[0]) == int(rt[1]) == 0)
    res[nm] = co
out.append('hence rank over Q(i) = rank over Q + rank of the twist by -1 over Q = 0 for both curves')

# 3. torsion over Q(i) and the points of C
K = pari.nfinit('w^2 + 1')
EK = pari.ellinit([0, 0, 0, 4, 0], K)
tK = pari.elltors(EK)
order = int(tK[0])
out.append('E: y^2 = x^3 + 4x over Q(i): torsion order %d, structure %s' % (order, [int(c) for c in tK[1]]))
# invariants of the quartic s^4 - 1:  I = 12 a e, J = 0;  Jacobian Y^2 = X^3 - 27 I X - 27 J
Iq = 12 * 1 * (-1)
jac = [0, 0, 0, -27 * Iq, 0]
iso = (pari.ellinit(jac).j() == pari.ellinit([0, 0, 0, 4, 0]).j() and -27 * Iq == 4 * 3**4)
out.append('Jacobian of y^2 = s^4 - 1 is Y^2 = X^3 + 324 X = (x^3 + 4x) scaled by 3: %s' % iso)
ok &= iso
# points of C over Q(i): (s, y1) with y1^2 = s^4 - 1
ii = sp.I
pts = []
for s in (1, -1, ii, -ii):
    pts.append((s, 0))
for y in (ii, -ii):
    pts.append((0, y))
pts += [('oo', '+'), ('oo', '-')]                      # y1/s^2 -> +-1
for s, y in pts[:6]:
    ok &= (sp.expand(y**2 - (s**4 - 1)) == 0)
tvals = sorted({str(sp.expand(s**2)) if s != 'oo' else 'oo' for s, _ in pts})
out.append('points of y1^2 = s^4 - 1 over Q(i) with s in {0, oo, +-1, +-i}: %d; values of t = s^2 at them: %s'
           % (len(pts), tvals))
ok &= (len(pts) == order == 8 and tvals == ['-1', '0', '1', 'oo'])
out.append('number of points found = order of the torsion group: %s  (so, the rank being 0, these are all the '
           'points over Q(i); all lie on the fibres t in {0, oo, 1, -1})' % (len(pts) == order))
print('\n'.join(out))
print('# matches' if ok else '# DIFFERS')
