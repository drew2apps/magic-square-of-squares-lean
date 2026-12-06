"""Written by an AI model, not read by a person.

CK2_algebra.py (hostile review of Theorem M2-U, item 1): the identities of step (1) of the proof, re-derived with
sympy from the definitions in G1_FULL_SYSTEM.md ("The system") and in the docstring of experiments/census/ea_dm/ea_dm.py.
Imports nothing from the repository.  Run from the repository root (a few seconds):

    python3 -I experiments/research-pairing/moonshot_m2_check/CK2_algebra.py

Checked as polynomial identities in Z[m, n, t] (or Z[r, s, t] after substituting a type):
 A1  phi1 = (c t^2, 2 c y), phi2 = (c/t^2, 2 c y/t^3) land on E_a: Y^2 = (X + c)(X + 2Sm^4)(X + 2Sn^4) when
     y^2 = F0 F8 F4, and X(phi1) X(phi2) = c^2.
 A2  with e1 = -c, e2 = -2Sm^4, e3 = -2Sn^4:
       X(phi1) - e1 = 4 m^2 n^2 F4,       X(phi1) - e2 = 2 S m^2 F0,        X(phi1) - e3 = 2 S n^2 F8,
       t^2 (X(phi2) - e1) = 4 m^2 n^2 F4, t^2 (X(phi2) - e2) = 2 S m^2 F8,  t^2 (X(phi2) - e3) = 2 S n^2 F0.
     So when F0, F8, F4 are non-zero rational squares the class of phi1(t) and of phi2(t) in (Q*/Q*^2)^3 is
     (1, 2S, 2S): (1, 2, 2) when S = k^2 and (1, 1, 1) when S = 2 k^2.
 A3  square type (m, n) = (r^2 - s^2, 2rs): S = k^2, k = r^2 + s^2; G = (c, 2 c k^3) is on E_a (= phi1(1)) and
     X(G) - e1 = (2kmn)^2, X(G) - e2 = 2 (k^2 m)^2, X(G) - e3 = 2 (k^2 n)^2: class (1, 2, 2).
 A4  twice-square type (m, n) = (r^2 + 2rs - s^2, r^2 - 2rs - s^2): S = 2k^2; -e_i = s_i^2 with
     (s1, s2, s3) = (2kmn, 2km^2, 2kn^2); R = (s1 s2 + s1 s3 + s2 s3, (s1 + s2)(s1 + s3)(s2 + s3)) is on E_a and
     2R = (0, +-s1 s2 s3) = +-Gd, Gd = (0, 2 c m n k) (so Gd = 2R at EVERY ratio of the type, with R rational).
 A5  the 2-torsion point (e_i, 0) is a double in E_a(Q) only if e_i - e_j and e_i - e_k are both squares;
       e1 - e2 = 2 S m^2 (m^2 - n^2), e1 - e3 = -2 S n^2 (m^2 - n^2), e2 - e3 = -2 S^2 (m^2 - n^2)
     (identities checked here).  By hand: e1 never (the two differences have opposite signs); e2 needs
     2S(n^2 - m^2) and 2(n^2 - m^2) squares, e3 the same with m, n exchanged; hence S and 2|m^2 - n^2| squares; on
     the twice-square type S is not a square; on the square type m^2 - n^2 is odd, so 2|m^2 - n^2| is not a
     square.  So E_a(Q) has NO point of order 4 at any exceptional ratio (proved here, by this argument);
     points of order 3 are not excluded by an argument, only by computation (CK2_table.py).
 A6  the discriminant of the model: 2^10 S^8 m^4 n^4 (m^2 - n^2)^6 (cross-check of section 11's formula); the
     scaling (m, n) -> (L m, L n) acts by X -> L^6 X, Y -> L^9 Y and c -> L^6 c, so "X X' = c^2" and the points
     G, Gd are compatible with clearing the denominator s of T = r/s.
 A7  numeric instances with Fractions: at (m, n) = (3, 4), t = 1 and at (7, 1), t = 0 the classes are as stated.
Last line "# matches" if all identities hold.
"""
import sympy as sp

m, n, t, r, s, L = sp.symbols('m n t r s L')
S = m ** 2 + n ** 2
c = 2 * S * m ** 2 * n ** 2
F0 = m ** 2 + n ** 2 * t ** 2; F8 = n ** 2 + m ** 2 * t ** 2; F4 = S * (t ** 2 + 1) / 2
e1, e2, e3 = -c, -2 * S * m ** 4, -2 * S * n ** 4
cub = lambda X: (X - e1) * (X - e2) * (X - e3)
Z = lambda expr: sp.expand(sp.cancel(sp.together(expr))) == 0
res = []

# A1 (y^2 = F0 F8 F4)
res.append(('A1 phi1 on E_a', Z(cub(c * t ** 2) - (2 * c) ** 2 * F0 * F8 * F4)))
res.append(('A1 phi2 on E_a', Z(cub(c / t ** 2) - (2 * c) ** 2 * F0 * F8 * F4 / t ** 6)))
# A2
X1 = c * t ** 2; X2 = c / t ** 2
res.append(('A2 phi1 e1', Z(X1 - e1 - 4 * m ** 2 * n ** 2 * F4)))
res.append(('A2 phi1 e2', Z(X1 - e2 - 2 * S * m ** 2 * F0)))
res.append(('A2 phi1 e3', Z(X1 - e3 - 2 * S * n ** 2 * F8)))
res.append(('A2 phi2 e1', Z(t ** 2 * (X2 - e1) - 4 * m ** 2 * n ** 2 * F4)))
res.append(('A2 phi2 e2', Z(t ** 2 * (X2 - e2) - 2 * S * m ** 2 * F8)))
res.append(('A2 phi2 e3', Z(t ** 2 * (X2 - e3) - 2 * S * n ** 2 * F0)))
# A3
k = r ** 2 + s ** 2
sq = {m: r ** 2 - s ** 2, n: 2 * r * s}
res.append(('A3 S = k^2', Z(S.subs(sq) - k ** 2)))
res.append(('A3 G on E_a', Z((cub(c) - (2 * c * k ** 3) ** 2).subs(sq))))
res.append(('A3 G e1', Z((c - e1 - (2 * k * m * n) ** 2).subs(sq))))
res.append(('A3 G e2', Z((c - e2 - 2 * (k ** 2 * m) ** 2).subs(sq))))
res.append(('A3 G e3', Z((c - e3 - 2 * (k ** 2 * n) ** 2).subs(sq))))
# A4
tw = {m: r ** 2 + 2 * r * s - s ** 2, n: r ** 2 - 2 * r * s - s ** 2}
res.append(('A4 S = 2k^2', Z(S.subs(tw) - 2 * k ** 2)))
s1, s2, s3 = 2 * k * m * n, 2 * k * m ** 2, 2 * k * n ** 2
res.append(('A4 -e_i = s_i^2', all(Z((-ee - ss ** 2).subs(tw)) for ee, ss in ((e1, s1), (e2, s2), (e3, s3)))))
res.append(('A4 Gd on E_a', Z((cub(0) - (2 * c * m * n * k) ** 2).subs(tw))))
a, b, d = sp.symbols('a b d')                      # generic: Y^2 = (X + a^2)(X + b^2)(X + d^2)
xr = a * b + a * d + b * d; yr = (a + b) * (a + d) * (b + d)
f = lambda X: (X + a ** 2) * (X + b ** 2) * (X + d ** 2)
res.append(('A4 R on the curve (generic s_i)', Z(f(xr) - yr ** 2)))
lam = sp.diff(f(sp.Symbol('X')), sp.Symbol('X')).subs(sp.Symbol('X'), xr) / (2 * yr)
x2 = lam ** 2 - (a ** 2 + b ** 2 + d ** 2) - 2 * xr
y2 = lam * (xr - x2) - yr
res.append(('A4 2R = (0, -+ s1 s2 s3) (generic s_i)', Z(x2) and (Z(y2 - a * b * d) or Z(y2 + a * b * d))))
res.append(('A4 s1 s2 s3 = 2 c m n k', Z((s1 * s2 * s3 - 2 * c * m * n * k).subs(tw))))
# A5
res.append(('A5 differences', Z(e1 - e2 - 2 * S * m ** 2 * (m ** 2 - n ** 2)) and Z(e1 - e3 + 2 * S * n ** 2 * (m ** 2 - n ** 2)) and Z(e2 - e3 + 2 * S ** 2 * (m ** 2 - n ** 2))))
res.append(('A5 m^2 - n^2 odd on the square type (r, s of opposite parity): (r^2 - s^2)^2 - (2rs)^2 = (r^2-s^2)^2 mod 4',
            Z(((m ** 2 - n ** 2).subs(sq)) - ((r ** 2 - s ** 2) ** 2 - 4 * r ** 2 * s ** 2))))
# A6
a2 = -(e1 + e2 + e3); a4 = e1 * e2 + e1 * e3 + e2 * e3; a6 = -e1 * e2 * e3
disc = 16 * ((e1 - e2) * (e1 - e3) * (e2 - e3)) ** 2
res.append(('A6 discriminant', Z(disc - 2 ** 10 * S ** 8 * m ** 4 * n ** 4 * (m ** 2 - n ** 2) ** 6)))
sc = {m: L * m, n: L * n}
res.append(('A6 scaling', Z(c.subs(sc, simultaneous=True) - L ** 6 * c) and all(Z(ee.subs(sc, simultaneous=True) - L ** 6 * ee) for ee in (e1, e2, e3))))
# A7
from fractions import Fraction as Fr
from math import isqrt


def cls(q):
    q = Fr(q); x = q.numerator * q.denominator; out = 1; p = 2
    assert x > 0
    while p * p <= x:
        e = 0
        while x % p == 0:
            x //= p; e += 1
        if e & 1: out *= p
        p += 1
    return out * x


def classes(mm, nn, tt):
    SS = mm * mm + nn * nn; cc = 2 * SS * mm * mm * nn * nn
    X = cc * tt * tt
    return (cls(X + cc), cls(X + 2 * SS * mm ** 4), cls(X + 2 * SS * nn ** 4))


res.append(('A7 (3,4), t = 1: class (1, 2, 2)', classes(3, 4, Fr(1)) == (1, 2, 2)))
res.append(('A7 (7,1), t = 0: class (1, 1, 1)', classes(7, 1, Fr(0)) == (1, 1, 1)))
res.append(('A7 (7,1), t = 1 (F4 = S = 50 not a square): class (1, 1, 1) fails', classes(7, 1, Fr(1)) != (1, 1, 1)))
for name, v in res:
    print('%-70s %s' % (name, 'holds' if v else 'FAILS'))
print('# matches' if all(v for _, v in res) else '# DIFFERS')
