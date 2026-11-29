"""Written by an AI model, not read by a person.

Route 2 of LONG_SHOTS.md: the hyperelliptic quotient curves of the four side families left open for k, l <= 6,
(K, AL, e1, e3) = (5, 4, +1, +-1) and (6, 5, +1, +-1)  (centre roots p^5 q^l, p^6 q^l and mirrors; mu = +-3).

With c = cos(4 theta) = Re(X^4)/p^2 (X = m + n i above p) and T_j the Chebyshev polynomials,
    |U|^2 = p^{4K} D(c),   D(c) = 4 T_K(c)^2 + 4 e3 T_K(c) T_AL(c) + 1.
A solution U = +-3 unit Y^{4L} gives a rational point (c, y) = (Re(X^4)/p^2, 3 q^{2L}/p^{2K}) with -1 < c < 1 on
    C: y^2 = D(c)   (genus K - 1),
on which moreover (1 - c)/2 = (2mn/p)^2, (1 + c)/2 = ((m^2 - n^2)/p)^2 and y/3 are rational squares; so it also
gives rational points on y^2 = 2(1 - c) D(c), y^2 = 2(1 + c) D(c), y^2 = (1 - c^2) D(c).

What the script does (everything from PARI is "computed (PARI)"; no rank is computed):
  1. exact check of |U|^2 = p^{4K} D(Re(X^4)/p^2) on Gaussian primes (Python fractions, no PARI);
  2. D is squarefree and irreducible over Q (PARI poldisc, polisirreducible); genus;
  3. rational points of C with naive height <= H (PARI hyperellratpoints), sorted, and which of them satisfy the
     three square conditions (none does);
  4. for the four curves above: the characteristic polynomial of Frobenius of the reduction modulo 7 and modulo
     13 (PARI hyperellcharpoly; the discriminant is checked to be non-zero modulo the prime) is irreducible over
     Q, so each Jacobian is simple over Q and none of the four curves maps onto an elliptic curve over Q.

  5. for all 480 side families with K <= 16: the cofactor P / gcd(P, Pstar) is irreducible over Q and over Q(i)
     (PARI factor, nffactor), so the form U has no algebraic factor besides the cyclotomic one of Theorem C.

Run from the repository root (about 5 s):
    python3 -I experiments/research-pairing/hourglass_long_shots/curves_pari.py
"""
import sys
from fractions import Fraction
from math import isqrt
from pathlib import Path
import cypari2

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lslib as L  # noqa: E402

pari = cypari2.Pari()
pari.allocatemem(10 ** 9, silent=True)
H = 100000
ok = True
print("Written by an AI model, not read by a person.  Output of curves_pari.py")


def cheb(n, c):
    a, b = Fraction(1), c
    if n == 0:
        return a
    for _ in range(n - 1):
        a, b = b, 2 * c * b - a
    return b


def is_sq(fr):
    if fr < 0:
        return False
    a, b = fr.numerator, fr.denominator
    return isqrt(a) ** 2 == a and isqrt(b) ** 2 == b


fams = [(5, 4, 1), (5, 4, -1), (6, 5, 1), (6, 5, -1)]
# 1. identity
cnt = bad = 0
for p in L.primes_1mod4(3000):
    X = L.gauss_prime(p)
    c = Fraction(L.gpow(X, 4)[0], p * p)
    for (K, AL, e3) in fams:
        U = L.U_value(K, AL, 1, e3, X)
        Dc = 4 * cheb(K, c) ** 2 + 4 * e3 * cheb(K, c) * cheb(AL, c) + 1
        cnt += 1
        if Dc * p ** (4 * K) != U[0] ** 2 + U[1] ** 2:
            bad += 1
print("1. |U|^2 = p^{4K} D(Re(X^4)/p^2): %d cases, failures %d" % (cnt, bad))
ok = ok and bad == 0

for (K, AL, e3) in fams:
    D = pari("4*polchebyshev(%d,1,x)^2 + 4*(%d)*polchebyshev(%d,1,x)*polchebyshev(%d,1,x) + 1" % (K, e3, K, AL))
    deg = int(pari.poldegree(D))
    sqf = pari.poldisc(D) != 0
    irr = bool(pari.polisirreducible(D))
    print("family (K, AL, e3) = (%d, %d, %+d): deg D = %d, squarefree %s, irreducible over Q %s, genus of y^2 = D: %d"
          % (K, AL, e3, deg, sqf, irr, (deg - 2) // 2))
    ok = ok and deg == 2 * K and sqf and irr
    pts = pari.hyperellratpoints(D, H)
    plist = sorted(set((Fraction(int(pari.numerator(P[0])), int(pari.denominator(P[0]))),
                        abs(Fraction(int(pari.numerator(P[1])), int(pari.denominator(P[1]))))) for P in pts))
    print("   3. rational points (c, |y|) of naive height <= %d (computed (PARI)): %s"
          % (H, [(str(c), str(y)) for c, y in plist]))
    good = [(c, y) for c, y in plist if -1 < c < 1 and is_sq((1 - c) / 2) and is_sq((1 + c) / 2) and is_sq(y / 3)]
    print("      of these, with -1 < c < 1 and (1-c)/2, (1+c)/2, y/3 squares: %d" % len(good))
    ok = ok and not good and all(c in (-1, 0, 1, Fraction(1, 2), Fraction(-1, 2)) for c, y in plist)
    for tw in ("1", "2*(1-x)", "2*(1+x)", "(1-x^2)"):
        F = D * pari(tw)
        gen = (int(pari.poldegree(F)) - 1) // 2
        res = []
        for ell in (7, 13):
            good_red = pari.Mod(pari.poldisc(F), ell) != 0
            cp = pari.hyperellcharpoly(pari.Mod(F, ell))
            res.append((ell, bool(good_red), int(pari.poldegree(cp)), bool(pari.polisirreducible(cp))))
        simple = any(g and d == 2 * gen and i for (_, g, d, i) in res)
        print("   4. y^2 = %s * D: genus %d; (prime, good reduction, degree of Frobenius polynomial, irreducible): %s"
              % (tw, gen, res))
        print("      Jacobian simple over Q (computed (PARI)): %s" % simple)
        ok = ok and simple
nfam = nred = 0
for K in range(2, 17):
    for AL in range(1, K):
        for e1 in (1, -1):
            for e3 in (1, -1):
                P = pari("(%d)*x^%d + (%d)*x^%d + 1" % (e1, 2 * K, e3, K + AL))
                Ps = pari("x^%d + (%d)*x^%d + (%d)" % (2 * K, e3, K - AL, e1))
                Q = P / pari.gcd(P, Ps)
                nfam += 1
                if len(pari.factor(Q)[0]) != 1 or len(pari.nffactor(pari("y^2+1"), Q)[0]) != 1:
                    nred += 1
print("5. families with K <= 16: %d; cofactor P/gcd(P, Pstar) reducible over Q or over Q(i): %d (computed (PARI))"
      % (nfam, nred))
ok = ok and nfam == 480 and nred == 0
print("# matches" if ok else "# DIFFERS")
