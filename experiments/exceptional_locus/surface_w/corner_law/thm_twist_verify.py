# Written with Claude (an AI model). push4_twist step 2: the two global filters transported to W_k, checked by point
# counts at split primes p (i -> iota mod p, pi -> pi mod p).
#  (1d^k) D_d^k : d y^2 = Z1 Z2 = s1^2 pi^2 U^4 - s2^2 conj(pi)^2 V^4   has Jacobian E_{d m k} (m = s1 s2) over Q(i):
#         #D(F_p) = p + 1 - a_p(E_{core(d m k)}).
#  (T^k)  D'_f^k: f y^2 = Z3 Z4 = [ab(pi^2 U^4 + conj(pi)^2 V^4) + i(a^2 - b^2) k U^2 V^2]/2 has Jacobian isogenous
#         to F_T^{(f k)}, F_T: y^2 = x(x - b^2)(x + a^2) (a = s1+s2, b = s1-s2):  #D'(F_p) = p + 1 - a_p(F_T^{(fk)}).
#  Also: Z3 Z4 identity (sympy) and the wrong twists F_T^{(f)} and E_{core(d m)} separated.
# Release 0.9.2 (R092): point counts at split primes for the twisted filters: #D_d^k(F_p) = p + 1 - a_p(E_core(dmk))
# (Theorem 1(d)^k) and the twisted Jacobian of Z3 Z4, the untwisted curves separated (thm_twist_verify_out.txt; it
# imports twist_sel.py, hence its place here). Supports the LEDGER row "Theorem 1(d) and 1(d)^k" (section "The surface
# W", tier D); README: experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import sys, random, math
sys.path.insert(0, '.')
import cypari2
pari = cypari2.Pari(); pari.allocatemem(400*10**6)
from twist_sel import pi_of_k, fibre_T
from sympy import primerange, sqrt_mod, legendre_symbol, factorint
import sympy as sp
random.seed(2026)

# symbolic Z3 Z4 with S = pi U^2, conj S = conj(pi) V^2
s1, s2, U, V, P, Pb = sp.symbols('s1 s2 U V P Pb')
I = sp.I
a = s1 + s2; b = s1 - s2
S = P*U**2; Sb = Pb*V**2
Z3 = (b*S + I*a*Sb)/(1+I); Z4 = (a*S - I*b*Sb)/(1-I)
lhs = sp.expand(Z3*Z4); rhs = sp.expand((a*b*(P**2*U**4 + Pb**2*V**4) + I*(a**2-b**2)*P*Pb*U**2*V**2)/2)
print('Z3 Z4 identity:', sp.simplify(lhs - rhs) == 0)
Z1 = s1*S + s2*Sb; Z2 = s1*S - s2*Sb
print('Z1 Z2 identity:', sp.expand(Z1*Z2 - (s1**2*P**2*U**4 - s2**2*Pb**2*V**4)) == 0)

def core(n):
    n = abs(n); r = 1
    for q, e in factorint(n).items():
        if e % 2: r *= q
    return r

def count_quartic(coeffs, p):
    """#C(F_p) for y^2 = c4 x^4 + c2 x^2 + c0 (smooth model), or None if singular."""
    c4, c2, c0 = [c % p for c in coeffs]
    x = sp.symbols('x')
    disc = (c4*c0 % p) * ((c2*c2 - 4*c4*c0) % p) % p
    if c4 == 0 or c0 == 0 or disc == 0: return None
    tot = 0
    for t in range(p):
        v = (c4*pow(t, 4, p) + c2*t*t + c0) % p
        tot += 1 if v == 0 else (2 if pow(v, (p-1)//2, p) == 1 else 0)
    tot += 2 if pow(c4, (p-1)//2, p) == 1 else 0
    return tot

def ap(E, p): return int(pari.ellap(E, p))

agree = dis = 0; wrong_sep = 0; wrong_tot = 0
agreeT = disT = 0; wrongT_sep = 0; wrongT_tot = 0
for trial in range(24):
    k = random.choice([5233, 2753, 3761, 12377, 17*41, 73])
    pi = pi_of_k(k)
    r = random.randint(1, 30); s = random.randint(-r+1, r-1)
    if math.gcd(r, s) != 1 or (r - s) % 2 == 0: continue
    S1, S2 = fibre_T(pi, r, s); A, B = S1+S2, S1-S2; m = S1*S2
    for d in random.sample([1, 2, 3, 5, 7, 13, 17, 41, 6, 10, 2*13, 89], 4):
        n = core(d*m*k); E = pari.ellinit([0, 0, 0, -n*n, 0]); Ew = pari.ellinit([0, 0, 0, -core(d*m)**2, 0])
        F = pari.ellinit([0, (A*A - B*B)*d*k, 0, -(A*A)*(B*B)*(d*k)**2, 0])     # x(x - dk b^2)(x + dk a^2)
        Fw = pari.ellinit([0, (A*A - B*B)*d, 0, -(A*A)*(B*B)*d*d, 0])
        sepE = False; sepF = False; bad_here = 0
        for p in primerange(13, 260):
            if p % 4 != 1 or (2*k*d*m*A*B*(A*A+B*B)) % p == 0: continue
            io = int(sqrt_mod(-1, p))
            for iota in (io, p - io):
                pim = (pi[0] + iota*pi[1]) % p; pibm = (pi[0] - iota*pi[1]) % p
                # D_d: d y^2 = s1^2 pi^2 U^4 - s2^2 pib^2 V^4  ->  y'^2 = d s1^2 pi^2 x^4 - d s2^2 pib^2  (y' = d y)
                c = count_quartic((d*S1*S1*pim*pim, 0, -d*S2*S2*pibm*pibm), p)
                if c is not None:
                    if c == p + 1 - ap(E, p): agree += 1
                    else: dis += 1; bad_here += 1
                    if c != p + 1 - ap(Ew, p): sepE = True
                # D'_f: f y^2 = [ab(pi^2 U^4 + pib^2 V^4) + i(a^2-b^2) k U^2 V^2]/2
                inv2 = pow(2, -1, p)
                c4 = d*A*B*pim*pim*inv2; c2 = d*iota*(A*A - B*B)*k*inv2; c0 = d*A*B*pibm*pibm*inv2
                c = count_quartic((c4, c2, c0), p)
                if c is not None:
                    if c == p + 1 - ap(F, p): agreeT += 1
                    else: disT += 1
                    if c != p + 1 - ap(Fw, p): sepT = True; sepF = True
        wrong_tot += 1; wrong_sep += sepE; wrongT_tot += 1; wrongT_sep += sepF
print('(1d^k) #D_d^k(F_p) = p+1-a_p(E_core(dmk)): agree', agree, 'disagree', dis,
      '; wrong curve E_core(dm) separated on', wrong_sep, 'of', wrong_tot)
print('(T^k)  #D\'_f^k(F_p) = p+1-a_p(F_T^(fk)): agree', agreeT, 'disagree', disT,
      '; wrong twist F_T^(f) separated on', wrongT_sep, 'of', wrongT_tot)
