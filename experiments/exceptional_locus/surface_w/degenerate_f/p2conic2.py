# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# Rational points Y on C': w^2 = 4a^2b^2 Y^4 + 4(a^4+b^4) Y^2 + 4a^2b^2 (the quotient H_f/(x -> -x), X = x^4 = Y^2), from the
# group law (Washington's map at Y = 0). A point gives (X, w) = (Y^2, w) on the conic, with x = sqrt(Y): a point of Y_f whose
# Galois orbit (over Q(i)) is closed under x -> -x only, so Psi_i is not forced to 0.
# Written with Claude (an AI model), agent B1. Tier D.
import sys, cypari2
from fractions import Fraction as F
pari = cypari2.Pari()
def points(r, s, nmax=6):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2
    q = 2*a*b; c = 4*(a**4 + b**4); A = 4*a*a*b*b      # w^2 = A Y^4 + c Y^2 + q^2
    a2 = pari(c); a4 = -4*q*q*A; a6 = a2*a4
    E = pari.ellinit([0, a2, 0, a4, a6])
    def fwd(Y, w):
        X = (2*q*(w + q))/pari(Y)**2
        Yw = (4*q*q*(w + q) + 2*q*(c*pari(Y)**2))/pari(Y)**3
        return [X, Yw]
    def back(P):
        X, Yw = P
        u = (2*q*(X + c))/Yw            # Washington inverse with d = 0
        w = -q + u*(u*X)/(2*q)
        return u, w
    gens = [fwd(1, 2*(a*a + b*b)), fwd(1, -2*(a*a + b*b))]
    for P in gens: assert pari.ellisoncurve(E, P)
    out = set()
    for i in range(-nmax, nmax + 1):
        for j in range(-nmax, nmax + 1):
            P = pari.elladd(E, pari.ellmul(E, gens[0], i), pari.ellmul(E, gens[1], j))
            if len(P) == 1 or P[1] == 0: continue
            try: Y, w = back(list(P))
            except Exception: continue
            Yq = F(int(pari.numerator(Y)), int(pari.denominator(Y)))
            if Yq != 0 and abs(Yq) != 1:
                wq = F(int(pari.numerator(w)), int(pari.denominator(w)))
                assert wq*wq == A*Yq**4 + c*Yq**2 + q*q
                out.add((Yq, wq))
    return sorted(out, key=lambda t: max(abs(t[0].numerator), t[0].denominator))
if __name__ == '__main__':
    r, s = int(sys.argv[1]), int(sys.argv[2])
    def v2(z):
        n, d = z.numerator, z.denominator; v = 0
        while n % 2 == 0: n //= 2; v += 1
        while d % 2 == 0: d //= 2; v -= 1
        return v
    for Y, w in points(r, s)[:12]:
        print(Y, w, 'v2(Y^2+1) =', v2(Y*Y + 1))
