"""Written by an AI model, not read by a person.

m1_five_check.py: numerical checks for MOONSHOT_M1.md, statements M1-N (lifting near a degenerate ratio, five forms),
M1-B (a tuple of squares at a large bad prime q = 1 mod 8) and M1-C5 (closed forms for the five-class tuples
tau5+ = (2,1,1,7;2), tau5- = (2,1,14,2;1) at bad primes).

Part A.  For seven degenerate base ratios and each of their degenerate points: the modulus M of M1-N with P = 47, six
         ratios (m0, n0) + M (a, b); every d_j gamma_j(m, n; u0, v0) is tested to be a square in Q_p (x) Q(i) for every
         prime p <= 47 (own exact test, m1_lib.is_local_square).  For three bases the tuple is also looked up in the
         allowed set of the repository's exact local test (experiments/census_extended/stress_test_and_degenerate_types/g1/exact_local.allowed_at, five forms).
Part B.  For every prime q = 1 (mod 8), 17 <= q < 4000, and each of the six kinds of bad prime: is there a point of
         P^1(F_q) at which the ten components are non-zero squares up to one common factor (kind S: the nine unit
         components at t = m/n)?  M1-B proves this for q >= 1361.
Part C.  The closed forms M1-C5 against exact_local.allowed_at (five forms) on random ratios, bad primes 11 <= q < 200 (ten ratios per prime and kind).

Part D.  M1-B at five large primes (4*10^7 to 10^15) q = 1 modulo 8*3*5*7*17*23*41, for the seven kinds of bad prime (m, n, m-n,
         m+n, S, Q1, Q2) and the 14 degenerate tuples of part A (all entries are squares modulo q): exact_local, five forms.

Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m1_local/m1_five_check.py
Needs sympy and cypari2 (through exact_local).  About 20 seconds.  Deterministic (seed 16).  Last line: # matches / # DIFFERS.
"""
import sys, random, time
from pathlib import Path
from math import gcd, prod
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(REPO / 'experiments' / 'census_extended' / 'stress_test_and_degenerate_types' / 'g1'))
import os
os.environ['MSS_REPO'] = str(REPO)
import numpy as np
import m1_lib as L
import exact_local as X

ok = True
rng = random.Random(16)
t00 = time.time()


def labels_in(forms, p, tup):
    Lc, al = X.allowed_at(forms, p)
    return tuple(Lc.dlabel(d) for d in tup) in al


# ---------------------------------------------------------------- Part A
print('Part A: lifting near a degenerate ratio (M1-N), P = 47')
P = 47; PR = L.primes_upto(P)
bases = [(4, 3), (12, 5), (15, 8), (21, 20), (7, 1), (17, 7), (23, 7)]
nA = nAok = nX = nXok = 0
for m0, n0 in bases:
    for (u0, v0), tau in L.base_tuples(m0, n0):
        F0 = L.forms5(m0, n0); Phi = 1
        for f in F0:
            z = L.ev(f, u0, v0); Phi *= z[0]**2 + z[1]**2
        M = 8*Phi*prod(PR)
        got = 0; ratios = []
        while got < 6:
            a, b = rng.randrange(1, 50), rng.randrange(-50, 50)
            m, n = m0 + M*a, n0 + M*b
            if n <= 0 or n >= m or gcd(m, n) != 1 or L.degenerate(m, n): continue
            got += 1; ratios.append((m, n))
            F = L.forms5(m, n)
            for p in PR:
                for d, f in zip(tau, F):
                    z = L.ev(f, u0, v0); nA += 1
                    nAok += L.is_local_square((d*z[0], d*z[1]), p, prec=60)
        if (m0, n0) in ((4, 3), (7, 1), (21, 20)):
            for m, n in ratios[:2]:
                F = L.forms5(m, n)
                for p in PR:
                    nX += 1; nXok += labels_in(F, p, tau)
        print('  base (%d,%d) point (%d,%d) tuple %s  modulus of %d digits' % (m0, n0, u0, v0, tau, len(str(M))))
print('  own test: %d of %d (ratio, prime, form) values are local squares' % (nAok, nA))
print('  exact_local, five forms: tuple allowed in %d of %d (ratio, prime) cases' % (nXok, nX))
ok &= nAok == nA and nXok == nX

# ---------------------------------------------------------------- Part B
print('Part B: a tuple of squares at a bad prime q = 1 (mod 8) (M1-B)')


def chitab(p):
    c = -np.ones(p, dtype=np.int8); c[(np.arange(1, p, dtype=np.int64)**2) % p] = 1; c[0] = 0
    return c


def comps(m, n, io, u, v, p):
    """The ten components gamma_j^(+-) modulo p at arrays u, v."""
    out = []
    for f in L.forms5(m, n):
        re = (f[0][0]*u + f[1][0]*v) % p; im = (f[0][1]*u + f[1][1]*v) % p
        for s in (1, -1): out.append((re + s*io*im) % p)
    return out


def roots_mod(poly, p):
    return [r for r in range(p) if poly(r, 1) % p == 0]


res = {k: [0, 0, 0] for k in ('m', 'n', 'm-n', 'm+n', 'S', 'Q1', 'Q2')}       # tested, with witness, largest q without
for q in [p for p in L.primes_upto(4000) if p % 8 == 1]:
    io = next(x for x in range(2, q) if (x*x + 1) % q == 0); c = chitab(q)
    u = np.concatenate([np.arange(q, dtype=np.int64), [1]]); v = np.concatenate([np.ones(q, dtype=np.int64), [0]])
    cases = [('m', 0, 1), ('n', 1, 0), ('m-n', 1, 1), ('m+n', 1, q - 1)]
    if q % 12 == 1:
        cases += [('Q1', r, 1) for r in roots_mod(L.Q1, q)[:1]] + [('Q2', r, 1) for r in roots_mod(L.Q2, q)[:1]]
    for kind, m, n in cases:
        vals = np.array([c[x] for x in comps(m, n, io, u, v, q)])
        good = ((vals == 1).all(axis=0) | (vals == -1).all(axis=0)).any()
        res[kind][0] += 1; res[kind][1] += bool(good)
        if not good: res[kind][2] = max(res[kind][2], q)
    # kind S: m = io n, t = io (the point of the proof): nine unit components of equal character, the tenth identically 0
    vals = [int(c[int(x[0])]) for x in comps(io, 1, io, np.array([io], dtype=np.int64), np.array([1], dtype=np.int64), q)]
    good = vals.count(0) == 1 and (vals.count(1) == 9 or vals.count(-1) == 9) and vals[9] == 0
    res['S'][0] += 1; res['S'][1] += good
    if not good: res['S'][2] = max(res['S'][2], q)
for k, (a, b, w) in res.items():
    print('  kind %-4s primes tested %3d, with a witness %3d, largest prime without a witness: %s' % (k, a, b, w if w else 'none'))
    ok &= w < 1361

# ---------------------------------------------------------------- Part C
print('Part C: closed forms M1-C5 for tau5+ = (2,1,1,7;2), tau5- = (2,1,14,2;1) against exact_local (five forms)')
T5 = ((2, 1, 1, 7, 2), (2, 1, 14, 2, 1))


def rule5(q, m, n):
    """Closed form at an odd bad prime q >= 11 (valuation of m^2+n^2 odd); None where no rule is stated."""
    S = m*m + n*n
    if q % 4 == 3: return True if (m*n*(m*m - n*n)) % q == 0 else None
    if m % q == 0: return L.leg(7, q) == 1
    if n % q == 0: return L.leg(7, q) == 1 and q % 8 == 1
    if (m*m - n*n) % q == 0: return q % 8 == 1
    if S % q == 0: return (q % 8 == 1 and L.leg(7, q) == 1) if L.vp(S, q) % 2 else None
    if L.Q1(m, n) % q == 0: return L.leg(2, q) == 1 and L.leg(7, q) == 1
    if L.Q2(m, n) % q == 0: return L.leg(14, q) == 1
    return None


cnt = {}; bad = []
PRC = [p for p in L.primes_upto(200) if p >= 11]
for q in PRC:
    io = next((x for x in range(2, q) if (x*x + 1) % q == 0), None)
    targets = [('m', lambda m, n: m % q == 0), ('n', lambda m, n: n % q == 0), ('m-n', lambda m, n: (m - n) % q == 0),
               ('m+n', lambda m, n: (m + n) % q == 0)]
    if q % 4 == 1:
        targets += [('S', lambda m, n: (m*m + n*n) % q == 0), ('Q1', lambda m, n: L.Q1(m, n) % q == 0),
                    ('Q2', lambda m, n: L.Q2(m, n) % q == 0)]
    for kind, test in targets:
        found = 0; tries = 0
        while found < 10 and tries < 60000:
            tries += 1
            m = rng.randrange(2, 3000); n = rng.randrange(1, m)
            if gcd(m, n) != 1 or not test(m, n): continue
            r = rule5(q, m, n)
            if r is None: continue
            found += 1
            F = L.forms5(m, n); Lc, al = X.allowed_at(F, q)
            for tau in T5:
                got = tuple(Lc.dlabel(d) for d in tau) in al
                key = (kind, q % 8); cnt.setdefault(key, [0, 0]); cnt[key][0] += 1; cnt[key][1] += got == r
                if got != r: bad.append((q, kind, m, n, tau, got, r))
for key in sorted(cnt): print('  kind %-4s q = %d (mod 8): %4d cases, %4d agree' % (key[0], key[1], cnt[key][0], cnt[key][1]))
print('  total %d (prime, ratio, tuple) cases, %d disagree' % (sum(a for a, b in cnt.values()), len(bad)))
for x in bad[:20]: print('  DISAGREE', x)
ok &= not bad
# ---------------------------------------------------------------- Part D
print('Part D: M1-B at large primes q = 1 (mod 8*3*5*7*17*23*41), exact_local with five forms, the 14 degenerate tuples of part A')
import cypari2
PARI = cypari2.Pari()
MOD = 8*3*5*7*17*23*41
tuples = [tau for b in bases for pt, tau in L.base_tuples(*b)]
nD = nDok = 0
for start in (1, 10**8, 10**9, 10**12, 10**15):
    q = start - start % MOD + 1
    while q < 1361 or not PARI.isprime(q): q += MOD
    q = int(q)
    assert all(L.leg(d, q) == 1 for tau in tuples for d in tau)
    io = int(PARI.lift(PARI.sqrt(PARI.Mod(-1, q))))
    r1 = [int(PARI.lift(x)) for x in PARI.polrootsmod(PARI('x^4-2*x^3+2*x^2+2*x+1'), q)]
    r2 = [int(PARI.lift(x)) for x in PARI.polrootsmod(PARI('x^4+2*x^3+2*x^2-2*x+1'), q)]
    assert len(r1) == 4 and len(r2) == 4
    n0 = 1009
    cases = [('m', 3*q, n0), ('n', q + 1012, q), ('m-n', n0 + q, n0), ('m+n', 2*q - n0, n0), ('S', (io*n0) % q + q, n0),
             ('Q1', (r1[0]*n0) % q + q, n0), ('Q2', (r2[0]*n0) % q + q, n0)]
    for kind, m, n in cases:
        assert gcd(m, n) == 1 and m > n
        val = {'m': m, 'n': n, 'm-n': m - n, 'm+n': m + n, 'S': m*m + n*n, 'Q1': L.Q1(m, n), 'Q2': L.Q2(m, n)}[kind]
        assert val % q == 0 and (kind != 'S' or val % (q*q) != 0)
        F = L.forms5(m, n); Lc, al = X.allowed_at(F, q)
        for tau in tuples:
            nD += 1; nDok += tuple(Lc.dlabel(d) for d in tau) in al
    print('  q = %d: 7 kinds, 14 tuples each' % q)
print('  tuples allowed: %d of %d (prime, kind, tuple) cases' % (nDok, nD)); ok &= nD == nDok
print('# matches' if ok else '# DIFFERS')
