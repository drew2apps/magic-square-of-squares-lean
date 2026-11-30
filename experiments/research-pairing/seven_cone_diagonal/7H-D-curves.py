"""Written by an AI model, not read by a person.

7H-D-curves.py -- step 1 of the diagonal cone family: supports (k,-k), (k,k), (k-1,-(k-1)), k = 4, 5, 6.

Checks, in exact arithmetic (Python integers / Fractions; PARI through cypari2 only for factoring polynomials
over Q and for the point search hyperellratpoints; no Sage):

 (1) relation (E) of seven_two_primes/SEVEN_TWO_PRIMES.md section 1 equals 2i e^2 times the left side of (C) of
     the set-up note, for the list file's supports and sign patterns: random Gaussian integers pi, sigma.
 (2) the separation (R2) as an identity valid OFF the curve: with R = left side of (C), zeta = pi/pibar,
     eta = sigma/sigmabar, U = (zeta/eta)^2, V1 = (zeta eta)^k, V = V1^2, t = Im U / (1 + Re U),
         ((1+t^2)^k Re V)^2            = (1+t^2)^(2k) - ((1+t^2)^k R e2 ... )   (precisely: see code)
         (1+t^2)^k (Re V1 + Im V1)^2   = (1+t^2)^k + e2 ((1+t^2)^k R - N(t))
         (1+t^2)^k (Re V1 - Im V1)^2   = (1+t^2)^k - e2 ((1+t^2)^k R - N(t))
     so that R = 0 gives a rational point on D: y^2 = (1+t^2)^(2k) - N(t)^2 and on the two square-root curves.
     Random Gaussian integers do not satisfy R = 0, so the identities are tested with R kept (planted test of
     the algebra, not of solutions).
 (3) the polynomials N, P = (1+t^2)^k + N, H(x) with H(t^2) = P(t) P(-t), their factorisations over Q, the
     genera of the curves of CONE_DIAGONAL.md, the symmetry e1 e3 -> -e1 e3 (x -> 1/x), and the rational
     points of small height.

Run from the repository root:  python3 -I experiments/research-pairing/seven_cone_diagonal/7H-D-curves.py
"""
import random
from fractions import Fraction

import cypari2

pari = cypari2.Pari(size=128 * 10**6, sizemax=1500 * 10**6)
ok = True


def check(cond, msg):
    global ok
    if not cond:
        ok = False
        print("FAILED:", msg)


# ---------- Gaussian rationals as pairs of Fractions ----------
class G:
    __slots__ = ("re", "im")

    def __init__(self, re, im=0):
        self.re, self.im = Fraction(re), Fraction(im)

    def __mul__(self, o):
        return G(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    def __add__(self, o):
        return G(self.re + o.re, self.im + o.im)

    def __sub__(self, o):
        return G(self.re - o.re, self.im - o.im)

    def conj(self):
        return G(self.re, -self.im)

    def norm(self):
        return self.re**2 + self.im**2

    def inv(self):
        n = self.norm()
        return G(self.re / n, -self.im / n)

    def __pow__(self, n):
        if n < 0:
            return self.inv() ** (-n)
        r = G(1)
        for _ in range(n):
            r = r * self
        return r

    def __eq__(self, o):
        return self.re == o.re and self.im == o.im


def polyN(k, e1, e3):
    """N(t) = e1 Im (1+it)^(2k) + e3 (1+t^2) Im (1+it)^(2k-2), as a PARI polynomial in t."""
    return pari("(k,e1,e3)->e1*imag((1+I*t)^(2*k)) + e3*(1+t^2)*imag((1+I*t)^(2*k-2))")(k, e1, e3)


def peval(pol, t):
    """evaluate a PARI polynomial with integer coefficients at a Fraction"""
    s = Fraction(0)
    for i in range(int(pari.poldegree(pol)), -1, -1):
        s = s * t + int(pari.polcoef(pol, i))
    return s


print("Written by an AI model, not read by a person.")
rng = random.Random(20261129)
patterns = [(1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1)]
n1 = n2 = 0
for k in (4, 5, 6):
    l = k
    support = [(k, -k), (k, k), (k - 1, -(k - 1))]  # order of the list file residual_k6_l6_round13b.txt
    for eps in patterns:
        Np = polyN(k, eps[0], eps[2])
        for trial in range(25):
            while True:
                pi = G(rng.randint(-9, 9), rng.randint(-9, 9))
                sg = G(rng.randint(-9, 9), rng.randint(-9, 9))
                if pi.re * pi.im != 0 and sg.re * sg.im != 0 and abs(pi.re) != abs(pi.im) and abs(sg.re) != abs(sg.im):
                    break
            e = pi.norm() ** k * sg.norm() ** l
            # (E): T6 = sum eps_x (G_x^2 - conj), G_x^2 = pi^(2(k+a)) pibar^(2(k-a)) sigma^(2(l+b)) sigmabar^(2(l-b))
            T6 = G(0)
            for (a, b), ex in zip(support, eps):
                Gx2 = pi ** (2 * (k + a)) * pi.conj() ** (2 * (k - a)) * sg ** (2 * (l + b)) * sg.conj() ** (2 * (l - b))
                T6 = T6 + G(ex) * (Gx2 - Gx2.conj())
            zeta = pi * pi.conj().inv()
            eta = sg * sg.conj().inv()
            Z, W = zeta**2, eta**2
            R = sum((ex * (Z**a * W**b).im for (a, b), ex in zip(support, eps)), Fraction(0))
            # (1) T6 = 2 i e^2 R
            check(T6 == G(0, 2 * e * e * R), "(E) versus (C)")
            n1 += 1
            # (2) separation
            U = (zeta * eta.inv()) ** 2
            V1 = (zeta * eta) ** k
            V = V1 * V1
            check(Z * W.inv() == U and (Z * W) ** k == V, "U, V")
            check(R == eps[0] * (U**k).im + eps[1] * V.im + eps[2] * (U ** (k - 1)).im, "(C) in U, V")
            if U.re == -1:
                continue
            t = U.im / (1 + U.re)
            check(U == G(1, t) * G(1, -t).inv(), "circle parameter")
            q = (1 + t * t) ** k
            Nt = peval(Np, t)
            check((U**k).im * eps[0] + (U ** (k - 1)).im * eps[2] == Nt / q, "F(U) = N(t)/(1+t^2)^k")
            e2 = eps[1]
            S = q * R - Nt  # = e2 q Im V
            check(S == e2 * q * V.im, "Im V")
            check((q * V.re) ** 2 == q * q - S * S, "curve D with R kept")
            check(q * (V1.re + V1.im) ** 2 == q + e2 * S, "square-root curve +")
            check(q * (V1.re - V1.im) ** 2 == q - e2 * S, "square-root curve -")
            # U is the square of the norm-one element zeta/eta: 1 + t^2 is a rational square
            uu = zeta * eta.inv()
            if uu.re != -1:
                s = uu.im / (1 + uu.re)
                if s * s != 1:
                    check(t == 2 * s / (1 - s * s), "t = 2s/(1-s^2)")
                    check(1 + t * t == ((1 + s * s) / (1 - s * s)) ** 2, "1+t^2 square")
            n2 += 1
print("(1) relation (E) = 2 i e^2 (C): tested on %d cases (3 supports x 4 sign patterns x 25 random pairs)" % n1)
print("(2) separation identities with R kept: tested on %d of them (those with U != -1)" % n2)

# ---------- (3) polynomials ----------
print("(3) polynomials.  N depends on (e1, e3) only through e1 e3 up to sign; e2 only exchanges t and -t.")
for k in (4, 5, 6):
    Nplus = polyN(k, 1, 1)
    Nminus = polyN(k, 1, -1)
    one = pari("(k)->(1+t^2)^k")(k)
    P = one + Nplus
    Pm = one - Nplus
    check(pari.subst(Nplus, 't', pari('-t')) == -Nplus, "N odd")
    check(pari.subst(P, 't', pari('-t')) == Pm, "P(-t)")
    HH = P * Pm
    check(HH == one * one - Nplus * Nplus, "D polynomial")
    H = pari("(HH,k)->sum(i=0,2*k,polcoef(HH,2*i,t)*x^i)")(HH, k)
    check(pari.subst(H, 'x', pari('t^2')) == HH, "H(t^2)")
    # symmetry: pattern e1 e3 = -1 is t -> 1/t (U -> -Ubar)
    Pminus = one + Nminus
    lhs = pari("(P,k)->t^(2*k)*subst(P,t,-1/t)")(P, k)
    check(lhs == Pminus or lhs == one - Nminus, "symmetry t -> -1/t between the two sign classes")
    HHm = one * one - Nminus * Nminus
    check(pari("(HH,k)->t^(4*k)*subst(HH,t,1/t)")(HH, k) == HHm, "H_-(x) = x^(2k) H_+(1/x)")
    print("k = %d (pattern e1 e3 = +1; the pattern e1 e3 = -1 is the image under t -> -1/t, x -> 1/x)" % k)
    print("  N(t) =", Nplus)
    print("  P(t) = (1+t^2)^k + N(t) =", P)
    print("    factors over Q:", pari.factor(P))
    print("  H(x), H(t^2) = P(t)P(-t) =", H)
    print("    factors over Q:", pari.factor(H))
    for name, pol in (("P", P), ("H", H)):
        check(pari.poldisc(pol) != 0, name + " squarefree")
    check(pari.poldegree(pari.gcd(P, Pm)) == 0, "P(t), P(-t) coprime")
    check(pari.poldegree(pari.gcd(P, pari('1+t^2'))) == 0, "P prime to 1+t^2")
    check(pari.subst(H, 'x', 0) != 0 and pari.subst(H, 'x', -1) != 0, "H prime to x(1+x)")

    def genus(deg):
        return (deg - 1) // 2
    dP, dH = int(pari.poldegree(P)), int(pari.poldegree(H))
    print("  genera (y^2 = squarefree polynomial of degree d has genus floor((d-1)/2)):")
    print("    D : y^2 = P(t)P(-t)        degree %d genus %d" % (2 * dP, genus(2 * dP)))
    print("    A0: y^2 = P(t)             degree %d genus %d" % (dP, genus(dP)))
    print("    B0: y^2 = (1+t^2)P(t)      degree %d genus %d" % (dP + 2, genus(dP + 2)))
    print("    D1: y^2 = H(x)             degree %d genus %d" % (dH, genus(dH)))
    print("    D2: y^2 = xH(x)            degree %d genus %d" % (dH + 1, genus(dH + 1)))
    print("    D3: y^2 = (1+x)H(x)        degree %d genus %d" % (dH + 1, genus(dH + 1)))
    print("    D4: y^2 = x(1+x)H(x)       degree %d genus %d" % (dH + 2, genus(dH + 2)))
    check(genus(2 * dP) == genus(dH) + genus(dH + 1), "genus of D = genus D1 + genus D2")
    for name, pol in (("A0: y^2 = P(t)", P), ("D1: y^2 = H(x)", H),
                      ("B0: y^2 = (1+t^2)P(t)", P * pari('1+t^2'))):
        pts = pari.hyperellratpoints(pol, 5000)
        xs = sorted(set(Fraction(int(pari.numerator(p[0])), int(pari.denominator(p[0]))) for p in pts))
        print("    affine rational points of %s with height <= 5000: abscissas %s (%d points)" % (
            name, [str(v) for v in xs], len(pts)))
print("# matches" if ok else "# DIFFERS")
