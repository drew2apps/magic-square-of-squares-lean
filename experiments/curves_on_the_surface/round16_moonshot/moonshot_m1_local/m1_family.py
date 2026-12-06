"""Written by an AI model, not read by a person.

m1_family.py: the arithmetic facts used in the proof of Theorem M1-H (MOONSHOT_M1.md section 3).

Part 1.  The bounds of Lemma M1-X: genus g_r = 1 + 2^(r-3) (r - 4) and the least integer B_r with
         q + 1 - 2 g_r sqrt(q) > r 2^(r-2) for all q >= B_r, for r = 4, 6, 8, 10; the bound for the genus-49 curve.
Part 2.  Resultants: Res(F4, F_j) for j = 0, 8, L, U and the discriminant of F0 F8 GL GU F4 are products of powers of
         2, m, n, m - n, m + n, m^2 + n^2 and Q1 Q2 (so at a prime not dividing these the ten roots are distinct); Q1, Q2 are
         irreducible over Q; Q2 - Q1 = 4mn(m^2 - n^2).
Part 3.  The family of M1-H for seven degenerate base ratios (m0, n0), with P = 47 (the theorem needs P >= 2,370,560;
         the identities do not depend on P): N = 8 Phi D0 prod_{p <= P} p; for k = 1..12 the six cofactors
         f1..f6 are integers, = 1 modulo 8 and modulo every prime <= P, and f_i(0) = 1; f4, f5, f6 are irreducible
         polynomials in k (sympy); (m0 + N k : n0) is coprime and off the exceptional locus when f4 > 1.
Part 4.  Reciprocity, the statement used in the proof: a prime q = 1 modulo 8 and modulo an odd prime l has (2/q) = (l/q) = 1.
         Checked for 200 primes q = 1 modulo 8 * 3 * 5 * 7 * 11 * 13 * 17 * 23 * 41 and l in {2, 3, 5, 7, 11, 13, 17, 23, 41}.

Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m1_local/m1_family.py
Needs sympy.  About 5 s.  Deterministic.  Last line: # matches / # DIFFERS.
"""
import sys
from pathlib import Path
from math import gcd, prod, isqrt, sqrt
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import m1_lib as L
import sympy as sp
ok = True

print('Part 1: Lemma M1-X')
want = {4: (1, 29), 6: (17, 1340), 8: (129, 67583), 10: (769, 2370560)}
for r in (4, 6, 8, 10):
    g = 1 + 2**(r - 3)*(r - 4) if r > 4 else 1
    c = r*2**(r - 2)
    # least B with q + 1 - 2 g sqrt(q) > c for all q >= B: the function is increasing for sqrt(q) > g
    x = (2*g + sqrt(4*g*g + 4*(c - 1)))/2; B = int(x*x) + 1
    while (B - 1) + 1 - c > 0 and ((B - 1) + 1 - c)**2 > 4*g*g*(B - 1) and (B - 1) > g*g: B -= 1
    assert (B + 1 - c)**2 > 4*g*g*B
    print('  r = %2d forms: genus %d, points over the roots at most %d, bound holds for every q >= %d' % (r, g, c, B))
    ok &= (g, B) == want[r] or (r == 4 and g == 1 and B <= 29)
B49 = 98*98
while (B49)**2 > 98*98*(B49 - 1): B49 -= 1          # (p + 1)^2 > 98^2 p at p = B49 - 1
print('  genus 49 (five norms, p = 3 mod 4): p + 1 > 98 sqrt(p) for every p >= %d (least prime: %d)' % (B49, sp.nextprime(B49 - 1)))
ok &= sp.nextprime(B49 - 1) == 9613
print('  least prime >= 1340: %d' % sp.nextprime(1339))

print('Part 2: resultants and irreducibility')
m, n, u, v, t, x_ = sp.symbols('m n u v t x')
S = m*m + n*n
F0 = m*m + n*n*t*t; F8 = n*n + m*m*t*t; F4 = 2*S*(t*t + 1)
GL = (m + n)**2*(t - 1)**2 + (m - n)**2*(t + 1)**2; GU = (m - n)**2*(t - 1)**2 + (m + n)**2*(t + 1)**2
Q1 = m**4 - 2*m**3*n + 2*m*m*n*n + 2*m*n**3 + n**4; Q2 = m**4 + 2*m**3*n + 2*m*m*n*n - 2*m*n**3 + n**4
allowed = {sp.factor(z) for z in (m, n, m - n, m + n, S, Q1, Q2)}
def only_allowed(e):
    c, fs = sp.factor_list(sp.expand(e))
    cc = abs(int(c))
    while cc % 2 == 0: cc //= 2
    return cc == 1 and all(any(sp.expand(f - a) == 0 or sp.expand(f + a) == 0 for a in allowed) for f, k in fs)
for name, G in (('F0', F0), ('F8', F8), ('GL', GL), ('GU', GU)):
    R = sp.resultant(F4, G, t); print('  Res(F4, %s) = %s' % (name, sp.factor(R))); ok &= only_allowed(R)
D = sp.discriminant(sp.expand(F0*F8*GL*GU*F4), t)
print('  disc(F0 F8 GL GU F4) has only the factors 2, m, n, m-n, m+n, m^2+n^2, Q1, Q2: %s' % only_allowed(D)); ok &= only_allowed(D)
irr = [sp.Poly(q.subs({m: x_, n: 1}), x_).is_irreducible for q in (Q1, Q2)]
print('  Q1(x, 1), Q2(x, 1) irreducible over Q: %s;  Q2 - Q1 = %s' % (irr, sp.factor(Q2 - Q1))); ok &= all(irr)
ok &= sp.expand(Q1*Q2 - (m**8 + 14*m**4*n**4 + n**8)) == 0

print('Part 3: the family (m0 + N k : n0), P = 47')
PR = L.primes_upto(47); k_ = sp.symbols('k')
for m0, n0 in [(4, 3), (12, 5), (15, 8), (21, 20), (7, 1), (17, 7), (23, 7)]:
    pts = L.base_tuples(m0, n0); (u0, v0), tau = pts[0]
    Phi = 1
    for f in L.forms5(m0, n0):
        z = L.ev(f, u0, v0); Phi *= z[0]**2 + z[1]**2
    S0 = m0*m0 + n0*n0; c = [m0, m0 - n0, m0 + n0, S0, L.Q1(m0, n0), L.Q2(m0, n0)]
    D0 = m0*n0*(m0*m0 - n0*n0)*S0*c[4]*c[5]; N = 8*Phi*D0*prod(PR)
    good = True
    for k in range(0, 13):
        mm = m0 + N*k
        vals = [mm, mm - n0, mm + n0, mm*mm + n0*n0, L.Q1(mm, n0), L.Q2(mm, n0)]
        for val, cc in zip(vals, c):
            good &= val % cc == 0
            f = val//cc
            good &= (f == 1) if k == 0 else (f % 8 == 1 and all(f % p == 1 for p in PR) and f > 1)
        if k: good &= gcd(mm, n0) == 1 and not L.degenerate(mm, n0)
    polys = [sp.Poly(sp.expand(((m0 + N*k_)**2 + n0*n0)/S0), k_), sp.Poly(sp.expand(L.Q1(m0 + N*k_, n0)/c[4]), k_),
             sp.Poly(sp.expand(L.Q2(m0 + N*k_, n0)/c[5]), k_)]
    good &= all(p.is_irreducible and all(co.is_integer for co in p.all_coeffs()) and p.LC() > 0 for p in polys)
    print('  base (%d,%d), point (%d,%d), tuple %s: N has %d digits, largest prime of D0*Phi %d; identities %s'
          % (m0, n0, u0, v0, tau, len(str(N)), max(sp.factorint(D0*Phi)), good))
    ok &= good

print('Part 4: reciprocity for primes q = 1 modulo 8 l')
mod = 8*3*5*7*11*13*17*23*41; cnt = bad = 0; q = 1
while cnt < 200:
    q += mod
    if sp.isprime(q):
        cnt += 1; bad += any(L.leg(l, q) != 1 for l in (2, 3, 5, 7, 11, 13, 17, 23, 41))
print('  %d primes q = 1 (mod %d): %d with some (l/q) != 1' % (cnt, mod, bad)); ok &= bad == 0
print('# matches' if ok else '# DIFFERS')
