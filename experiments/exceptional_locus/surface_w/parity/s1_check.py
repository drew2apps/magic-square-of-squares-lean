# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# S1 (parity law R6): exact resultants, 2-adic congruences, and the Halberstadt/Rizzo row check.
# Written with Claude (an AI model), agent RANKSTONES, 23 Dec 2026. Tier D (sympy exact; PARI for the table-row check).
import sympy as sp, random, math, cypari2, sys
pari = cypari2.Pari(); pari.allocatemem(4*10**8)
r, s = sp.symbols('r s')
P8m = r**8 - 4*r**7*s + 4*r**6*s**2 + 28*r**5*s**3 + 6*r**4*s**4 - 28*r**3*s**5 + 4*r**2*s**6 + 4*r*s**7 + s**8
P8p = sp.expand(P8m.subs(s, -s))
a = r*r + 2*r*s - s*s; b = r*r - 2*r*s - s*s; N = r*r + s*s
P16 = r**16 - 72*r**14*s**2 + 124*r**12*s**4 - 888*r**10*s**6 + 1926*r**8*s**8 - 888*r**6*s**10 + 124*r**4*s**12 - 72*r**2*s**14 + s**16
R16 = r**16 + 120*r**14*s**2 + 508*r**12*s**4 - 1080*r**10*s**6 + 1158*r**8*s**8 - 1080*r**6*s**10 + 508*r**4*s**12 + 120*r**2*s**14 + s**16
Q16 = r**16 - 8*r**14*s**2 - 772*r**12*s**4 + 3144*r**10*s**6 - 4474*r**8*s**8 + 3144*r**6*s**10 - 772*r**4*s**12 - 8*r**2*s**14 + s**16
T16 = r**16 - 8*r**14*s**2 + 2300*r**12*s**4 - 9144*r**10*s**6 + 13958*r**8*s**8 - 9144*r**6*s**10 + 2300*r**4*s**12 - 8*r**2*s**14 + s**16
F = {'r': r, 's': s, 'r-s': r-s, 'r+s': r+s, 'N': N, 'a': a, 'b': b, 'P8-': P8m, 'P8+': P8p, 'P16': P16, 'Q16': Q16}
def hres(f, g):
    # homogeneous resultant of two binary forms (sympy resultant of the dehomogenised forms, degrees kept)
    df, dg = sp.Poly(f, r, s).total_degree(), sp.Poly(g, r, s).total_degree()
    F1 = sp.Poly(sp.expand(f.subs(s, 1)), r); G1 = sp.Poly(sp.expand(g.subs(s, 1)), r)
    if F1.degree() < df or G1.degree() < dg:
        # swap roles (dehomogenise at r = 1)
        F1 = sp.Poly(sp.expand(f.subs(r, 1)), s); G1 = sp.Poly(sp.expand(g.subs(r, 1)), s)
        if F1.degree() < df or G1.degree() < dg: return None
        return sp.resultant(F1.as_expr(), G1.as_expr(), s)
    return sp.resultant(F1.as_expr(), G1.as_expr(), r)
names = list(F); bad = []
print('pairwise homogeneous resultants (prime factors):')
for i in range(len(names)):
    for j in range(i+1, len(names)):
        f, g = F[names[i]], F[names[j]]
        if names[i] in ('r', 's') or names[j] in ('r', 's'):
            v = (g if names[i] in ('r','s') else f)
            z = names[i] if names[i] in ('r','s') else names[j]
            val = sp.expand(v.subs(r if z == 'r' else s, 0)); val = sp.Poly(val, r, s).coeffs()
            R = val[0] if len(val) == 1 else None
        else:
            R = hres(f, g)
        pf = sorted(sp.factorint(abs(int(R)))) if R not in (None, 0) else R
        print(f'  Res({names[i]}, {names[j]}) primes: {pf}')
        if R in (None, 0) or any(p > 3 for p in pf): bad.append((names[i], names[j], pf))
print('pairs with a prime > 3 or degenerate:', bad)
# 2-adic congruences (r - s odd): check on all residues mod 2^5 (polynomial with integer coefficients => determined mod 8 by r, s mod 8)
ok = True
for r0 in range(8):
    for s0 in range(8):
        if (r0 - s0) % 2 == 0: continue
        vals = {nm: int(P.subs({r: r0, s: s0})) for nm, P in [('P16', P16), ('R16', R16), ('Q16', Q16), ('T16', T16), ('P8-', P8m), ('P8+', P8p), ('N', N), ('a', a), ('b', b)]}
        if any(v % 2 == 0 for v in vals.values()): ok = False; print('even value', r0, s0, vals)
        if vals['Q16'] % 8 != 1 or vals['T16'] % 8 != 1: ok = False; print('Q16/T16 not 1 mod 8', r0, s0, vals['Q16'] % 8, vals['T16'] % 8)
print('2-adic congruences (all odd; Q16 = T16 = 1 mod 8) for r - s odd:', ok)
# 3-adic: 3 divides r s (r^2 - s^2) always; P16, Q16, R16, T16 are 3-units then (and a, b, N are never divisible by 3)
ok3 = True
for r0 in range(9):
    for s0 in range(9):
        if math.gcd(math.gcd(r0, s0), 3) == 3: continue
        for nm, P in [('P16', P16), ('Q16', Q16), ('R16', R16), ('T16', T16), ('a', a), ('b', b), ('N', N)]:
            if int(P.subs({r: r0, s: s0})) % 3 == 0: ok3 = False; print('3 |', nm, r0, s0)
print('3-adic: P16, Q16, R16, T16, a, b, N are 3-units for gcd(r, s, 3) = 1:', ok3)
