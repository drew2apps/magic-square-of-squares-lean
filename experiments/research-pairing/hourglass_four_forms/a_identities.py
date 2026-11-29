"""Written by an AI model, not read by a person.

Task (A): exact checks of Claims 1-2 of the brief and of the corrections in FOUR_FORMS.md sections 1-3.
Run from the repository root:  python3 -I experiments/research-pairing/hourglass_four_forms/a_identities.py
Uses sympy (symbolic identities) and exact integer/rational arithmetic; no PARI except squarefree parts (dplib.sqf).
"""
import sys, pathlib, random
from fractions import Fraction as Fr
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sympy as sp
from dplib import (gmul, gconj, gnorm, gpow, gprime, primes_1mod4, issq, issq_q, ABd, curves, trivial_xi, on_DP, sqf)

ok = True
def check(name, cond, extra=''):
    global ok
    print(('ok   ' if cond else 'FAIL ')+name+((' : '+extra) if extra else ''))
    ok = ok and bool(cond)

# ------------------------------------------------------------------ 1. symbolic identities (Claim 1)
P1, P2, Q1, Q2, xi, t = sp.symbols('P1 P2 Q1 Q2 xi t')
I = sp.I
P = P1+I*P2; Q = Q1+I*Q2; Pc = P1-I*P2; Qc = Q1-I*Q2
Ga = sp.expand(P*Q); Gb = sp.expand(P*Qc)
def im(z): return sp.expand((z-sp.expand(z.subs(I, -I)))/(2*I))
def re(z): return sp.expand((z+sp.expand(z.subs(I, -I)))/2)
a = im(sp.expand(Ga**2)); b = im(sp.expand(Gb**2))
NP = P1**2+P2**2; NQ = Q1**2+Q2**2
A = NP+4*P1*P2; B = NP-4*P1*P2
check('N(G_a) = N(G_b) = N(P)N(Q)', sp.expand(re(Ga)**2+im(Ga)**2-NP*NQ) == 0 and sp.expand(re(Gb)**2+im(Gb)**2-NP*NQ) == 0)
check('e^2 +- a = (Re G_a +- Im G_a)^2', sp.expand(NP*NQ+a-(re(Ga)+im(Ga))**2) == 0 and sp.expand(NP*NQ-a-(re(Ga)-im(Ga))**2) == 0)
check('a + b = 2 Im(P^2) Re(Q^2) = 4 P1 P2 (Q1^2-Q2^2)', sp.expand(a+b-4*P1*P2*(Q1**2-Q2**2)) == 0)
check('a - b = 2 Re(P^2) Im(Q^2)', sp.expand(a-b-2*(P1**2-P2**2)*2*Q1*Q2) == 0)
check('e^2 + (a+b) = A Q1^2 + B Q2^2', sp.expand(NP*NQ+(a+b)-(A*Q1**2+B*Q2**2)) == 0)
check('e^2 - (a+b) = B Q1^2 + A Q2^2', sp.expand(NP*NQ-(a+b)-(B*Q1**2+A*Q2**2)) == 0)
s3 = sp.sqrt(3)
check('A = Norm(P1 + (2+sqrt3)P2), B = Norm(P1 - (2+sqrt3)P2)',
      sp.expand((P1+(2+s3)*P2)*(P1+(2-s3)*P2)-A) == 0 and sp.expand((P1-(2+s3)*P2)*(P1-(2-s3)*P2)-B) == 0)
# companion: c = a - b with u = Q1+Q2, v = Q1-Q2, A' = N + 2Re(P^2), B' = N - 2Re(P^2)
u = Q1+Q2; v = Q1-Q2; Ap = NP+2*(P1**2-P2**2); Bp = NP-2*(P1**2-P2**2)
check("2(e^2 + (a-b)) = A' u^2 + B' v^2,  2(e^2 - (a-b)) = B' u^2 + A' v^2,  2 N(Q) = u^2 + v^2",
      sp.expand(2*(NP*NQ+(a-b))-(Ap*u**2+Bp*v**2)) == 0 and sp.expand(2*(NP*NQ-(a-b))-(Bp*u**2+Ap*v**2)) == 0
      and sp.expand(2*NQ-u**2-v**2) == 0)
# companion = D_{(1+i)P}:  A((1+i)P) = 2A'(P), B((1+i)P) = 2B'(P), N = 2N
R1, R2 = P1-P2, P1+P2
check("A((1+i)P) = 2 A'(P), B((1+i)P) = 2 B'(P)", sp.expand(R1**2+R2**2+4*R1*R2-2*Ap) == 0 and sp.expand(R1**2+R2**2-4*R1*R2-2*Bp) == 0)
# duality: fixing Q.  e^2 +- (a+b) in the variables U = P1+P2, V = P1-P2 with A'(Q), B'(Q)
U = P1+P2; V = P1-P2; ApQ = NQ+2*(Q1**2-Q2**2); BpQ = NQ-2*(Q1**2-Q2**2)
check("duality: 2(e^2 + (a+b)) = A'(Q) U^2 + B'(Q) V^2 and 2(e^2 - (a+b)) = B'(Q) U^2 + A'(Q) V^2 (U,V = P1+-P2)",
      sp.expand(2*(NP*NQ+(a+b))-(ApQ*U**2+BpQ*V**2)) == 0 and sp.expand(2*(NP*NQ-(a+b))-(BpQ*U**2+ApQ*V**2)) == 0)
# Claim 3 point xi = 3
check('3A + B = (2(P1+P2))^2, 3B + A = (2(P1-P2))^2', sp.expand(3*A+B-4*(P1+P2)**2) == 0 and sp.expand(3*B+A-4*(P1-P2)**2) == 0)

# ------------------------------------------------------------------ 2. trivial points (correction to Claim 2)
# xi = (P1/P2)^2 (Q = conj P, a = 0) and xi = (P2/P1)^2 (Q = i conj P ~ b = 0 after the symmetry) lie on D_P.
check('A P1^2 + B P2^2 = (Re P^2 + Im P^2)^2,  B P1^2 + A P2^2 = (Re P^2 - Im P^2)^2',
      sp.expand(A*P1**2+B*P2**2-(P1**2-P2**2+2*P1*P2)**2) == 0 and sp.expand(B*P1**2+A*P2**2-(P1**2-P2**2-2*P1*P2)**2) == 0)
check('for Q = conj(P): a = 0 and b = Im(P^4);  for Q = P: b = 0',
      sp.expand(a.subs({Q1: P1, Q2: -P2}, simultaneous=True)) == 0 and sp.expand(b.subs({Q1: P1, Q2: P2}, simultaneous=True)) == 0)

# ------------------------------------------------------------------ 3. elliptic quotients (symbolic)
d = sp.Symbol('d')
f1, f2, f3, f4 = xi, d*(xi+1), A*xi+B, B*xi+A
X = sp.Symbol('X')
def cub(X, r): return (X-r[0])*(X-r[1])*(X-r[2])
check('E1: X = dA xi:  X(X+dA)(X+dB) = (dA)^2 f1 f2 f3', sp.expand(cub(d*A*xi, (0, -d*A, -d*B))-(d*A)**2*f1*f2*f3) == 0)
check('E2: X = dB xi:  X(X+dA)(X+dB) = (dB)^2 f1 f2 f4 (same Weierstrass equation as E1)',
      sp.expand(cub(d*B*xi, (0, -d*A, -d*B))-(d*B)**2*f1*f2*f4) == 0)
check('E3: X = AB xi:  X(X+A^2)(X+B^2) = (AB)^2 f1 f3 f4', sp.expand(cub(A*B*xi, (0, -A*A, -B*B))-(A*B)**2*f1*f3*f4) == 0)
check('E4: X = dAB xi: (X+dAB)(X+dA^2)(X+dB^2) = (dAB)^2 f2 f3 f4',
      sp.expand(cub(d*A*B*xi, (-d*A*B, -d*A*A, -d*B*B))-(d*A*B)**2*f2*f3*f4) == 0)
check('E5: X = dAB/xi: (X+dAB)(X+dA^2)(X+dB^2) = (dAB)^2 f1 f2 f3 f4 / xi^4 (so E5 = E4)',
      sp.simplify(cub(d*A*B/xi, (-d*A*B, -d*A*A, -d*B*B))-(d*A*B)**2*f1*f2*f3*f4/xi**4) == 0)
# classes: factor-by-factor
check('class on E1 (X, X+dA, X+dB) = (dA f1, A f2, d f3)',
      sp.expand(d*A*xi-d*A*f1) == 0 and sp.expand(d*A*xi+d*A-A*f2) == 0 and sp.expand(d*A*xi+d*B-d*f3) == 0)
check('class on E2 (X, X+dB, X+dA) = (dB f1, B f2, d f4)',
      sp.expand(d*B*xi-d*B*f1) == 0 and sp.expand(d*B*xi+d*B-B*f2) == 0 and sp.expand(d*B*xi+d*A-d*f4) == 0)
check('class on E3 (X, X+B^2, X+A^2) = (AB f1, B f3, A f4)',
      sp.expand(A*B*xi+B*B-B*f3) == 0 and sp.expand(A*B*xi+A*A-A*f4) == 0)
check('class on E4 (X+dAB, X+dB^2, X+dA^2) = (AB f2, dB f3, dA f4)',
      sp.expand(d*A*B*xi+d*A*B-A*B*f2) == 0 and sp.expand(d*A*B*xi+d*B*B-d*B*f3) == 0 and sp.expand(d*A*B*xi+d*A*A-d*A*f4) == 0)
check('class on E5 (X+dAB, X+dB^2, X+dA^2) = (AB f2/f1, dB f4/f1, dA f3/f1)',
      sp.simplify(d*A*B/xi+d*A*B-A*B*f2/f1) == 0 and sp.simplify(d*A*B/xi+d*B*B-d*B*f4/f1) == 0 and sp.simplify(d*A*B/xi+d*A*A-d*A*f3/f1) == 0)

# ------------------------------------------------------------------ 4. every pair of lines is (PQ, P conj Q): exact, random
rng = random.Random(20261128)
prs = primes_1mod4(120)
def rand_G(expo):
    """random Gaussian integer of norm prod p^(2k)"""
    G = (1, 0)
    for p, k in expo.items():
        pi = gprime(p); j = rng.randint(0, 2*k)
        G = gmul(G, gmul(gpow(pi, j), gpow(gconj(pi), 2*k-j)))
    for _ in range(rng.randint(0, 3)): G = gmul(G, (0, 1))
    return G
def gdiv(x, y):
    n = gnorm(y); z = gmul(x, gconj(y)); return (Fr(z[0], n), Fr(z[1], n))
def qmul(x, y): return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])
def line(G): return 2*G[0]*G[1]
npairs = 0; nbad = 0; ndeg = 0
for trial in range(3000):
    expo = {p: rng.randint(1, 2) for p in rng.sample(prs, rng.randint(1, 3))}
    e = 1
    for p, k in expo.items(): e *= p**k
    Ga_, Gb_ = rand_G(expo), rand_G(expo)
    assert gnorm(Ga_) == e*e == gnorm(Gb_)
    la, lb = line(Ga_), line(Gb_)
    assert issq(e*e+la) and issq(e*e-la) and issq(e*e+lb) and issq(e*e-lb)
    z = gmul(Ga_, Gb_)                      # norm e^4;  u = z/e^2 has norm 1;  P = 1 + u  (Hilbert 90)
    Pq = (Fr(z[0], e*e)+1, Fr(z[1], e*e))
    if Pq == (0, 0): ndeg += 1; continue
    nP = Pq[0]**2+Pq[1]**2
    Qq = qmul((Fr(Ga_[0]), Fr(Ga_[1])), (Pq[0]/nP, -Pq[1]/nP))       # Q = G_a / P
    PQ = qmul(Pq, Qq); PQc = qmul(Pq, (Qq[0], -Qq[1]))
    good = PQ == (Ga_[0], Ga_[1]) and PQc == (Gb_[0], Gb_[1])         # exact equality, including G_b = P conj(Q)
    A_ = nP+4*Pq[0]*Pq[1]; B_ = nP-4*Pq[0]*Pq[1]
    good = good and (e*e+(la+lb) == A_*Qq[0]**2+B_*Qq[1]**2) and (e*e-(la+lb) == B_*Qq[0]**2+A_*Qq[1]**2)
    good = good and nP*(Qq[0]**2+Qq[1]**2) == e*e
    npairs += 1; nbad += (not good)
check('pairs of full lines (G_a, G_b) of equal norm written as (PQ, P conj Q) with P = 1 + G_a G_b / e^2, Q = G_a / P',
      nbad == 0, '%d random pairs, %d failures, %d skipped (G_a G_b = -e^2)' % (npairs, nbad, ndeg))

# ------------------------------------------------------------------ 5. trivial points and classes, exact, on real P
def cls_of(x):
    x = Fr(x); return sqf(x.numerator*x.denominator)
cases = 0; bad = 0
Plist = []
for p in primes_1mod4(200):
    for k in (1, 2, 3):
        Pp = gpow(gprime(p), 2*k); Plist += [Pp, gmul(Pp, (1, 1))]
for _ in range(300):
    Pp = (rng.randint(-40, 40), rng.randint(-40, 40))
    if Pp[0]*Pp[1]*(Pp[0]**2-Pp[1]**2) != 0: Plist.append(Pp)
for Pp in Plist:
    for x in trivial_xi(Pp):
        cases += 1
        if not on_DP(Pp, x): bad += 1; continue
        for nm, (roots, cl, xm) in curves(Pp).items():
            Xv = xm(x)
            if any(Xv == r for r in roots): continue
            prod = 1
            for r in roots:
                if cls_of(Xv-r) != cl[r]: bad += 1
                prod *= (Xv-r)
            if not issq_q(prod): bad += 1
check('trivial xi-values lie on D_P and map to rational points of E1..E5 in the prescribed classes', bad == 0,
      '%d (P, xi) cases over %d Gaussian P (126 of them pi^(2k) or (1+i)pi^(2k), p <= 200, k <= 3)' % (cases, len(Plist)))

# ------------------------------------------------------------------ 6. genus 5 and the splitting: point counts mod l
def leg_table(l):
    T = [-1]*l; T[0] = 0
    for x in range(1, l): T[x*x % l] = 1
    return T
def count_DP(Pp, l, T):
    """points over F_l of the smooth model {w1^2 = d(Q1^2+Q2^2), w2^2 = A Q1^2+B Q2^2, w3^2 = B Q1^2+A Q2^2} in P^4"""
    A_, B_, d_ = ABd(Pp); n = 0
    for (q1, q2) in [(x, 1) for x in range(l)]+[(1, 0)]:
        g = (d_*(q1*q1+q2*q2), A_*q1*q1+B_*q2*q2, B_*q1*q1+A_*q2*q2)
        m = 1
        for gi in g: m *= 1+T[gi % l]
        n += m
    return n
def ap(roots, l, T):
    return -sum(T[((x-roots[0])*(x-roots[1])*(x-roots[2])) % l] for x in range(l))
tested = 0; bad = 0
for Pp in [gpow(gprime(5), 2), gpow(gprime(13), 2), gmul(gpow(gprime(5), 2), (1, 1)), (2, 1), (3, 1), (7, 3), (5, 2), (11, 4)]:
    A_, B_, d_ = ABd(Pp)
    cs = curves(Pp)
    for l in [q for q in range(5, 200) if all(q % r for r in range(2, int(q**0.5)+1))]:
        if (2*3*d_*A_*B_*(A_-B_)*(A_+B_)) % l == 0: continue
        T = leg_table(l)
        lhs = count_DP(Pp, l, T)
        rhs = l+1-2*ap(cs['E1'][0], l, T)-ap(cs['E3'][0], l, T)-2*ap(cs['E4'][0], l, T)
        tested += 1; bad += (lhs != rhs)
check('#D_P(F_l) = l + 1 - 2 a_l(E1) - a_l(E3) - 2 a_l(E4)  (genus 5, Jacobian ~ E1^2 x E3 x E4^2)', bad == 0,
      '%d (P, l) cases, l < 200 of good reduction, 8 values of P' % tested)

print('# matches' if ok else '# DIFFERS')
