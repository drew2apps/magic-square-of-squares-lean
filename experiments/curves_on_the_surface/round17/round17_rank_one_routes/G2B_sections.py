"""Written by an AI model, not read by a person.

G2B_sections.py: the exact computations over Q(T) behind the statements G2B-V, G2B-W, G2B-B, G2B-D.
Run from the repository root:

    python3 -I experiments/research-pairing/round17_rank_one_routes/G2B_sections.py > .../G2B_sections.txt

Part A (sympy; identities in Z[m, n, t] or Q(m, n, t)): the maps, the relations between X(phi_1) and X(phi_2), the
2-descent classes at a solution, the sections.
Part B (PARI over Q(T), T = r/s; square type (m, n, k) = (T^2 - 1, 2T, T^2 + 1); twice-square type
(m, n, k) = (T^2 + 2T - 1, T^2 - 2T - 1, T^2 + 1)): for each pair of the finite list of a route, the polynomial
condition in T and its rational roots (nfroots), as M2c_uniform.py does for E_a:
   W :  (b, b') in {(2, 1), (1, 2)}, four equations each (the torsion terms):
            m^2 X_{2b} = n^2 X_{2b'},   X_{2b} X_{2b'} = m^4,   X_{2b} X_{2b'} = n^4   (X_j = X(j G_W))
   B+:  b > b' >= 1, b^2 - b'^2 < 20 (13 pairs):  X(b Q0) X(b' Q0) = (n^2 k^4)^2;   B-: the same with m <-> n
   D :  a > a' >= 1, a^2 - a'^2 < 20 (13 pairs):  X(a G) + X(a' G) = A
   V :  nothing to compute (the list is empty for K < 16).
A rational root T0 that is not a bad fibre (m n (m^2 - n^2) k = 0) is printed with what it means.
Needs sympy and cypari2.  Deterministic.  About 1 minute.
"""
print('Written by an AI model, not read by a person.')
import sys
from pathlib import Path
import sympy as sp
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import G2B_lib as G  # noqa: E402
import G2B_routes as RT  # noqa: E402
pari = G.pari
ok = True

# ------------------------------------------------------------------------------------------------ part A
m, n, t, k = sp.symbols('m n t k')
S = m ** 2 + n ** 2
F0 = m ** 2 + n ** 2 * t ** 2; F8 = n ** 2 + m ** 2 * t ** 2; F4 = 2 * S * (t ** 2 + 1)
L = (m + n) ** 2 * (t - 1) ** 2 + (m - n) ** 2 * (t + 1) ** 2; U = L.subs(t, -t)
z = lambda e: sp.expand(e) == 0
chk = []
# V on the model Y^2 = X (X + 2 S m^2)(X + 2 S n^2)  (any ratio), and its two small models
cubV = lambda X: X * (X + 2 * S * m ** 2) * (X + 2 * S * n ** 2)
chk.append(('V: cubic(2 S n^2 t^2) = (2 S n^2 t)^2 F0 F4', z(cubV(2 * S * n ** 2 * t ** 2) - (2 * S * n ** 2 * t) ** 2 * F0 * F4)))
chk.append(('V: cubic(2 S m^2 t^2) = (2 S m^2 t)^2 F8 F4', z(cubV(2 * S * m ** 2 * t ** 2) - (2 * S * m ** 2 * t) ** 2 * F8 * F4)))
chk.append(('V: X(phi_1) - e = (2S n^2 t^2, 2S F0, n^2 F4)', z(2 * S * n ** 2 * t ** 2 + 2 * S * m ** 2 - 2 * S * F0) and z(2 * S * n ** 2 * t ** 2 + 2 * S * n ** 2 - n ** 2 * F4)))
chk.append(('V: X(phi_2) - e = (2S m^2 t^2, m^2 F4, 2S F8)', z(2 * S * m ** 2 * t ** 2 + 2 * S * m ** 2 - m ** 2 * F4) and z(2 * S * m ** 2 * t ** 2 + 2 * S * n ** 2 - 2 * S * F8)))
chk.append(('V, S = k^2: (2 n^2, 4 n^2 k) on Y^2 = X (X + 2 m^2)(X + 2 n^2)', z((2 * n ** 2 * (2 * n ** 2 + 2 * m ** 2) * 4 * n ** 2 - (4 * n ** 2 * k) ** 2).subs(m ** 2, k ** 2 - n ** 2))))
chk.append(('W, S = 2 k^2: (-k^2, k (m^2 - n^2)/2) on Y^2 = X (X + m^2)(X + n^2)', z(sp.expand((-k ** 2) * (m ** 2 - k ** 2) * (n ** 2 - k ** 2) - (k * (m ** 2 - n ** 2) / 2) ** 2).subs(k ** 2, S / 2))))
chk.append(('W: the point (m n, m n (m + n)) (order 4, any m, n)', z(m * n * (m * n + m ** 2) * (m * n + n ** 2) - (m * n * (m + n)) ** 2)))
# B: y^2 = F0 LU (x), x = t^2, and the second map from y^2 = F8 LU
LUt = sp.expand(L * U)
x = sp.symbols('x')
LUx = 4 * (S ** 2 * x ** 2 + (2 * S ** 2 - 16 * m ** 2 * n ** 2) * x + S ** 2)
chk.append(('L U = LU(t^2)', z(LUt - LUx.subs(x, t ** 2))))
cubB = lambda X: (X + m ** 2 * S ** 2) * (X ** 2 + (2 * S ** 2 - 16 * m ** 2 * n ** 2) * n ** 2 * X + S ** 4 * n ** 4)
chk.append(('B: cubic(n^2 S^2 t^2) = (S^2 n^2 / 2)^2 F0 L U', z(cubB(n ** 2 * S ** 2 * t ** 2) - (S ** 2 * n ** 2) ** 2 * F0 * LUt / 4)))
chk.append(('B: t^6 cubic(n^2 S^2 / t^2) = (S^2 n^2 / 2)^2 F8 L U', z(sp.expand(t ** 6 * cubB(n ** 2 * S ** 2 / t ** 2)) - (S ** 2 * n ** 2) ** 2 * F8 * LUt / 4)))
chk.append(('B: X(phi_1) - e = S^2 F0,  t^2 (X(phi_2) - e) = S^2 F8', z(n ** 2 * S ** 2 * t ** 2 + m ** 2 * S ** 2 - S ** 2 * F0) and z(n ** 2 * S ** 2 + m ** 2 * S ** 2 * t ** 2 - S ** 2 * F8)))
# D: q(x) = F0 F4 LU (x); q(1/x) x^4 = F8 F4 LU (x); X = A/(x + 1)
F0x = m ** 2 + n ** 2 * x; F8x = n ** 2 + m ** 2 * x; F4x = 2 * S * (x + 1)
q = F0x * F4x * LUx
chk.append(('D: x^4 q(1/x) = F8 F4 LU (x)', z(sp.expand(x ** 4 * q.subs(x, 1 / x)) - sp.expand(F8x * F4x * LUx))))
A_ = sp.symbols('A')
e1 = A_ * n ** 2 / (n ** 2 - m ** 2)
chk.append(('D: X_1 - e1 = A F0 / ((t^2 + 1)(m^2 - n^2)),  X_2 - e1 = A F8 / ((t^2 + 1)(m^2 - n^2)),  X_1 + X_2 = A',
            sp.simplify(A_ / (t ** 2 + 1) - e1 - A_ * F0 / ((t ** 2 + 1) * (m ** 2 - n ** 2))) == 0 and
            sp.simplify(A_ * t ** 2 / (t ** 2 + 1) - e1 - A_ * F8 / ((t ** 2 + 1) * (m ** 2 - n ** 2))) == 0 and
            sp.simplify(A_ / (t ** 2 + 1) + A_ / (1 / t ** 2 + 1) - A_) == 0))
chk.append(('D: LU(-m^2/n^2) n^4 / 4 = S^2 (m^2 - n^2)^2 + 16 m^4 n^4   (the class of alpha(T1))',
            z(sp.expand(LUx.subs(x, -m ** 2 / n ** 2) * n ** 4 / 4) - (S ** 2 * (m ** 2 - n ** 2) ** 2 + 16 * m ** 4 * n ** 4))))
for nm, v in chk:
    print('A  %-110s %s' % (nm, v)); ok = ok and bool(v)
sys.stdout.flush()

# ------------------------------------------------------------------------------------------------ part B
T = pari('T')


def deg(f):
    if f == 0:
        return -1
    return int(pari.poldegree(f, T)) if f.type() == 't_POL' else 0


def roots_report(label, F, bad):
    global ok
    F = pari.numerator(F)
    if F == 0:
        ok = False
        print('B  %s: IDENTITY' % label); return
    F = F / pari.content(F)
    rts = [rr for rr in pari.nfroots(None, F)]
    good = [str(rr) for rr in rts if pari.subst(bad, T, rr) != 0]
    print('B  %s: not zero, degree %d, rational roots %s; outside the bad fibres: %s' % (label, deg(F), [str(rr) for rr in rts], good if good else 'none'))
    if good:
        ok = False
    sys.stdout.flush()


kk = T ** 2 + 1
# W ------------------------------------------------------------------------------------------------------
mm, nn = T ** 2 + 2 * T - 1, T ** 2 - 2 * T - 1
bad = mm * nn * (mm ** 2 - nn ** 2) * kk
E = pari.ellinit([0, mm ** 2 + nn ** 2, 0, mm ** 2 * nn ** 2, 0])
Gw = [-kk ** 2, kk * (mm ** 2 - nn ** 2) / 2]
assert pari.ellisoncurve(E, Gw)
X2 = pari.ellmul(E, Gw, 2)[0]; X4 = pari.ellmul(E, Gw, 4)[0]
print('B  W: degrees of X(2G), X(4G) (numerator, denominator): %s' % [(deg(pari.numerator(v)), deg(pari.denominator(v))) for v in (X2, X4)])
roots_report('W (b, b\') = (2, 1), eps = eps\'      : m^2 X4 - n^2 X2', mm ** 2 * X4 - nn ** 2 * X2, bad)
roots_report('W (b, b\') = (1, 2), eps = eps\'      : m^2 X2 - n^2 X4', mm ** 2 * X2 - nn ** 2 * X4, bad)
roots_report('W {b, b\'} = {1, 2}, eps != eps\'     : X2 X4 - m^4', X2 * X4 - mm ** 4, bad)
roots_report('W {b, b\'} = {1, 2}, eps != eps\'     : X2 X4 - n^4', X2 * X4 - nn ** 4, bad)
# B+, B- ---------------------------------------------------------------------------------------------------
for name, (m_, n_) in (('B+', (mm, nn)), ('B-', (nn, mm))):
    e = kk ** 4 * m_ ** 2; a = 2 * n_ ** 2 * (kk ** 4 - 2 * m_ ** 2 * n_ ** 2); b = kk ** 8 * n_ ** 4
    E = pari.ellinit([0, e + a, 0, e * a + b, e * b])
    Q0 = [0 * T, kk ** 6 * m_ * n_ ** 2]
    assert pari.ellisoncurve(E, Q0)
    c = n_ ** 2 * kk ** 4
    lst = RT.pair_list('any', 19.999)
    need = sorted({v for pr in lst for v in pr})
    X = {v: pari.ellmul(E, Q0, v)[0] for v in need}
    print('B  %s: list %s; degrees of X(b Q0): %s' % (name, lst, {v: (deg(pari.numerator(X[v])), deg(pari.denominator(X[v]))) for v in need}))
    for (b1, b2) in lst:
        roots_report('%s (%d, %d): X_b X_b\' - c^2' % (name, b1, b2), X[b1] * X[b2] - c * c, bad)
# D --------------------------------------------------------------------------------------------------------
mm, nn = T ** 2 - 1, 2 * T
bad = mm * nn * (mm ** 2 - nn ** 2) * kk
SS = mm ** 2 + nn ** 2
xx = pari('x'); hh = pari('h')
qq = 2 * (nn ** 2 * xx + mm ** 2) * (xx + 1) * (SS ** 2 * xx ** 2 + (2 * SS ** 2 - 16 * mm ** 2 * nn ** 2) * xx + SS ** 2)
P = pari.subst(qq, xx, -1 + hh)
c = [pari.polcoef(P, i, hh) for i in range(5)]
assert c[0] == 0
A = c[1]
E = pari.ellinit([0, c[2], 0, c[1] * c[3], c[1] ** 2 * c[4]])
Gd = [A / 2, A * 4 * kk * (mm ** 2 - nn ** 2) / 4]
assert pari.ellisoncurve(E, Gd)
lst = RT.pair_list('any', 19.999)
need = sorted({v for pr in lst for v in pr})
X = {v: pari.ellmul(E, Gd, v)[0] for v in need}
print('B  D: list %s; degrees of X(a G): %s' % (lst, {v: (deg(pari.numerator(X[v])), deg(pari.denominator(X[v]))) for v in need}))
for (a1, a2) in lst:
    roots_report('D (%d, %d): X_a + X_a\' - A' % (a1, a2), X[a1] + X[a2] - A, bad)
print('# matches' if ok else '# DIFFERS')
