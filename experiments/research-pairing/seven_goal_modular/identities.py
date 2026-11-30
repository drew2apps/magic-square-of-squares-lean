"""Written by an AI model, not read by a person.

Exact checks of the identities of MODULAR.md, section 1 (families K = 5, 6; AL = K - 1; e1 = +1; a = e3 = +-1).

 (T1)   U = pi^{4K-2} (pi^2 + a pibar^2) + pibar^{4K},   pi^2 + pibar^2 = 2 Re(pi^2),  pi^2 - pibar^2 = 2 i Im(pi^2)
 (T1*)  Ubar = a pibar^{4K-2} (pi^2 + a pibar^2) + pi^{4K}
 (N1)   |U|^2 - p^{4K} =  8 Re(pi^2) Re(pi^{4K}) Re(pi^{4K-2})     (a = +1)
        |U|^2 - p^{4K} = -8 Im(pi^2) Re(pi^{4K}) Im(pi^{4K-2})     (a = -1)
 (I)    Im U = a p^2 Im(pi^{4K-4})
 coprimality: gcd(Re(pi^2), p) = 1, Re(pi^2) odd, 4 | Im(pi^2), gcd(Im(pi^2), p) = 1.
Then (PARI): T(z) = z^{4K} + a z^{4K-2} + 1 is irreducible over Q, Q(i), Q(zeta_8), Q(zeta_12), Q(zeta_24);
P(w) = w^{2K} + a w^{2K-1} + 1 has a factorisation pattern modulo a prime with exactly one factor of degree 7 and
no other degree divisible by 7 (so its Galois group contains a 7-cycle), and its discriminant is not a square.

Run from the repository root:  python3 -I experiments/research-pairing/seven_goal_modular/identities.py
"""
import sys
from math import gcd, isqrt
from pathlib import Path

import cypari2

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "hourglass_long_shots"))
import lslib  # noqa: E402

pari = cypari2.Pari()
pari.allocatemem(10 ** 9, silent=True)
print("Written by an AI model, not read by a person.  Output of identities.py")
ok = True
G = lslib

ncase = nbad = 0
for K in (5, 6):
    for a in (1, -1):
        for p in G.primes_1mod4(3000):
            m, n = G.gauss_prime(p)
            for X in ((m, n), (m, -n), (n, m), (-n, m)):
                Xb = G.gconj(X)
                U = G.U_value(K, K - 1, 1, a, X)
                x2, xb2 = G.gpow(X, 2), G.gpow(Xb, 2)
                s = (x2[0] + a * xb2[0], x2[1] + a * xb2[1])              # pi^2 + a pibar^2
                t1 = G.gmul(G.gpow(X, 4 * K - 2), s)
                b = G.gpow(Xb, 4 * K)
                good = (U == (t1[0] + b[0], t1[1] + b[1]))
                t1s = G.gmul(G.gpow(Xb, 4 * K - 2), s)
                bs = G.gpow(X, 4 * K)
                good &= (G.gconj(U) == (a * t1s[0] + bs[0], a * t1s[1] + bs[1]))
                re2, im2 = x2
                good &= (s == ((2 * re2, 0) if a == 1 else (0, 2 * im2)))
                big, bigm = G.gpow(X, 4 * K), G.gpow(X, 4 * K - 2)
                lhs = G.gnorm(U) - p ** (4 * K)
                rhs = 8 * re2 * big[0] * bigm[0] if a == 1 else -8 * im2 * big[0] * bigm[1]
                good &= (lhs == rhs)
                good &= (U[1] == a * p * p * G.gpow(X, 4 * K - 4)[1])
                good &= (gcd(re2, p) == 1 and re2 % 2 == 1 and im2 % 4 == 0 and gcd(im2, p) == 1)
                ncase += 1
                nbad += (not good)
print(f"identities (T1), (T1*), (N1), (I) and the coprimality facts: {ncase} cases "
      f"(K = 5, 6; a = +-1; Gaussian primes above p < 3000, 4 orientations); failures: {nbad}")
ok &= (nbad == 0)

fields = (("Q(i)", "y^2+1"), ("Q(zeta_8)", "y^4+1"), ("Q(zeta_12)", "y^4-y^2+1"), ("Q(zeta_24)", "polcyclo(24,y)"))
for K in (5, 6):
    for a in (1, -1):
        T = f"x^{4 * K}+({a})*x^{4 * K - 2}+1"
        irr = [bool(pari(f"polisirreducible({T})"))]
        for name, pol in fields:
            irr.append(int(pari(f"matsize(nffactor(nfinit({pol}),{T}))[1]")) == 1)
        P = f"x^{2 * K}+({a})*x^{2 * K - 1}+1"
        seven = None
        r = 3
        while seven is None and r < 5000:
            r = int(pari.nextprime(r + 1))
            if int(pari(f"poldisc({P})")) % r == 0:
                continue
            degs = [int(d) for d in pari(f"my(f=factormod({P},{r})); vector(matsize(f)[1], i, poldegree(f[i,1]))")]
            if degs.count(7) == 1 and all(d % 7 for d in degs if d != 7):
                seven = (r, sorted(degs))
        sq = bool(pari(f"issquare(poldisc({P}))"))
        irrP = bool(pari(f"polisirreducible({P})"))
        print(f"K = {K}, a = {a:+d}: T irreducible over Q and the 4 fields: {all(irr)};  P irreducible over Q: {irrP}; "
              f"degrees of P modulo {seven[0]}: {seven[1]}; disc(P) a square: {sq}")
        ok &= (all(irr) and irrP and seven is not None and not sq)
print("# matches" if ok else "# DIFFERS")
