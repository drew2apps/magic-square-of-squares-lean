"""grl.py -- generic rank LOWER bounds over K = Q(r) for the 16 elliptic classes of Lemma F
(w1 tier-promotion work; an AI model, Claude).  Python standard library only, exact arithmetic.

For each of the 12 classes claimed to have generic rank 1, one atom y^2 = q(x) (model of lf_model.py)
and two K-points P0 (base) and P1 (section) are given.  The program
  K1  checks over Q(r) that P0, P1 lie on the curve: q(x_i) is 0 (a root) or a square in Q(r) whose
      square root y_i in Q(r) it computes; a cubic model has the rational point at infinity;
  K2  for each r0 in R0LIST: specialises q, P0, P1 (no denominator vanishes; q(r0) squarefree, so the
      genus-1 curve C_r0 is smooth), transforms (C_r0, P0(r0)) to a Weierstrass curve E (P0 -> O),
      checks the image of P1 lies on E, and certifies that this image has infinite order in E(Q):
        (i)  reduction: for two primes p1, p2 >= 3 of good reduction of an integral model,
             g = gcd(#E(F_p1), #E(F_p2)) and dP != O for every divisor d of g
             (torsion of E(Q) injects into E(F_p) for good p >= 3);
        (ii) Mazur's bound: nP != O for n = 1..12 (independent second route; Mazur, tier E).
      For the non-Weierstrass base point (case C) the transformation is Washington's (Elliptic curves,
      2nd ed., Thm 2.17); the program checks in the function field Q(u)[v]/(v^2 - q~(u)) that the map
      lands on E and that the stated inverse composes to the identity, so the map is birational.
  K3  negative control: on E_08 (generic rank 0) the K-points t = 1 and t = 0 differ by a torsion
      point; the same test must FAIL to certify infinite order there.
Usage: python3 grl.py
"""
import sys
from fractions import Fraction as Fr
from math import gcd
from qpoly import *
from lf_model import *

R0LIST = [Fr(7, 3), Fr(11, 5)]
rr = P(0, 1)

# (class, atom, base, section); a point is ("inf",) for the point at infinity of a cubic model,
# ("x", num, den) for x = num/den in Q(r) (num, den polynomials in r).
X = lambda n, d=P(1): ("x", n, d)
SECTIONS = [
    ("E_0L",    "0L",          X(rr),                      X(P(1, 1), P(-1, 1))),          # t = r ; t = (r+1)/(r-1)
    ("E_04",    "04",          X(P(1)),                    X(rr)),                          # t = 1 ; t = r
    ("E_L4",    "L4",          X(P(0)),                    X(P(1), rr)),                    # t = 0 ; t = 1/r
    ("E_1",     "0LU/s",       ("inf",),                   X(P(0))),
    ("E_2",     "8LU/s",       ("inf",),                   X(P(0))),
    ("E_t1",    "08L/t",       ("inf",),                   X(P(0))),
    ("E_t2",    "08U/t",       ("inf",),                   X(P(0))),
    ("E(08LU)", "08LU/s",      X(P(0, 0, -1)),             X(P(0))),                        # root x = -r^2 ; x = 0
    ("E_a",     "08LU/si/t",   ("inf",),                   X(P(0))),
    ("E_b",     "08LU/si/ti",  ("inf",),                   X(P(0)), True, True),           # reversed model: the root X = 0 and the point at infinity of the model
    ("E(LU04)", "0LU4/s",      X(P(0, 0, -1)),             X(P(1))),                        # root -r^2 ; x = 1
    ("E(08L4)", "08L4/t",      X(P(-1)),                   X(P(1))),                        # root -1 ; x = 1
]
CONTROL = ("E_08", "08", X(P(0)), X(P(1)))
RANK0 = ["E_08", "E_LU", "E'", "E''"]

ok_all = True
def report(cond, msg):
    global ok_all
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        ok_all = False

# --------------------------------------------------------------- K-level
def value_times_den(q, D, n, d):
    """q(n/d) * d^D as a polynomial in r"""
    acc = ()
    for k in range(D + 1):
        c = tcoef(q, k)
        if c:
            acc = add(acc, mul(c, mul(pw(n, k), pw(d, D - k))))
    return acc

def kpoint(q, D, pt):
    """returns (kind, x as (num,den), y as (num,den)) with y^2 = q(x) in Q(r); kind 'inf'|'root'|'pt'"""
    if pt[0] == "inf":
        assert tdeg(q) == D - 1, "point at infinity used only for a cubic model"
        return ("inf", None, None)
    _, n, d = pt
    v = value_times_den(q, D, n, d)          # q(x) = v / d^D, D = 4
    if not v:
        return ("root", (n, d), ((), P(1)))
    cs = const_times_square(v)
    assert cs is not None and is_rat_square(cs[0]), "q(x) is not a square in Q(r)"
    c, g = cs
    sc = Fr(isqrt_fr(c))
    return ("pt", (n, d), (scale(g, sc), pw(d, D // 2)))

def isqrt_fr(c):
    from math import isqrt
    return Fr(isqrt(c.numerator), isqrt(c.denominator))

def rf_ev(nd, r0):
    n, d = nd
    dv = ev(d, r0)
    assert dv != 0, "denominator vanishes at r0"
    return ev(n, r0) / dv

# --------------------------------------------------------------- Weierstrass arithmetic over Q
class Curve:
    def __init__(self, a1, a2, a3, a4, a6):
        self.a = tuple(Fr(x) for x in (a1, a2, a3, a4, a6))
    def on(self, P_):
        if P_ is None:
            return True
        a1, a2, a3, a4, a6 = self.a
        x, y = P_
        return y * y + a1 * x * y + a3 * y == x ** 3 + a2 * x * x + a4 * x + a6
    def neg(self, P_):
        if P_ is None:
            return None
        a1, a2, a3, a4, a6 = self.a
        x, y = P_
        return (x, -y - a1 * x - a3)
    def add(self, P_, Q_):
        if P_ is None:
            return Q_
        if Q_ is None:
            return P_
        a1, a2, a3, a4, a6 = self.a
        x1, y1 = P_; x2, y2 = Q_
        if x1 == x2:
            if y1 + y2 + a1 * x2 + a3 == 0:
                return None
            lam = (3 * x1 * x1 + 2 * a2 * x1 + a4 - a1 * y1) / (2 * y1 + a1 * x1 + a3)
        else:
            lam = (y2 - y1) / (x2 - x1)
        nu = y1 - lam * x1
        x3 = lam * lam + a1 * lam - a2 - x1 - x2
        y3 = -(lam + a1) * x3 - nu - a3
        return (x3, y3)
    def mult(self, n, P_):
        R = None
        Q_ = P_
        while n:
            if n & 1:
                R = self.add(R, Q_)
            Q_ = self.add(Q_, Q_)
            n >>= 1
        return R
    def disc(self):
        a1, a2, a3, a4, a6 = self.a
        b2 = a1 * a1 + 4 * a2; b4 = 2 * a4 + a1 * a3; b6 = a3 * a3 + 4 * a6
        b8 = a1 * a1 * a6 + 4 * a2 * a6 - a1 * a3 * a4 + a2 * a3 * a3 - a4 * a4
        return -b2 * b2 * b8 - 8 * b4 ** 3 - 27 * b6 * b6 + 9 * b2 * b4 * b6
    def integral(self):
        """scale to integral coefficients: returns (curve, u) with a_i -> u^i a_i, (x,y) -> (u^2 x, u^3 y)"""
        u = 1
        for i, ai in zip((1, 2, 3, 4, 6), self.a):
            while (ai * u ** i).denominator != 1:
                u *= (ai * u ** i).denominator
        return Curve(*[ai * u ** i for i, ai in zip((1, 2, 3, 4, 6), self.a)]), u
    def count_Fp(self, p):
        a1, a2, a3, a4, a6 = [int(x) % p for x in self.a]
        n = 1
        for x in range(p):
            # y^2 + (a1 x + a3) y - (x^3 + a2 x^2 + a4 x + a6) = 0: discriminant
            B = (a1 * x + a3) % p
            Cc = (x ** 3 + a2 * x * x + a4 * x + a6) % p
            dsc = (B * B + 4 * Cc) % p
            n += 1 + legendre(dsc, p)
        return n

def cubic_to_W(A, B, C, D):
    """y^2 = A x^3 + B x^2 + C x + D -> Y^2 = X^3 + B X^2 + AC X + A^2 D, (X, Y) = (A x, A y)"""
    return Curve(0, B, 0, A * C, A * A * D)

# --- function-field check for Washington's transformation (case C)
def ff_mul(a, b, f):
    A1, B1, D1 = a; A2, B2, D2 = b
    return (add(mul(A1, A2), mul(mul(B1, B2), f)), add(mul(A1, B2), mul(A2, B1)), mul(D1, D2))
def ff_add(a, b):
    A1, B1, D1 = a; A2, B2, D2 = b
    return (add(mul(A1, D2), mul(A2, D1)), add(mul(B1, D2), mul(B2, D1)), mul(D1, D2))
def ff_inv(a, f):
    A, B, D = a
    N = sub(mul(A, A), mul(mul(B, B), f))
    return (mul(A, D), neg(mul(B, D)), N)
def ff_const(c):
    return (P(c), (), P(1))
def ff_is_zero(a):
    return not a[0] and not a[1]
def ff_eq(a, b):
    return ff_is_zero(ff_add(a, ff_mul(ff_const(-1), b, ())))

def washington(qa, qb, qc, qd, q):
    """v^2 = qa u^4 + qb u^3 + qc u^2 + qd u + q^2 (q != 0).  Returns the curve, the forward map
    on points, the inverse map on points, and a function-field verification flag."""
    a1 = qd / q; a2 = qc - qd * qd / (4 * q * q); a3 = 2 * q * qb; a4 = -4 * q * q * qa; a6 = a2 * a4
    E = Curve(a1, a2, a3, a4, a6)
    def fwd(u, v):
        x = (2 * q * (v + q) + qd * u) / (u * u)
        y = (4 * q * q * (v + q) + 2 * q * (qd * u + qc * u * u) - qd * qd * u * u / (2 * q)) / u ** 3
        return (x, y)
    def inv(x, y):
        u = (2 * q * (x + qc) - qd * qd / (2 * q)) / y
        v = -q + u * (u * x - qd) / (2 * q)
        return (u, v)
    # function field check: f(u) = quartic; v the generator
    f = norm((q * q, qd, qc, qb, qa))
    U = (P(0, 1), (), P(1)); V = ((), P(1), P(1))
    uu = ff_mul(U, U, f)
    xnum = ff_add(ff_mul(ff_const(2 * q), ff_add(V, ff_const(q)), f), ff_mul(ff_const(qd), U, f))
    xf = ff_mul(xnum, ff_inv(uu, f), f)
    t1 = ff_mul(ff_const(4 * q * q), ff_add(V, ff_const(q)), f)
    t2 = ff_mul(ff_const(2 * q), ff_add(ff_mul(ff_const(qd), U, f), ff_mul(ff_const(qc), uu, f)), f)
    t3 = ff_mul(ff_const(-qd * qd / (2 * q)), uu, f)
    yf = ff_mul(ff_add(ff_add(t1, t2), t3), ff_inv(ff_mul(uu, U, f), f), f)
    lhs = ff_add(ff_add(ff_mul(yf, yf, f), ff_mul(ff_const(a1), ff_mul(xf, yf, f), f)), ff_mul(ff_const(a3), yf, f))
    x2 = ff_mul(xf, xf, f)
    rhs = ff_add(ff_add(ff_mul(x2, xf, f), ff_mul(ff_const(a2), x2, f)), ff_add(ff_mul(ff_const(a4), xf, f), ff_const(a6)))
    lands = ff_eq(lhs, rhs)
    ui = ff_mul(ff_add(ff_mul(ff_const(2 * q), ff_add(xf, ff_const(qc)), f), ff_const(-qd * qd / (2 * q))), ff_inv(yf, f), f)
    vi = ff_add(ff_const(-q), ff_mul(ff_mul(ui, ff_add(ff_mul(ui, xf, f), ff_const(-qd)), f), ff_const(1 / (2 * q)), f))
    inverse_ok = ff_eq(ui, U) and ff_eq(vi, V)
    return E, fwd, inv, lands and inverse_ok

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

def certify_infinite_order(E, Pt, label):
    """(i) reduction at two good primes >= 3, (ii) Mazur.  Returns True iff both certify."""
    Ei, u = E.integral()
    Pi = (Pt[0] * u * u, Pt[1] * u ** 3)
    assert Ei.on(Pi)
    dsc = Ei.disc()
    assert dsc != 0
    primes = []
    p = 3
    while len(primes) < 2:
        if all(p % k for k in range(2, int(p ** 0.5) + 1)) and dsc.numerator % p:
            primes.append(p)
        p += 2
    N1, N2 = Ei.count_Fp(primes[0]), Ei.count_Fp(primes[1])
    g = gcd(N1, N2)
    red_ok = all(Ei.mult(d, Pi) is not None for d in divisors(g))
    maz_ok = all(Ei.mult(n, Pi) is not None for n in range(1, 13))
    print(f"      integral model a = {[str(x) for x in Ei.a]}")
    print(f"      P = ({Pi[0]}, {Pi[1]})")
    print(f"      #E(F_{primes[0]}) = {N1}, #E(F_{primes[1]}) = {N2}, gcd = {g}: dP != O for all d | {g}: {red_ok}")
    print(f"      Mazur route: nP != O for n = 1..12: {maz_ok}")
    return red_ok and maz_ok, red_ok, maz_ok

def run_one(cname, an, base, sec, expect_infinite=True, reverse=False):
    pieces, atoms = build_atoms()
    atom = {a[0]: a for a in atoms}
    _, pn, q, D, g = atom[an]
    assert g == 1 and D == 4
    if reverse:
        # the isomorphic model y'^2 = x'^4 q(1/x') (x' = 1/x, y' = y/x^2); points are given in (x', y')
        q = treverse(q, D)
    k0 = kpoint(q, D, base)
    k1 = kpoint(q, D, sec)
    def show(k):
        if k[0] == "inf":
            return "point at infinity (cubic model)"
        (n, d), (yn, yd) = k[1], k[2]
        return f"x = ({to_str(n,'r')})/({to_str(d,'r')}), y = ({to_str(yn,'r')})/({to_str(yd,'r')})" + ("  [root]" if k[0] == "root" else "")
    print(f"== {cname}: atom {an}{' (reversed model x -> 1/x)' if reverse else ''}, y^2 = q(x), q = {tstr(q, 'x')}")
    print(f"   K1 base    {show(k0)}")
    print(f"   K1 section {show(k1)}")
    assert k1[0] == "pt", "section must not be a Weierstrass point"
    results = []
    for r0 in R0LIST:
        q0 = tspec(q, r0)
        smooth = deg(gcd_(q0, deriv(q0))) == 0 and deg(q0) >= D - 1
        x1 = rf_ev(k1[1], r0); y1 = rf_ev(k1[2], r0)
        assert ev(q0, x1) == y1 * y1
        if k0[0] == "inf":
            A, B, C, Dd = [q0[i] if i < len(q0) else Fr(0) for i in (3, 2, 1, 0)]
            E = cubic_to_W(A, B, C, Dd)
            Pt = (A * x1, A * y1)
            how = "cubic model, P0 = infinity"
            ffok = True
        elif k0[0] == "root":
            e = rf_ev(k0[1], r0)
            assert ev(q0, e) == 0
            # z^4 q(e + 1/z) = sum q_k (e z + 1)^k z^(4-k): a cubic in z
            cub = ()
            for kk in range(5):
                c = q0[kk] if kk < len(q0) else Fr(0)
                if c:
                    cub = add(cub, scale(mul(pw(P(1, e), kk), pw(P(0, 1), 4 - kk)), c))
            assert deg(cub) <= 3 and (len(cub) < 5)
            A, B, C, Dd = [cub[i] if i < len(cub) else Fr(0) for i in (3, 2, 1, 0)]
            assert A != 0
            z1 = 1 / (x1 - e); w1 = y1 * z1 * z1
            assert ev(cub, z1) == w1 * w1
            E = cubic_to_W(A, B, C, Dd)
            Pt = (A * z1, A * w1)
            how = f"root e = {e} sent to infinity (x = e + 1/z), then monic cubic"
            ffok = True
        else:
            x0 = rf_ev(k0[1], r0); y0 = rf_ev(k0[2], r0)
            assert y0 != 0 and ev(q0, x0) == y0 * y0
            # v^2 = q0(x0 + u)
            sh = compose(q0, P(x0, 1))
            co = [sh[i] if i < len(sh) else Fr(0) for i in range(5)]
            assert co[0] == y0 * y0
            E, fwd, inv, ffok = washington(co[4], co[3], co[2], co[1], y0)
            u1 = x1 - x0
            Pt = fwd(u1, y1)
            assert inv(*Pt) == (u1, y1)
            how = f"base point (x0, y0) = ({x0}, {y0}); Washington Thm 2.17; function-field check {ffok}"
        on = E.on(Pt)
        print(f"   K2 r0 = {r0}: q(r0) squarefree: {smooth}; {how}; image on E: {on}")
        cert, red_ok, maz_ok = certify_infinite_order(E, Pt, cname)
        results.append(smooth and on and ffok and (cert if expect_infinite else (not red_ok and not maz_ok)))
    if expect_infinite:
        report(all(results), f"{cname}: section of infinite order over K certified at r0 in {[str(x) for x in R0LIST]}")
    else:
        report(all(results), f"{cname} (negative control): the test does NOT certify infinite order, as it must not")

def main():
    for row in SECTIONS:
        run_one(*row[:4], *(row[4:] if len(row) > 4 else ()))
    run_one(*CONTROL, expect_infinite=False)
    print("\nGeneric-rank lower bounds: rank >= 1 over Q(r) for", [s[0] for s in SECTIONS],
          "; rank >= 0 (trivial) for", RANK0)
    print("ALL CHECKS PASSED" if ok_all else "SOME CHECK FAILED")
    return ok_all

if __name__ == "__main__":
    sys.exit(0 if main() else 1)
