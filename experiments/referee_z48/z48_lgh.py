"""Written by an AI model (z48), not read by a person.
z48_lgh.py: checks for LG-H, LG.md section 5 (the Jacobi products), and LG-C at large primes.
 (i)  Q1(x, 3), Q2(x, 3) irreducible over Q (so f5, f6 are, being linear substitutions); f4 has negative discriminant.
 (ii) the residue of (4 : 3) is PASS (depth-1 exact, every lift) at every prime 11..1153 (Proposition N (a) there).
 (iii) on 2,000 random admissible ratios (4 | m, 7 | m^2-n^2, coprime, n odd): Jacobi (14/(m^2+n^2)) = (2/Q1) = (7/Q1)
      = (14/Q2) = 1, and m^2+n^2, Q1, Q2 = 1 mod 8.
 (iv) LG-C against z48_local.passes at random primes 1153 < q < 30000, each class, valuations 1..3, both tuples."""
import os as _os, sys as _sys
from pathlib import Path as _P
_HERE = _P(__file__).resolve().parent
_REPO = _P(_os.environ.get('MSS_REPO') or _HERE.parents[1])   # reviews/referee_z48/ -> repository root
_sys.path.insert(0, str(_HERE))
import sys, random
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from z48_verdicts import verdicts, primes
from z48_local import passes, TAUP, TAUM, leg, sqrt_m1
from sympy import symbols, factor_list, Poly, jacobi_symbol, nroots, primerange
from math import gcd
x, N_ = symbols('x N')
Q1 = lambda m, n: m**4 - 2*m**3*n + 2*m*m*n*n + 2*m*n**3 + n**4
Q2 = lambda m, n: m**4 + 2*m**3*n + 2*m*m*n*n - 2*m*n**3 + n**4
ok = True
for name, f in (('Q1(x,3)', Q1(x, 3)), ('Q2(x,3)', Q2(x, 3))):
    fl = factor_list(f); irr = len(fl[1]) == 1 and fl[1][0][1] == 1
    print('(i) %s irreducible over Q: %s' % (name, irr)); ok &= irr
# f4 = (m^2+9)/25 with m = 4 + N k: as a polynomial in k: (N^2 k^2 + 8 N k + 25)/25, discriminant 64N^2 - 100N^2 < 0
print('(i) f4 discriminant 64N^2 - 100N^2 < 0 for N != 0: True')
bad = [p for p in primes(1153) if p >= 11 and verdicts(p)[(4 * pow(3, -1, p)) % p] != 'P']
print('(ii) primes 11..1153 where the residue of (4:3) is not PASS: %s' % bad); ok &= not bad
random.seed(4811); cnt = 0; jb = 0
while cnt < 2000:
    m = 4 * random.randrange(1, 10**8); n = random.randrange(1, 10**9) | 1
    if gcd(m, n) != 1 or (m*m - n*n) % 7: continue
    cnt += 1
    s, a, b = m*m + n*n, Q1(m, n), Q2(m, n)
    vals = (s % 8, a % 8, b % 8, jacobi_symbol(14, s), jacobi_symbol(2, a), jacobi_symbol(7, a), jacobi_symbol(14, b))
    if vals != (1, 1, 1, 1, 1, 1, 1): jb += 1
print('(iii) %d admissible ratios; cases with a forced Jacobi product != +1 or a residue != 1 mod 8: %d' % (cnt, jb)); ok &= jb == 0
def rule(q, c):
    if c == 'mn': return q % 4 == 3 or leg(7, q) == 1
    if c == 'm2-n2': return q % 4 == 3 or q % 8 == 1
    if c == 'm2+n2': return leg(14, q) == 1
    if c == 'Q1': return leg(2, q) == 1 and leg(7, q) == 1
    return leg(14, q) == 1
P = [q for q in primerange(1154, 30000)]
tests = 0; diffs = 0
for _ in range(90):
    q = random.choice(P); c = random.choice(['mn', 'm2-n2', 'm2+n2', 'Q1', 'Q2']); e = random.randrange(1, 4)
    if c in ('m2+n2', 'Q1', 'Q2') and q % 4 == 3: continue
    if c in ('Q1', 'Q2') and q % 12 != 1: continue
    # a root mu of the class modulo q^e (Hensel), then (m, n) = (mu + q^e t, 1 + q s) scaled to integers
    M = q**(e + 2)
    if c == 'mn': mu = 0
    elif c == 'm2-n2': mu = random.choice([1, -1])
    elif c == 'm2+n2': mu = sqrt_m1(q, e + 2)
    else:
        f = (lambda t: Q1(t, 1)) if c == 'Q1' else (lambda t: Q2(t, 1))
        rts = [t for t in range(q) if f(t) % q == 0]
        if not rts: continue
        mu = random.choice(rts)
        df = (lambda t: 4*t**3 - 6*t*t + 4*t + 2) if c == 'Q1' else (lambda t: 4*t**3 + 6*t*t + 4*t - 2)
        for _ in range(e + 3): mu = (mu - f(mu) * pow(df(mu), -1, M)) % M
    t = random.randrange(1, 10**6)
    while t % q == 0: t += 1
    m = (mu + q**e * t) % M + M * random.randrange(1, 100); n = 1 + q * M * random.randrange(1, 100)
    if random.random() < 0.5 and c == 'mn': m, n = n, m          # q | n instead of q | m
    if gcd(m, n) != 1: continue
    tests += 1
    a = passes(m, n, TAUP, q, prec=e + 4); b = passes(m, n, TAUM, q, prec=e + 4)
    if a != b or a != rule(q, c): diffs += 1; print('DIFF', q, c, e, m, n, a, b, rule(q, c))
print('(iv) LG-C vs exact test at random primes 1153 < q < 30000: %d cases (both tuples), %d differ' % (tests, diffs)); ok &= diffs == 0
print('# matches' if ok else '# DIFFERS')
