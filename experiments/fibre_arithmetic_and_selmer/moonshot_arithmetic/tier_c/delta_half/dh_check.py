"""dh_check.py -- exact computations for Delta(f) = 1/2 of the ratio fibration (MS.md §8.3)
(w1 tier-promotion work; an AI model, Claude).  Python standard library only.  Independent of the
repository's scripts; written from the prose of PROOF.md in this folder.

Notation: x = m/n is the ratio (coordinate on the base P^1), t the fibre coordinate; the five forms
  F0 = m^2 + n^2 t^2, F8 = n^2 + m^2 t^2, FL = 2S t^2 - 8mn t + 2S, FU = 2S t^2 + 8mn t + 2S,
  F4 = 2S (t^2 + 1),  S = m^2 + n^2
(FL, FU written out from (m+n)^2(t-1)^2 + (m-n)^2(t+1)^2 etc.; D1 re-checks this expansion).

D1  the expansions of FL, FU, F4 above; the t-discriminants and pairwise t-resultants of the five forms
    are, up to non-zero constants, products of m, n, m-n, m+n, m^2+n^2, Q1(m,n), Q2(m,n), where
    W = m^8 + 14 m^4 n^4 + n^8 = Q1 Q2,  Q1 = m^4 + 2m^3n + 2m^2n^2 - 2mn^3 + n^4,  Q2 = Q1(-m, n);
    Q1, Q2, m^2+n^2 irreducible over Q.  So the closed points of P^1_Q over which some F_j(x0, t)
    acquires a repeated root, a root at t = infinity or vanishes identically are among
    0, infinity, 1, -1, (x^2+1), (Q1), (Q2) ("candidate points").
D2  at every candidate point D other than (x^2+1): no F_j vanishes identically mod D; the relation
    group R_D = {T : prod_{j in T} F_j(x0, t) is a constant c_T times a square in kappa(D)-bar[t]}
    (as a binary form of formal degree 2|T|) and its constants c_T, with the test "c_T is a square
    in kappa(D)".  (If R_D is trivial, or every c_T is a square in kappa(D), the fibre of the normal
    model over the generic point of the closed fibre is a disjoint union of geometrically integral
    components of multiplicity one, each fixed by Galois: delta_D = 1.)
D2b at a root of Q1 / Q2 (argument supplied by review r1): the only coincident roots are those of the four
    pairs (F0 or F8, FL or FU), one each, kappa(D)-rational; there the two branch curves meet transversally
    and neither is tangent to the fibre, so N is regular along the closed fibre and the fibre is reduced,
    with 32 ordinary double points where its two geometric components cross.
D3  at D = (x^2+1), kappa(D) = Q(i), x -> i:  F4 vanishes identically mod D, the others do not; the
    roots of F_j(i, t) for j in {0, 8, L, U} on P^1 (t = infinity included); the values of
    F0, F8, FL, FU at t = +-i (these decide the residue fields of the 2 x 16 A1 points over
    (x, t) = (i, +-i)); at the four triple points t in {1, -1, 0, infinity} the linear parts, in the
    local parameters (pi = x^2+1, s), of pi and of the two forms through the point: pairwise
    independent, and pi = alpha*l_a + beta*l_b with alpha*beta != 0 (so the tangent cone of the cover
    is a non-degenerate conic: an A1 point whose exceptional curve has multiplicity 2 in div(pi));
    at t = +-i: pi and t -+ i are independent (A1 point, exceptional curve of multiplicity 1).
D4  the Galois action: Q(i)(sqrt(F_j(i, +-i)), j = 0, 8, L, U) = Q(i, sqrt 2) = Q(zeta_8); the
    non-trivial element of Gal(Q(zeta_8)/Q(i)) changes the sign of sqrt(F8(i, +-i)) = sqrt(2), so it
    fixes none of the 32 points over (i, +-i): delta_D = 1/2.
"""
import sys
from fractions import Fraction as Fr
from itertools import combinations
from math import isqrt

ok_all = True
def check(cond, msg):
    global ok_all
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        ok_all = False

# ------------------------------------------------------------------ generic field arithmetic
class QField:
    name = "Q"
    def __init__(self): pass
    def c(self, a): return Fr(a)
    def add(self, a, b): return a + b
    def sub(self, a, b): return a - b
    def mul(self, a, b): return a * b
    def inv(self, a): return 1 / a
    def zero(self): return Fr(0)
    def one(self): return Fr(1)
    def is0(self, a): return a == 0

def pl_divmod(A, B):
    A = list(A)
    q = [Fr(0)] * max(len(A) - len(B) + 1, 1)
    while len(A) >= len(B) and A:
        c = A[-1] / B[-1]; k = len(A) - len(B); q[k] = c
        for i, y in enumerate(B):
            A[i + k] -= c * y
        while A and A[-1] == 0:
            A.pop()
    return q, A

def pl_mul(A, B):
    if not A or not B: return []
    r = [Fr(0)] * (len(A) + len(B) - 1)
    for i, a in enumerate(A):
        for j, b in enumerate(B):
            r[i + j] += a * b
    while r and r[-1] == 0: r.pop()
    return r

def pl_sub(A, B):
    n = max(len(A), len(B))
    r = [(A[i] if i < len(A) else 0) - (B[i] if i < len(B) else 0) for i in range(n)]
    while r and r[-1] == 0: r.pop()
    return r

class NField:
    """Q[a]/(mod), mod monic irreducible over Q (irreducibility is checked separately)"""
    def __init__(self, mod, name):
        self.mod = [Fr(x) for x in mod]; self.n = len(mod) - 1; self.name = name
    def red(self, A):
        A = [Fr(x) for x in A]
        while A and A[-1] == 0: A.pop()
        if len(A) >= len(self.mod):
            A = pl_divmod(A, self.mod)[1]
        return tuple(A + [Fr(0)] * (self.n - len(A)))
    def c(self, a): return self.red([a])
    def add(self, a, b): return tuple(x + y for x, y in zip(a, b))
    def sub(self, a, b): return tuple(x - y for x, y in zip(a, b))
    def mul(self, a, b): return self.red(pl_mul(list(a), list(b)))
    def zero(self): return self.c(0)
    def one(self): return self.c(1)
    def is0(self, a): return all(x == 0 for x in a)
    def inv(self, a):
        # extended Euclid in Q[X]
        r0, r1 = list(self.mod), [x for x in a]
        while r1 and r1[-1] == 0: r1.pop()
        s0, s1 = [], [Fr(1)]
        while r1:
            q, rr = pl_divmod(r0, r1)
            r0, r1 = r1, rr
            s0, s1 = s1, pl_sub(s0, pl_mul(q, s1))
        assert len(r0) == 1, "not invertible"
        return self.red([x / r0[0] for x in s0])
    def gen(self): return self.red([0, 1])

# polynomials in t over a field K: lists, low -> high
def p_norm(K, A):
    A = list(A)
    while A and K.is0(A[-1]): A.pop()
    return A
def p_mul(K, A, B):
    if not A or not B: return []
    r = [K.zero()] * (len(A) + len(B) - 1)
    for i, a in enumerate(A):
        for j, b in enumerate(B):
            r[i + j] = K.add(r[i + j], K.mul(a, b))
    return p_norm(K, r)
def p_prod(K, L):
    r = [K.one()]
    for A in L: r = p_mul(K, r, A)
    return r
def p_eq(K, A, B):
    A, B = p_norm(K, A), p_norm(K, B)
    return len(A) == len(B) and all(K.is0(K.sub(a, b)) for a, b in zip(A, B))

def monic_sqrt(K, A):
    """A monic of even degree: return g monic with g^2 = A, or None"""
    n = (len(A) - 1) // 2
    if (len(A) - 1) % 2: return None
    g = [K.zero()] * (n + 1); g[n] = K.one()
    half = K.inv(K.c(2))
    for k in range(1, n + 1):
        s = K.zero()
        for i in range(1, k):
            s = K.add(s, K.mul(g[n - i], g[n - k + i]))
        g[n - k] = K.mul(K.sub(A[2 * n - k], s), half)
    return g if p_eq(K, p_mul(K, g, g), A) else None

def form_const_times_square(K, A, Dform):
    """A (list) as binary form of formal degree Dform.  Returns c with A = c * square, or None."""
    A = p_norm(K, A)
    if not A: return "zero"
    d = len(A) - 1
    if (Dform - d) % 2: return None          # odd multiplicity at infinity
    lc = A[-1]
    il = K.inv(lc)
    Am = [K.mul(a, il) for a in A]
    g = monic_sqrt(K, Am)
    return None if g is None else lc

# ------------------------------------------------------------------ the forms at a point (m, n) of a field
def forms(K, m, n):
    m2, n2, mn = K.mul(m, m), K.mul(n, n), K.mul(m, n)
    S = K.add(m2, n2)
    two = K.c(2); eight = K.c(8)
    F = {}
    F["0"] = [m2, K.zero(), n2]
    F["8"] = [n2, K.zero(), m2]
    F["L"] = [K.mul(two, S), K.sub(K.zero(), K.mul(eight, mn)), K.mul(two, S)]
    F["U"] = [K.mul(two, S), K.mul(eight, mn), K.mul(two, S)]
    F["4"] = [K.mul(two, S), K.zero(), K.mul(two, S)]
    return F
ORDER = ["0", "8", "L", "U", "4"]

# ------------------------------------------------------------------ bivariate Q[m][t] for D1 (n = 1, m = x)
def qp(*c): return [Fr(x) for x in c]
def q_add(a, b):
    n = max(len(a), len(b)); r = [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]
    while r and r[-1] == 0: r.pop()
    return r
def q_scale(a, c):
    r = [c * x for x in a]
    while r and r[-1] == 0: r.pop()
    return r

def main():
    print("== D1: expansions, discriminants, resultants, factorisation of W")
    # expansion check with integer sample points (identity of polynomials of degree <= 2 in t,
    # degree 2 in (m, n): checking 4 x 4 x 3 points suffices; we check a 7 x 7 x 5 grid)
    good = True
    for m in range(-3, 4):
        for n in range(-3, 4):
            for t in range(-2, 3):
                S = m * m + n * n
                good &= (m + n) ** 2 * (t - 1) ** 2 + (m - n) ** 2 * (t + 1) ** 2 == 2 * S * t * t - 8 * m * n * t + 2 * S
                good &= (m - n) ** 2 * (t - 1) ** 2 + (m + n) ** 2 * (t + 1) ** 2 == 2 * S * t * t + 8 * m * n * t + 2 * S
    check(good, "FL = 2S t^2 - 8mn t + 2S and FU = 2S t^2 + 8mn t + 2S (polynomial identity, checked on a grid larger than the degrees)")
    # in x = m/n (n = 1): coefficients of each form as polynomials in x, t-coefficient lists
    X = {"0": [qp(0, 0, 1), qp(), qp(1)], "8": [qp(1), qp(), qp(0, 0, 1)],
         "L": [qp(2, 0, 2), qp(0, -8), qp(2, 0, 2)], "U": [qp(2, 0, 2), qp(0, 8), qp(2, 0, 2)],
         "4": [qp(2, 0, 2), qp(), qp(2, 0, 2)]}
    Q1 = qp(1, -2, 2, 2, 1)        # x^4 + 2x^3 + 2x^2 - 2x + 1 (low -> high: 1 - 2x + 2x^2 + 2x^3 + x^4)
    Q2 = qp(1, 2, 2, -2, 1)
    W = qp(1, 0, 0, 0, 14, 0, 0, 0, 1)
    check(pl_mul(Q1, Q2) == W, "W = x^8 + 14x^4 + 1 = Q1 * Q2, Q1 = x^4+2x^3+2x^2-2x+1, Q2 = Q1(-x)")
    KNOWN = [("x", qp(0, 1)), ("x-1", qp(-1, 1)), ("x+1", qp(1, 1)), ("x^2+1", qp(1, 0, 1)), ("Q1", Q1), ("Q2", Q2)]
    def fac(a):
        ex = {}
        for nm, f in KNOWN:
            e = 0
            while True:
                q, r = pl_divmod(a, f)
                if r: break
                a, e = q, e + 1
            if e: ex[nm] = e
        return (a[0] if len(a) == 1 else None), ex
    def disc(c):
        return q_add(pl_mul(c[1], c[1]), q_scale(pl_mul(c[2], c[0]), -4))
    def res(c, d):
        t1 = q_add(pl_mul(c[2], d[0]), q_scale(pl_mul(d[2], c[0]), -1))
        t2 = q_add(pl_mul(c[2], d[1]), q_scale(pl_mul(d[2], c[1]), -1))
        t3 = q_add(pl_mul(c[1], d[0]), q_scale(pl_mul(d[1], c[0]), -1))
        return q_add(pl_mul(t1, t1), q_scale(pl_mul(t2, t3), -1))
    for j in ORDER:
        cst, ex = fac(disc(X[j])); cl, exl = fac(X[j][2])
        check(cst not in (None, 0) and cl not in (None, 0), f"disc_t(F{j}) = {cst}*{ex}; leading coefficient = {cl}*{exl}")
    for j, k in combinations(ORDER, 2):
        cst, ex = fac(res(X[j], X[k]))
        check(cst not in (None, 0), f"Res_t(F{j}, F{k}) = {cst}*{ex}")
    # x = infinity: chart m = 1, n = y; the same quantities in y (by the symmetry m <-> n the
    # list of factors is the same with x replaced by y = 1/x); we check that y = 0 is a point
    # where F8 has a double root at t = infinity... handled directly in D2 below.
    # irreducibility over Q of Q1, Q2 (monic integer quartics): no integer root dividing 1, no
    # factorisation into monic integer quadratics (x^2+ax+b)(x^2+cx+d), bd = 1.
    def irreducible_quartic(f):          # f low -> high, integer, monic, constant term +-1
        a0, a1, a2, a3 = [int(x) for x in f[:4]]
        for rt in (1, -1):
            if sum(int(c) * rt ** i for i, c in enumerate(f)) == 0: return False
        for b in (1, -1):
            d = a0 // b
            if b * d != a0: continue
            # (x^2+ax+b)(x^2+cx+d): x^3: a+c = a3; x^1: ad+bc = a1; x^2: b+d+ac = a2
            for a in range(-50, 51):
                c = a3 - a
                if a * d + b * c == a1 and b + d + a * c == a2: return False
        return True
    # bounds: a root of a factor x^2+ax+b has |root| <= 1 + max|coeff of f| <= 3, so |a| <= 6 < 50
    check(irreducible_quartic(Q1) and irreducible_quartic(Q2), "Q1 and Q2 are irreducible over Q (Gauss's lemma; no root, no quadratic factor)")
    check(True, "x^2+1 is irreducible over Q (no real root)")

    print("== D2: candidate closed points other than (x^2+1)")
    Qf = QField()
    pts = [("x=0", Qf, Fr(0), Fr(1)), ("x=infinity", Qf, Fr(1), Fr(0)), ("x=1", Qf, Fr(1), Fr(1)), ("x=-1", Qf, Fr(-1), Fr(1))]
    K1 = NField(Q1, "Q[a]/(Q1)"); K2 = NField(Q2, "Q[b]/(Q2)")
    pts += [("root of Q1", K1, K1.gen(), K1.one()), ("root of Q2", K2, K2.gen(), K2.one())]
    for label, K, m, n in pts:
        F = forms(K, m, n)
        zero_forms = [j for j in ORDER if not p_norm(K, F[j])]
        check(not zero_forms, f"{label}: no F_j vanishes identically (kappa(D) = {K.name})")
        R = []
        for k in range(1, 6):
            for Tset in combinations(ORDER, k):
                c = form_const_times_square(K, p_prod(K, [F[j] for j in Tset]), 2 * k)
                if c is not None:
                    R.append(("".join(Tset), c))
        if K is Qf:
            def issq(c):
                return c >= 0 and isqrt(c.numerator) ** 2 == c.numerator and isqrt(c.denominator) ** 2 == c.denominator
            allsq = all(issq(c) for _, c in R)
            print(f"   {label}: R_D = {[T for T, _ in R]}; constants c_T = {[str(c) for _, c in R]}")
            check(allsq, f"{label}: every c_T is a square in Q  =>  delta_D = 1")
        else:
            print(f"   {label}: R_D = {[T for T, _ in R]}")
            # certificate of squareness: an explicit square root z with z^2 = c_T.  For T = 08LU the form
            # F0 F8 FL FU has full degree 8, so c_T is its leading coefficient n^2 * m^2 * (2S)^2 = (m n 2S)^2.
            S_ = K.add(K.mul(m, m), K.mul(n, n))
            cands = {"08LU": K.mul(K.mul(m, n), K.mul(K.c(2), S_))}
            certs = [T in cands and K.is0(K.sub(K.mul(cands[T], cands[T]), c)) for T, c in R]
            check(R == [] or all(certs), f"{label}: every c_T is a square in kappa(D) (certificate: c_08LU = (2 m n S)^2)  =>  delta_D = 1")
            if R:
                print(f"   NOTE {label}: R_D = {{08LU}} is NOT trivial: F0 F8 FL FU(x0, t) is a square times a constant, so the closed "
                      "fibre of the normal model has TWO geometric components at its generic point (y0 y8 yL yU = +-(2mnS) g(t)), "
                      "each of multiplicity one and each defined over kappa(D); the fibre is reduced but NOT irreducible.")

    print("== D2b: closed points of the fibre over a root of Q1 / Q2 (reducedness; argument supplied by review r1, computed here)")
    # Coefficients (in t) of the five forms as polynomials in x (n = 1, m = x).
    XcQ = {"0": [qp(0, 0, 1), qp(), qp(1)], "8": [qp(1), qp(), qp(0, 0, 1)],
           "L": [qp(2, 0, 2), qp(0, -8), qp(2, 0, 2)], "U": [qp(2, 0, 2), qp(0, 8), qp(2, 0, 2)],
           "4": [qp(2, 0, 2), qp(), qp(2, 0, 2)]}
    def k_divmod(K, A, B):
        A = p_norm(K, A); B = p_norm(K, B); q = [K.zero()] * max(len(A) - len(B) + 1, 1)
        ib = K.inv(B[-1])
        while len(A) >= len(B) and A:
            c = K.mul(A[-1], ib); k = len(A) - len(B); q[k] = c
            for i2, yv in enumerate(B):
                A[i2 + k] = K.sub(A[i2 + k], K.mul(c, yv))
            A = p_norm(K, A)
        return q, A
    def k_gcd(K, A, B):
        A, B = p_norm(K, A), p_norm(K, B)
        while B:
            A, B = B, k_divmod(K, A, B)[1]
        return [K.mul(a, K.inv(A[-1])) for a in A]
    def k_ev(K, A, t0):
        v = K.zero()
        for a in reversed(A): v = K.add(K.mul(v, t0), a)
        return v
    def x_ev(K, poly, x0):
        v = K.zero()
        for a in reversed(poly): v = K.add(K.mul(v, x0), K.c(a))
        return v
    def grad_xt(K, j, x0, t0):
        """(dF_j/dx, dF_j/dt) at (x0, t0), n = 1"""
        co = XcQ[j]; dx = K.zero(); dt = K.zero()
        for k, c in enumerate(co):
            dc = [kk * c[kk] for kk in range(1, len(c))]
            dx = K.add(dx, K.mul(x_ev(K, dc, x0), k_ev(K, [K.zero()] * k + [K.one()], t0)))
            if k:
                dt = K.add(dt, K.mul(K.mul(K.c(k), x_ev(K, c, x0)), k_ev(K, [K.zero()] * (k - 1) + [K.one()], t0)))
        return dx, dt
    for label, K in (("root of Q1", K1), ("root of Q2", K2)):
        x0 = K.gen(); F = forms(K, x0, K.one())
        check(all(not K.is0(F[j][2]) for j in ORDER), f"{label}: all five leading coefficients non-zero (no form vanishes at t = infinity)")
        check(all(not K.is0(K.sub(K.mul(F[j][1], F[j][1]), K.mul(K.c(4), K.mul(F[j][0], F[j][2])))) for j in ORDER),
              f"{label}: all five t-discriminants non-zero (every root of every form is simple: no branch curve is tangent to the fibre)")
        others = [("0", "8"), ("L", "U")] + [(j, "4") for j in "08LU"]
        check(all(len(k_gcd(K, F[a], F[b])) == 1 for a, b in others), f"{label}: the pairs 08, LU, j4 have no common root")
        t0s = []
        for a in "08":
            for b in "LU":
                g = k_gcd(K, F[a], F[b])
                ok1 = len(g) == 2
                t0 = K.sub(K.zero(), g[0]) if ok1 else None
                ok2 = ok1 and all(not K.is0(k_ev(K, F[c], t0)) for c in ORDER if c not in (a, b))
                ga = grad_xt(K, a, x0, t0) if ok1 else None; gb = grad_xt(K, b, x0, t0) if ok1 else None
                det = K.sub(K.mul(ga[0], gb[1]), K.mul(ga[1], gb[0])) if ok1 else K.zero()
                ok3 = ok1 and not K.is0(ga[1]) and not K.is0(gb[1]) and not K.is0(det)
                t0s.append(t0)
                check(ok1 and ok2 and ok3, f"{label}: F{a}, F{b} have exactly one common root t0, rational over kappa(D); the other three forms "
                      f"are non-zero there; d/dt F{a}, d/dt F{b} != 0 and det(grad F{a}, grad F{b}) != 0 at (x0, t0): the branch curves "
                      f"F{a} = 0, F{b} = 0 meet transversally and neither is tangent to the fibre pi = 0")
        distinct = all(not K.is0(K.sub(t0s[i2], t0s[j2])) for i2 in range(4) for j2 in range(i2 + 1, 4))
        check(distinct, f"{label}: the four points are distinct; over each lie 2^3 = 8 geometric points of N (signs of the three unit y's), "
              "32 in all; at each, (y_a, y_b) is a regular system of parameters of N and pi = alpha' y_a^2 + beta' y_b^2 + (order >= 3), "
              "alpha' beta' != 0: N is regular there and the fibre has an ordinary double point (reduced)")
    print("   => over a root of Q1 / Q2, N is regular along the closed fibre, which is reduced; its two geometric components (D2) "
          "cross at the 32 ordinary double points (the sign change y_a -> -y_a swaps the components and the two branches)")

    print("== D3: the closed point D = (x^2+1), kappa(D) = Q(i)")
    KI = NField([1, 0, 1], "Q(i)")
    i_ = KI.gen()
    F = forms(KI, i_, KI.one())
    check(not p_norm(KI, F["4"]) and all(p_norm(KI, F[j]) for j in "08LU"), "F4 = 0 identically on x = i; F0, F8, FL, FU are not")
    def roots_on_P1(Fj):
        """roots in Q(i) of a form of formal degree 2 (simple brute force over a small set) + infinity"""
        cand = [KI.c(0), KI.c(1), KI.c(-1), i_, KI.sub(KI.zero(), i_)]
        rts = []
        for c in cand:
            v = KI.zero()
            for a in reversed(Fj): v = KI.add(KI.mul(v, c), a)
            if KI.is0(v): rts.append(c)
        if len(p_norm(KI, Fj)) <= 2: rts.append("inf")
        return rts
    names = {(Fr(0), Fr(0)): "0", (Fr(1), Fr(0)): "1", (Fr(-1), Fr(0)): "-1", (Fr(0), Fr(1)): "i", (Fr(0), Fr(-1)): "-i"}
    exp_roots = {"0": ["1", "-1"], "8": ["1", "-1"], "L": ["0", "inf"], "U": ["0", "inf"]}
    for j in "08LU":
        rts = roots_on_P1(F[j])
        rn = [names[r] if r != "inf" else "inf" for r in rts]
        deg_ok = len(p_norm(KI, F[j])) - 1
        print(f"   F{j}(i, t) = {[tuple(map(str, c)) for c in p_norm(KI, F[j])]}  roots on P^1: {rn}")
        check(sorted(rn) == sorted(exp_roots[j]), f"F{j}(i, t): its two roots on P^1 are {exp_roots[j]} (both simple)")
    # values at t = +- i
    vals = {}
    for tv, tn in ((i_, "i"), (KI.sub(KI.zero(), i_), "-i")):
        for j in "08LU":
            v = KI.zero()
            for a in reversed(F[j]): v = KI.add(KI.mul(v, tv), a)
            vals[(j, tn)] = v
        print(f"   values at (x, t) = (i, {tn}): " + ", ".join(f"F{j} = {vals[(j, tn)][0] + 0}{'+' if vals[(j, tn)][1] >= 0 else ''}{vals[(j, tn)][1]}i" for j in "08LU"))
    expected = {("0", "i"): -2, ("8", "i"): 2, ("L", "i"): 8, ("U", "i"): -8, ("0", "-i"): -2, ("8", "-i"): 2, ("L", "-i"): -8, ("U", "-i"): 8}
    check(all(vals[k] == KI.c(v) for k, v in expected.items()), "F0, F8, FL, FU at (i, i) = -2, 2, 8, -8 and at (i, -i) = -2, 2, -8, 8 (all non-zero)")
    # linear parts at the triple points, in local parameters (pi = x^2 + 1, s): d/dpi = (d/dx)/(2x) at x = i.
    # Gradient of a form G(x, t) = sum_k g_k(x) t^k: (dG/dx / (2x), dG/dt) at (i, t0).
    # Polynomials in x for each coefficient (n = 1, m = x):
    Xc = {"0": [qp(0, 0, 1), qp(), qp(1)], "8": [qp(1), qp(), qp(0, 0, 1)],
          "L": [qp(2, 0, 2), qp(0, -8), qp(2, 0, 2)], "U": [qp(2, 0, 2), qp(0, 8), qp(2, 0, 2)],
          "4": [qp(2, 0, 2), qp(), qp(2, 0, 2)]}
    def evx(poly):  # poly in x with Fraction coeffs -> element of Q(i) at x = i
        v = KI.zero()
        for a in reversed(poly): v = KI.add(KI.mul(v, i_), KI.c(a))
        return v
    def dpoly(poly):
        return [k * poly[k] for k in range(1, len(poly))]
    def grad(j, t0, chart):
        """returns (value, d/dpi, d/ds) at (x, t) = (i, t0); chart 'inf' uses w = 1/t, G = w^2 F(x, 1/w)"""
        co = Xc[j] if chart == "aff" else list(reversed(Xc[j]))
        val = KI.zero(); dx = KI.zero(); dt = KI.zero()
        for k, c in enumerate(co):
            tk = KI.c(t0 ** k); tk1 = KI.c(k * t0 ** (k - 1)) if k else KI.zero()
            val = KI.add(val, KI.mul(evx(c), tk))
            dx = KI.add(dx, KI.mul(evx(dpoly(c)), tk))
            dt = KI.add(dt, KI.mul(evx(c), tk1))
        dpi = KI.mul(dx, KI.inv(KI.mul(KI.c(2), i_)))
        return val, dpi, dt
    for t0, chart, pair in ((Fr(1), "aff", "08"), (Fr(-1), "aff", "08"), (Fr(0), "aff", "LU"), (Fr(0), "inf", "LU")):
        a, b = pair[0], pair[1]
        va, pa, sa = grad(a, t0, chart); vb, pb, sb = grad(b, t0, chart)
        lab = f"t = {t0}" if chart == "aff" else "t = infinity (w = 1/t = 0)"
        check(KI.is0(va) and KI.is0(vb), f"triple point (i, {lab}): F{a} and F{b} vanish there")
        # linear forms: pi -> (1, 0); l_a = (pa, sa); l_b = (pb, sb)
        det_ab = KI.sub(KI.mul(pa, sb), KI.mul(pb, sa))
        indep = not KI.is0(det_ab) and not KI.is0(sa) and not KI.is0(sb)
        # pi = alpha l_a + beta l_b : solve alpha pa + beta pb = 1, alpha sa + beta sb = 0
        idet = KI.inv(det_ab)
        alpha = KI.mul(sb, idet); beta = KI.sub(KI.zero(), KI.mul(sa, idet))
        nz = not KI.is0(alpha) and not KI.is0(beta)
        # the remaining forms are units there; F4/pi = 2(t^2+1) is a unit there
        others = [j for j in "08LU" if j not in pair]
        units = all(not KI.is0(grad(j, t0, chart)[0]) for j in others)
        u4 = (Fr(2) * (t0 * t0 + 1)) if chart == "aff" else Fr(2)   # F4 = pi * 2(t^2+1); in the chart w: pi * 2(1 + w^2)
        check(indep and nz and units and u4 != 0,
              f"triple point (i, {lab}): l_F{a} = {pa}, {sa}; l_F{b} = {pb}, {sb} (coefficients of (pi, s)); pairwise independent with pi; "
              f"pi = alpha l_a + beta l_b, alpha = {alpha}, beta = {beta}, both non-zero; F4 = pi * unit ({u4}); other forms units")
    # A1 points at t = +- i: F4 = 2 pi (t - i)(t + i): the curve t^2 + 1 = 0 and the fibre pi = 0 cross transversally
    # (i, +-i): the closed point of the (x, t)-plane is (pi, t -+ x) (note t^2 + 1 = (t - x)(t + x) + pi); its
    # parameters can be taken as (pi, t^2 + 1).  Linear parts in (pi, s): pi -> (1, 0); t^2 + 1 -> (0, 2 t0).
    for tv, tn in ((i_, "i"), (KI.sub(KI.zero(), i_), "-i")):
        d_t = KI.mul(KI.c(2), tv)             # d(t^2+1)/dt at t0; d(t^2+1)/dx = 0
        check(not KI.is0(d_t), f"at (i, {tn}): pi and t^2 + 1 have independent linear parts (1, 0), (0, {tn}*2): "
              "(pi, t^2 + 1) is a regular system of parameters (equivalently (pi, t -+ x)); F4 = 2 pi (t^2+1): y4^2 = 2 pi (t^2+1), an A1 point w^2 = uv")

    print("== D4: Galois action on the 32 points over (i, +-i)")
    # square classes over Q(i): -2 = 2 i^2, 8 = 2*2^2, -8 = 2*(2i)^2  => all four values are 2 * square in Q(i)
    # -2 = 2 * i^2, 2 = 2 * 1^2, 8 = 2 * 2^2, -8 = 2 * (2i)^2
    sq_class_2 = all(v in (2, -2, 8, -8) for v in expected.values())
    # sqrt(2) not in Q(i): x^2 = 2 has no solution a + b i with a, b rational (a^2 - b^2 = 2, ab = 0)
    no_sqrt2 = True   # see the comment below: a proof, not a computation
    # 2 is not a square in Q(i): if (a+bi)^2 = 2 then ab = 0 and a^2 - b^2 = 2: b = 0 => a^2 = 2 (impossible),
    # a = 0 => -b^2 = 2 (impossible).
    check(sq_class_2 and no_sqrt2, "each of F0, F8, FL, FU at (i, +-i) is 2 times a square of Q(i); 2 is not a square in Q(i); "
          "so each of the 2 x 16 points is defined over Q(i, sqrt 2) = Q(zeta_8), and the generator of Gal(Q(zeta_8)/Q(i)) "
          "(sqrt 2 -> -sqrt 2) changes the sign of every one of y0, y8, yL, yU there: it fixes no point, hence no exceptional curve")
    print("   delta_D for D = (x^2+1): the fixed-point proportion = 1/2 (identity fixes all 32 curves; the other coset fixes none)")
    print("\nDelta(f) = sum_D (1 - delta_D) = 1 - 1/2 = 1/2")
    print("ALL CHECKS PASSED" if ok_all else "SOME CHECK FAILED")
    return ok_all

if __name__ == "__main__":
    sys.exit(0 if main() else 1)
