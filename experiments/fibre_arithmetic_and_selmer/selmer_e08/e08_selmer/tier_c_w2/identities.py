# Written by an AI model (Claude), 4 Dec 2026; not read by a person.
# Exact polynomial identities used in root_numbers/PROOF.md, Step 1 (models) and Step 3 (the
# 2-adic model). Python standard library only: a small multivariate polynomial class over Q.
# Each identity is checked as an identity of polynomials (all coefficients compared exactly).
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from fractions import Fraction

VARS = ["m", "n", "s", "t", "x", "y", "u", "v", "al", "be", "X", "Y"]
NV = len(VARS)


class P:
    def __init__(self, d=None):
        self.d = {k: Fraction(c) for k, c in (d or {}).items() if c != 0}

    @staticmethod
    def var(name):
        e = [0] * NV
        e[VARS.index(name)] = 1
        return P({tuple(e): 1})

    @staticmethod
    def const(c):
        return P({tuple([0] * NV): c}) if c != 0 else P()

    def _c(o):
        return o if isinstance(o, P) else P.const(o)

    def __add__(a, b):
        b = P._c(b)
        d = dict(a.d)
        for k, c in b.d.items():
            d[k] = d.get(k, 0) + c
        return P(d)

    __radd__ = __add__

    def __neg__(a):
        return P({k: -c for k, c in a.d.items()})

    def __sub__(a, b):
        return a + (-P._c(b))

    def __rsub__(a, b):
        return P._c(b) - a

    def __mul__(a, b):
        b = P._c(b)
        d = {}
        for k1, c1 in a.d.items():
            for k2, c2 in b.d.items():
                k = tuple(i + j for i, j in zip(k1, k2))
                d[k] = d.get(k, 0) + c1 * c2
        return P(d)

    __rmul__ = __mul__

    def __pow__(a, k):
        r = P.const(1)
        for _ in range(k):
            r = r * a
        return r

    def is_zero(a):
        return not a.d

    def subs(a, name, q):
        """Substitute the polynomial q for the variable name."""
        i = VARS.index(name)
        q = P._c(q)
        out = P()
        cache = {0: P.const(1)}
        for k, c in a.d.items():
            e = k[i]
            if e not in cache:
                cache[e] = q ** e
            rest = list(k)
            rest[i] = 0
            out = out + P({tuple(rest): c}) * cache[e]
        return out


m, n, s, t, x, y, u, v, al, be, X, Y = (P.var(z) for z in VARS)
a = m ** 2 - n ** 2
b = m ** 2 + n ** 2
c = 2 * m * n
A, B = a ** 2, b ** 2


def check(label, expr):
    ok = expr.is_zero()
    print(f"{label}: {'identity holds' if ok else 'FAILS'}")
    return ok


def c4c6(a1, a2, a3, a4, a6):
    b2 = a1 * a1 + 4 * a2
    b4 = 2 * a4 + a1 * a3
    b6 = a3 * a3 + 4 * a6
    c4 = b2 * b2 - 24 * b4
    c6 = -(b2 ** 3) + 36 * b2 * b4 - 216 * b6
    return c4, c6


def quartic_IJ(q4, q3, q2, q1, q0):
    I = 12 * q4 * q0 - 3 * q3 * q1 + q2 * q2
    J = 72 * q4 * q2 * q0 + 9 * q3 * q2 * q1 - 27 * q4 * q1 * q1 - 27 * q0 * q3 * q3 - 2 * q2 ** 3
    return I, J


def main():
    print("# Written by an AI model (Claude), 4 Dec 2026; not read by a person. Output of identities.py.")
    ok = True
    # (S0) b^2 - a^2 = c^2
    ok &= check("(S0) b^2 - a^2 = (2mn)^2", B - A - c * c)
    # (S1) E_08 = Jac(y^2 = F0 F8), F0 = m^2 + n^2 t^2, F8 = n^2 + m^2 t^2.
    # Quartic q4 t^4 + q2 t^2 + q0 with q4 = q0 = m^2 n^2, q2 = m^4 + n^4.
    f = (m ** 2 + n ** 2 * t ** 2) * (n ** 2 + m ** 2 * t ** 2)
    q4, q2, q0 = m ** 2 * n ** 2, m ** 4 + n ** 4, m ** 2 * n ** 2
    ok &= check("(S1a) F0*F8 = q4 t^4 + q2 t^2 + q0", f - (q4 * t ** 4 + q2 * t ** 2 + q0))
    I, J = quartic_IJ(q4, P(), q2, P(), q0)
    # Jacobian model y^2 = x^3 - 27 I x - 27 J: c4 = 1296 I, c6 = 23328 J
    c4J, c6J = c4c6(P(), P(), P(), -27 * I, -27 * J)
    c4L, c6L = c4c6(P(), -(A + B), P(), A * B, P())
    ok &= check("(S1b) c4(Jac) = 3^4 c4(L)", c4J - 81 * c4L)
    ok &= check("(S1c) c6(Jac) = 3^6 c6(L)", c6J - 729 * c6L)
    # (S2) E_LU: t = (1+s)/(1-s) turns F_L F_U into 16 F0 F8 at (m-n, m+n) over (1-s)^4.
    FL = (m + n) ** 2 * (t - 1) ** 2 + (m - n) ** 2 * (t + 1) ** 2
    FU = (m - n) ** 2 * (t - 1) ** 2 + (m + n) ** 2 * (t + 1) ** 2
    # homogenise: t = T/W with T = 1 + s, W = 1 - s; FL, FU are quadratic in t
    def hom2(F):
        # F(t) quadratic: W^2 F(T/W)
        c0 = F.subs("t", 0)
        c1p = F.subs("t", 1)
        c1m = F.subs("t", -1)
        k2 = (c1p + c1m) * Fraction(1, 2) - c0
        k1 = (c1p - c1m) * Fraction(1, 2)
        T, W = 1 + s, 1 - s
        return k2 * T * T + k1 * T * W + c0 * W * W, (k2, k1, c0)
    hL, kL = hom2(FL)
    hU, kU = hom2(FU)
    ok &= check("(S2a) F_L has degree 2 in t (coefficient recovery)", kL[0] * t * t + kL[1] * t + kL[2] - FL)
    ok &= check("(S2b) F_U has degree 2 in t (coefficient recovery)", kU[0] * t * t + kU[1] * t + kU[2] - FU)
    mp, np_ = m - n, m + n
    F0p = mp ** 2 + np_ ** 2 * s ** 2
    F8p = np_ ** 2 + mp ** 2 * s ** 2
    ok &= check("(S2c) (1-s)^4 F_L F_U (t=(1+s)/(1-s)) = 16 F0 F8 (m-n, m+n; s)", hL * hU - 16 * F0p * F8p)
    # (S2d) L(m-n, m+n) : y^2 = x (x - a'^2)(x - b'^2), a' = -4mn, b' = 2b
    ap, bp = mp ** 2 - np_ ** 2, mp ** 2 + np_ ** 2
    ok &= check("(S2d) a' = -4mn", ap + 4 * m * n)
    ok &= check("(S2e) b' = 2b", bp - 2 * b)
    # (S2f) x = 4(b^2 - u), y = 8v in y^2 = x(x - a'^2)(x - b'^2) gives -v^2 = u(u - a^2)(u - b^2) (times 64)
    lhs = (8 * v) ** 2 - (4 * (B - u)) * (4 * (B - u) - ap ** 2) * (4 * (B - u) - bp ** 2)
    ok &= check("(S2f) L(m-n,m+n) -> L(m,n)^(-1): 64 (v^2 + u(u-a^2)(u-b^2)) = 0", lhs - 64 * (v ** 2 + u * (u - A) * (u - B)))
    # (S3) E' : y^2 = g(X), g = (m^2 + n^2 X)(n^2 + m^2 X) * 2b (X + 1); with k = 2 b m^2 n^2,
    # X = x/k - 1, y = Y/k gives Y^2 = x (x + 2ab m^2)(x - 2ab n^2) = D^(2ab).
    k = 2 * b * m ** 2 * n ** 2
    # clear denominators: multiply g(x/k - 1) by k^3 and compare with k * x(x+2abm^2)(x-2abn^2)
    G = (m ** 2 * k + n ** 2 * (x - k)) * (n ** 2 * k + m ** 2 * (x - k)) * 2 * b * x   # = k^3 g(x/k - 1)
    D2 = x * (x + 2 * a * b * m ** 2) * (x - 2 * a * b * n ** 2)
    ok &= check("(S3) k^3 g(x/k - 1) = k * x(x + 2ab m^2)(x - 2ab n^2), k = 2b m^2 n^2", G - k * D2)
    # (S4) Frey-curve model (F1): x = 4X, y = 8Y + 4X in y^2 = x(x - al)(x + be) gives
    # 64 (Y^2 + XY - X^3 - ((be - al - 1)/4) X^2 + (al be / 16) X)
    lhs = (8 * Y + 4 * X) ** 2 - (4 * X) * (4 * X - al) * (4 * X + be)
    rhs = 64 * (Y * Y + X * Y - X ** 3 - Fraction(1, 4) * (be - al - 1) * X * X + Fraction(1, 16) * al * be * X)
    ok &= check("(S4) Frey substitution x = 4X, y = 8Y + 4X", lhs - rhs)
    # (S5) the shift x -> x + a^2 in L: (x + A)(x)(x + A - B) = x (x + a^2)(x - (2mn)^2)
    ok &= check("(S5) L shifted by a^2", (x + A) * x * (x + A - B) - x * (x + A) * (x - c * c))
    # (S6) D for n even: D = x(x - al)(x + be) with al = -m^2, be = -n^2;
    #      D^(-1) = x(x - m^2)(x + n^2) = x(x - al')(x + be') with al' = -n^2, be' = -m^2
    ok &= check("(S6a) x(x + m^2)(x - n^2) = x(x - al)(x + be) at al=-m^2, be=-n^2",
                x * (x + m ** 2) * (x - n ** 2) - (x * (x - al) * (x + be)).subs("al", -m ** 2).subs("be", -n ** 2))
    ok &= check("(S6b) D^(-1): x(x - m^2)(x + n^2) = x(x - al)(x + be) at al=-n^2, be=-m^2",
                x * (x - m ** 2) * (x + n ** 2) - (x * (x - al) * (x + be)).subs("al", -n ** 2).subs("be", -m ** 2))
    # (S7) the discriminant and c4 of the Frey model (used for minimality and the reduction type)
    c4F, c6F = c4c6(P.const(1), Fraction(1, 4) * (be - al - 1), P(), -Fraction(1, 16) * al * be, P())
    b2F = 1 + (be - al - 1)
    ok &= check("(S7a) b2 of the Frey model = be - al", b2F - (be - al))
    # Delta of x(x-al)(x+be) is 16 al^2 be^2 (al+be)^2; of the Frey model 2^-12 of it: (c4^3 - c6^2)/1728
    ok &= check("(S7b) Delta(Frey) = al^2 be^2 (al + be)^2 / 256",
                (c4F ** 3 - c6F ** 2) * Fraction(1, 1728) - Fraction(1, 256) * al ** 2 * be ** 2 * (al + be) ** 2)
    # negative control: the checker must report a non-identity
    ctrl = check("(control, must FAIL) (m + n)^2 = m^2 + n^2", (m + n) ** 2 - (m ** 2 + n ** 2))
    print("negative control behaves" if not ctrl else "NEGATIVE CONTROL BROKEN")
    print("ALL IDENTITIES HOLD" if (ok and not ctrl) else "SOME IDENTITY FAILS")


if __name__ == "__main__":
    main()
