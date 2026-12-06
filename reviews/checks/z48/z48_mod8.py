"""Written by an AI model (z48), not read by a person.
z48_mod8.py: the "1 mod 4 or 7 mod 8" pattern of L9.  Claim (proved in the z48 report): at a prime p = 3 (mod 8), p > 3,
tau+- pass at every ratio; at good p = 7 (mod 8) they pass whenever ((m^2+n^2)/p) = +1.  Witnesses (u:v) = (1:0):
F0 = n^2, F8 = m^2, L = U = 2(m^2+n^2); (1:1): F0 = F8 = m^2+n^2, L = 4(m-n)^2, U = 4(m+n)^2.
Checks: (a) the norm identities by sympy; (b) z48_local.passes on random ratios at p = 3 mod 8 (good and bad residues)
and at good p = 7 mod 8 with ((m^2+n^2)/p) = +1; (c) in L9's atlas (m <= 1000) every good failure at q = 3 mod 4 has
((m^2+n^2)/q) = -1."""
import os as _os, sys as _sys
from pathlib import Path as _P
_HERE = _P(__file__).resolve().parent
_REPO = _P(_os.environ.get('MSS_REPO') or _HERE.parents[2])   # reviews/referee_z48/ -> repository root
_sys.path.insert(0, str(_HERE))
import sys, gzip, random
from z48_local import passes, TAUP, TAUM, leg
from sympy import symbols, expand, primerange
m, n, u, v = symbols('m n u v')
F0 = (m*v)**2 + (n*u)**2; F8 = (n*v)**2 + (m*u)**2
L = ((m + n)*(u - v))**2 + ((m - n)*(u + v))**2; U = ((m - n)*(u - v))**2 + ((m + n)*(u + v))**2
ok_id = all(expand(a - b) == 0 for a, b in (
    (F0.subs({u: 1, v: 0}), n**2), (F8.subs({u: 1, v: 0}), m**2), (L.subs({u: 1, v: 0}), 2*(m*m + n*n)), (U.subs({u: 1, v: 0}), 2*(m*m + n*n)),
    (F0.subs({u: 1, v: 1}), m*m + n*n), (F8.subs({u: 1, v: 1}), m*m + n*n), (L.subs({u: 1, v: 1}), 4*(m - n)**2), (U.subs({u: 1, v: 1}), 4*(m + n)**2)))
print('(a) norm identities at (1:0), (1:1): %s' % ok_id)
random.seed(4810)
P3 = [p for p in primerange(11, 20000) if p % 8 == 3]; P7 = [p for p in primerange(23, 20000) if p % 8 == 7]
bad = 0; cnt = 0
for _ in range(120):
    p = random.choice(P3); a = random.randrange(1, 10**9); b = random.randrange(1, 10**9)
    if random.random() < 0.3: a = b * random.choice([0, 1, -1]) + p * random.randrange(1, 10**5)   # bad residues too
    if a % p == 0 and b % p == 0: continue
    cnt += 1
    if not (passes(a, b, TAUP, p, prec=6) and passes(a, b, TAUM, p, prec=6)): bad += 1; print('FAIL at 3 mod 8', a, b, p)
cnt7 = 0
for _ in range(400):
    p = random.choice(P7); a = random.randrange(1, 10**9); b = random.randrange(1, 10**9)
    if (a*b*(a*a - b*b)) % p == 0 or not leg(a*a + b*b, p) == 1: continue
    cnt7 += 1
    if not passes(a, b, TAUP, p, prec=4): bad += 1; print('FAIL at 7 mod 8 with square m^2+n^2', a, b, p)
print('(b) p = 3 mod 8: %d random cases; good p = 7 mod 8 with ((m^2+n^2)/p) = 1: %d cases; failures: %d' % (cnt, cnt7, bad))
A = str(_REPO / 'experiments/local_laws_and_pairings/tau_failure_atlas/data/atlas_m1000.tsv.gz')
tot = 0; viol = 0; at38 = 0
for line in gzip.open(A, 'rt'):
    if line.startswith('#'): continue
    f = line.rstrip('\n').split('\t')
    if f[2] != '+' or len(f) < 5: continue
    mm, nn = int(f[0]), int(f[1])
    for e in f[4].split():
        q, kind = int(e.split(':')[0]), e.split(':')[1]
        if kind == 'g' and q % 4 == 3:
            tot += 1
            if leg(mm*mm + nn*nn, q) != -1: viol += 1
            if q % 8 == 3: at38 += 1
print('(c) atlas m <= 1000: good failures at q = 3 mod 4: %d, with ((m^2+n^2)/q) != -1: %d; at q = 3 mod 8: %d' % (tot, viol, at38))
print('# matches' if ok_id and bad == 0 and viol == 0 and at38 == 0 else '# DIFFERS')
