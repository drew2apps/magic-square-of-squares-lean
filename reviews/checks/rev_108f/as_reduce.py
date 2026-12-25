# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); a program of the review rev_108f. INT094 added this line and made the machine paths relative; nothing else changed.
# rev_108f: independent check of Lemma P2-3(a)-(c): explicit Artin-Schreier reduction of y^2 = 1 + x^4 at the
# type-II point zeta_{x0, 2^-1/2}, x0^4 = 3 + 2i (claimed to lie over xi_X = zeta_{c,1/4}, v_2(c - (3+2i)) = 2).
# Written with Claude (an AI model), reviewer rev_108f, 23 Dec 2026. Own code; no import of p2proof/b1.
# Substitution x = x0 + (1+i) z, y = A(z) + 2 A0 w, A = A0 + a1 z + a2 z^2, A0^2 = 1 + x0^4 = 4 + 2i,
# a1 = 2 pi x0^3 / A0, a2 = 2 i u, u = x0^2 (7 - i) / (5 A0)  (hand derivation in the report).
# Then w^2 + (A/A0) w = B(z) := (f(x0 + pi z) - A^2) / (4 A0^2); claim: all coefficients 2-integral, A/A0 = 1 mod m,
# v(b3) = 0 => reduction w^2 + w = cubic (+ square) => genus 1.
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
# tower Q(i) -> x0 -> A0, absolute field
I_ = pari('varhigher("ii")')
P1 = pari('x^8 - 6*x^4 + 13')        # x0^8 - 6 x0^4 + 13 = 0  <=> x0^4 = 3 +- 2i
assert pari.polisirreducible(P1)
# in Q(x0): i = (x0^4 - 3)/2
nf1 = pari.nfinit([P1, [2]])
x0 = pari('Mod(x, x^8 - 6*x^4 + 13)'); ii = (x0**4 - 3)/2
assert pari.lift(ii**2 + 1) == 0
c0 = 1 + x0**4                       # = 4 + 2i
yv = pari('varhigher("yy")')
r2 = pari.rnfequation(nf1, yv**2 - pari.lift(c0), 1)
P, xexp, k = r2[0], pari.lift(r2[1]), int(r2[2])
P = pari.substpol(P, yv, pari('x'))
xexp = pari.substpol(xexp, yv, pari('x'))
print('absolute degree', pari.poldegree(P))
nf = pari.nfinit([P, [2, 3, 5, 13]])
M = lambda e: pari.Mod(e, P)
X0 = M(xexp); A0 = M(pari('x')) - k*X0      # A0 = y - k*x0 root of y^2 = c0
I = (X0**4 - 3)/2
assert pari.lift(I**2 + 1) == 0 and pari.lift(A0**2 - (1 + X0**4)) == 0
pr = pari.idealprimedec(nf, 2)
print('primes above 2: e,f =', [(int(p[2]), int(p[3])) for p in pr])
def v2(a, p):
    a = pari.lift(a)
    if a == 0: return 'inf'
    return pari.idealval(nf, a, p) / pari(p[2]) / 1   # v_2 normalised with v_2(2) = e/e = 1... (divide by e)
pi = 1 + I
a1 = 2*pi*X0**3/A0; u = X0**2*(7 - I)/(5*A0); a2 = 2*I*u
c = [1 + X0**4, 4*pi*X0**3, 6*pi**2*X0**2, 4*pi**3*X0, pi**4]       # f(x0 + pi z) coefficients
Acoef = [A0, a1, a2]
A2 = [Acoef[0]**2, 2*Acoef[0]*Acoef[1], Acoef[1]**2 + 2*Acoef[0]*Acoef[2], 2*Acoef[1]*Acoef[2], Acoef[2]**2]
lam2 = 4*A0**2
B = [(c[j] - A2[j])/lam2 for j in range(5)]
for p in pr:
    e = int(p[2])
    vv = lambda a: (pari.idealval(nf, pari.lift(a), p)/e if pari.lift(a) != 0 else 'inf')
    print('prime e=%d f=%d' % (e, int(p[3])))
    print('  v2(A0)=%s v2(a1/A0)=%s v2(a2/A0)=%s' % (vv(A0), vv(a1/A0), vv(a2/A0)))
    print('  v2(B_j) j=0..4:', [str(vv(b)) for b in B])
    print('  v2(u^2-1)=%s  v2(u - r)=0 by construction' % vv(u**2 - 1))
    # sanity: v_2(c - (3+2i)) cannot be computed here (c irrational) - but genus-1 point is unique, so this suffices
