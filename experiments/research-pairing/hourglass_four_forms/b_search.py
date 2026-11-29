"""Written by an AI model, not read by a person.

Task (B), independent exact point search on D_P.  Every rational point of D_P has Q = (rational) * conj(P) * w^2 with a
primitive Gaussian integer w = m + i n (FOUR_FORMS.md section 1: N(P)N(Q) is a square iff PQ is a rational multiple of
a square), and then G_a ~ w^2, G_b ~ P^2 conj(w)^2, centre root e = N(w) for a primitive configuration.  The search
runs over all w with 0 <= m <= H, 1 <= n <= H (every w up to units), and tests exactly
    A Q1^2 + B Q2^2 = square  and  B Q1^2 + A Q2^2 = square      (Q = conj(P) w^2).
A sieve modulo small primes (numpy) only discards non-squares; survivors are tested with exact integer arithmetic.
A point is trivial if a*b*c = 0 for the lines a = Im((PQ)^2), b = Im((P conj Q)^2), c = a + b.
Cases: P = pi^(2k) (variant D) and (1+i) pi^(2k) (variant D'), p <= PMAX, k <= KMAX, and the random P of c_generic.
Run from the repository root:  python3 -I experiments/research-pairing/hourglass_four_forms/b_search.py [H PMAX KMAX]
"""
import sys, pathlib, random
from math import gcd, isqrt
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from dplib import gmul, gconj, gpow, gprime, primes_1mod4, ABd, issq

H = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
PMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 200
KMAX = int(sys.argv[3]) if len(sys.argv) > 3 else 3
SIEVE = [7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]

def qr_table(l):
    t = np.zeros(l, dtype=bool)
    for x in range(l): t[x*x % l] = True
    return t
QR = {l: qr_table(l) for l in SIEVE}
M = np.arange(0, H+1, dtype=np.int64)[:, None]
Nn = np.arange(1, H+1, dtype=np.int64)[None, :]
GRID_M = np.broadcast_to(M, (H+1, H)).ravel()
GRID_N = np.broadcast_to(Nn, (H+1, H)).ravel()

def search(P):
    A, B, d = ABd(P); P1, P2 = P
    m, n = GRID_M, GRID_N
    for l in SIEVE:
        mm = m % l; nn = n % l
        x = (mm*mm-nn*nn) % l; y = (2*mm*nn) % l            # w^2 = x + i y
        q1 = (P1 % l*x+P2 % l*y) % l; q2 = (P1 % l*y-(P2 % l)*x) % l   # Q = conj(P) w^2
        f1 = ((A % l)*q1*q1+(B % l)*q2*q2) % l; f2 = ((B % l)*q1*q1+(A % l)*q2*q2) % l
        keep = QR[l][f1] & QR[l][f2]
        m = m[keep]; n = n[keep]
    sols = []
    for mi, ni in zip(m.tolist(), n.tolist()):
        if gcd(mi, ni) != 1: continue
        w2 = (mi*mi-ni*ni, 2*mi*ni); Q = gmul(gconj(P), w2)
        F1 = A*Q[0]**2+B*Q[1]**2; F2 = B*Q[0]**2+A*Q[1]**2
        if F1 >= 0 and F2 >= 0 and issq(F1) and issq(F2):
            Ga = gmul(P, Q); Gb = gmul(P, gconj(Q))
            a = 2*Ga[0]*Ga[1]; b = 2*Gb[0]*Gb[1]
            sols.append((mi, ni, 'trivial' if a*b*(a+b) == 0 else 'NONTRIVIAL'))
    return sols

cases = []
for p in primes_1mod4(PMAX):
    for k in range(1, KMAX+1):
        P = gpow(gprime(p), 2*k)
        cases.append(('p=%d k=%d D' % (p, k), P)); cases.append(("p=%d k=%d D'" % (p, k), gmul(P, (1, 1))))
rng = random.Random(20261128)              # the same random P as c_generic.py
gen = []
while len(gen) < 120:
    P = (rng.randint(1, 60), rng.randint(-60, 60))
    if P[1] == 0 or abs(P[0]) == abs(P[1]) or gcd(P[0], P[1]) != 1: continue
    if P in gen: continue
    gen.append(P)
cases += [('random P=%s' % (P,), P) for P in gen]

ok = True; nontriv = 0; ntriv = 0; zero = 0
for name, P in cases:
    sols = search(P)
    t = sum(1 for s in sols if s[2] == 'trivial'); nt = len(sols)-t
    ntriv += t; nontriv += nt
    # positive control: w = i (m, n) = (0, 1) gives Q ~ conj(P), a trivial point that must be found
    if (0, 1, 'trivial') not in sols or (1, 1, 'trivial') not in sols: ok = False
    print('%-22s P=%s  trivial w found: %s  nontrivial: %s' % (name, P, [(s[0], s[1]) for s in sols if s[2] == 'trivial'],
                                                               [(s[0], s[1]) for s in sols if s[2] != 'trivial']), flush=True)
print()
print('cases searched: %d (%d of type pi^(2k) / (1+i)pi^(2k), %d random P);  box 0 <= m <= %d, 1 <= n <= %d' % (len(cases), len(cases)-len(gen), len(gen), H, H))
print('this covers every primitive configuration in these fibres with centre root e = N(w) <= %d' % (H*H))
print('trivial points found (controls): %d;  NONTRIVIAL points (= magic hourglasses): %d' % (ntriv, nontriv))
ok = ok and nontriv == 0
print('# matches' if ok else '# DIFFERS')
