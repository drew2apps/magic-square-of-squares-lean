"""Written by an AI model, not read by a person.

m1_density.py: the density model of MOONSHOT_M1.md section 5 for the fixed tuples of the degenerate ratio (4,3):
four classes tau+ = (2,1,1,7) and five classes tau5+ = (2,1,1,7;2) (tau-, tau5- pass with them).

Part 1.  Sanity: the number c_p of good residues m/n mod p at which the five norms are never all non-zero squares, against
         the values of G1_FULL_SYSTEM.md Result 1b (7:4, 17:8, 23:8, 31:16, 41:8, 47:24, 73:8, 79:24, 89:28).
Part 2.  Residue tables at the 187 primes 11 <= p <= 1153: four-class (weak_form_tau/lg_lib.table) and five-class
         (bad residues: the closed forms M1-C5 with valuation 1; good residues: enumeration of P^1(F_p), ten components
         for p = 1 mod 4, five norms for p = 7 mod 8, always passing for p = 3 mod 8).  Local densities and their products.
Part 3.  The primes 2, 3, 5, 7, 13 for the five-class tuple: exact local test (exact_local.allowed_at, five forms) on
         random ratios with 4 | m, 25 | m^2+n^2, 7 | m^2-n^2, m < 10^5, against the four-class test.
Part 4.  Large bad primes: random admissible ratios with 10^8 <= m < 3*10^8, complete factorisation (PARI), closed forms
         at every bad prime above 1153, four classes (LG-C) and five classes (M1-C5).
Part 4b. Good primes p = 1 (mod 4) in (1153, 40000): a sample (every 8th prime, 16 residues) of the pass rates.
Part 5.  Expected numbers E(H) of ratios with m <= H passing every prime, from parts 2-4b (heuristic).

Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m1_local/m1_density.py
Needs numpy, cypari2 (and sympy through exact_local).  About 2 minutes.  Deterministic (seed 16).
The last line is # matches when parts 1 and the internal consistency checks hold; the estimates of parts 3-5 are printed as
measured (they are sample estimates, labelled so).
"""
import sys, os, random, time
from pathlib import Path
from math import gcd, pi
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(REPO / 'experiments' / 'census_extended' / 'stress_test_and_degenerate_types' / 'g1'))
sys.path.insert(0, str(REPO / 'experiments' / 'local_laws_and_pairings' / 'weak_form_tau'))
os.environ['MSS_REPO'] = str(REPO)
import numpy as np
import m1_lib as L
import lg_lib as G
import exact_local as X
import cypari2
PARI = cypari2.Pari(); PARI.allocatemem(4*10**8, silent=True)
ok = True; rng = random.Random(16); t00 = time.time()
TAU5 = (2, 1, 1, 7, 2)


def chitab(p):
    c = -np.ones(p, dtype=np.int8); c[(np.arange(1, p, dtype=np.int64)**2) % p] = 1; c[0] = 0
    return c


def is_good(p, r):          # residue r = m/n mod p, n = 1
    return (r*(r**4 - 1)*L.Q1(r, 1)*L.Q2(r, 1)) % p != 0


def norms_ok(p, rs):
    """For residues rs (n = 1): is there t in P^1(F_p) with the five norms non-zero squares?"""
    MU = np.asarray(rs, dtype=np.int64).reshape(-1, 1); c = chitab(p)
    u = np.concatenate([np.arange(p, dtype=np.int64), [1]]).reshape(1, -1)
    v = np.concatenate([np.ones(p, dtype=np.int64), [0]]).reshape(1, -1)
    npos = np.zeros((MU.shape[0], p + 1), dtype=np.int8); nneg = npos.copy()
    for f in ((MU*v, u), (v, -MU*u), ((MU + 1)*(u - v), (MU - 1)*(u + v)), ((MU - 1)*(u - v), (MU + 1)*(u + v)),
              ((MU - 1)*u - (MU + 1)*v, (MU + 1)*u + (MU - 1)*v)):
        x = c[(f[0]*f[0] + f[1]*f[1]) % p]; npos += x == 1; nneg += x == -1
    return ((nneg == 0) & (npos >= 4)).any(axis=1)       # at most one norm vanishes (a simple zero at a good residue lifts)


def rows5(p, rs):
    """Good residues rs at p = 1 mod 4: does tau5+ pass?  Ten components; at most one may vanish (its class is free)."""
    MU = np.asarray(rs, dtype=np.int64).reshape(-1, 1); c = chitab(p); io = G.sqrtm1(p)
    u = np.concatenate([np.arange(p, dtype=np.int64), [1]]).reshape(1, -1)
    v = np.concatenate([np.ones(p, dtype=np.int64), [0]]).reshape(1, -1)
    fs = ((MU*v, u), (v, -MU*u), ((MU + 1)*(u - v), (MU - 1)*(u + v)), ((MU - 1)*(u - v), (MU + 1)*(u + v)),
          ((MU - 1)*u - (MU + 1)*v, (MU + 1)*u + (MU - 1)*v))
    npos = np.zeros((MU.shape[0], p + 1), dtype=np.int8); nneg = npos.copy()
    for d, (a, b) in zip(TAU5, fs):
        for s in (1, -1):
            x = c[(d*(a + s*io*b)) % p]; npos += x == 1; nneg += x == -1
    return (((npos == 0) | (nneg == 0)) & (npos + nneg >= 9)).any(axis=1)


def rule5(q, m, n):
    S = m*m + n*n
    if q % 4 == 3: return True if (m*n*(m*m - n*n)) % q == 0 else None
    if m % q == 0: return L.leg(7, q) == 1
    if n % q == 0: return L.leg(7, q) == 1 and q % 8 == 1
    if (m*m - n*n) % q == 0: return q % 8 == 1
    if S % q == 0: return q % 8 == 1 and L.leg(7, q) == 1
    if L.Q1(m, n) % q == 0: return L.leg(2, q) == 1 and L.leg(7, q) == 1
    if L.Q2(m, n) % q == 0: return L.leg(14, q) == 1
    return None


def table5(p):
    T = np.zeros(p + 1, dtype=bool)
    good = [r for r in range(p) if is_good(p, r)]
    if good:
        if p % 8 == 3: T[good] = True
        elif p % 4 == 3: T[good] = norms_ok(p, good)
        else: T[good] = rows5(p, good)
    for r in range(p):
        if not is_good(p, r): T[r] = bool(rule5(p, r, 1))
    T[p] = bool(rule5(p, 1, 0))
    return T


# ------------------------------------------------------------ Part 1
print('Part 1: obstructed good residues of the five norms, against G1_FULL_SYSTEM.md Result 1b')
want = {7: 4, 17: 8, 23: 8, 31: 16, 41: 8, 47: 24, 73: 8, 79: 24, 89: 28}
for p, w in want.items():
    good = [r for r in range(p) if is_good(p, r)]
    c = int((~norms_ok(p, good)).sum()); print('  p = %3d: %2d obstructed good residues (Result 1b: %d)' % (p, c, w)); ok &= c == w

# ------------------------------------------------------------ Part 2
print('Part 2: residue tables, 187 primes 11 <= p <= 1153')
PR = [p for p in L.primes_upto(1153) if p >= 11]
prod4 = prod5 = 1.0; rows = []; sub = True
for p in PR:
    T4, _ = G.table(p); T5 = table5(p)
    f4 = T4.sum()/(p + 1); f5 = T5.sum()/(p + 1)
    sub &= bool((T5 <= T4).all())
    prod4 *= f4; prod5 *= f5; rows.append((p, f4, f5, prod4, prod5))
print('  primes: %d;  five-class table contained in the four-class table at every prime: %s' % (len(PR), sub)); ok &= sub
print('  p     f4      f5      product4    product5')
for p, f4, f5, a, b in rows:
    if p in (11, 13, 17, 29, 41, 61, 101, 197, 397, 601, 997, 1153): print('  %-5d %.4f  %.4f  %.3e   %.3e' % (p, f4, f5, a, b))
ctl = all(bool(table5(p)[(4*pow(3, -1, p)) % p]) for p in PR)
print('  control: the residue of the degenerate ratio 4:3 passes the five-class table at all %d primes: %s' % (len(PR), ctl)); ok &= ctl
print('  product over the 187 primes: four classes %.4e (LG.md: 1.552e-14), five classes %.4e, quotient %.3e' % (prod4, prod5, prod5/prod4))
ok &= abs(prod4/1.552e-14 - 1) < 2e-3

# ------------------------------------------------------------ Part 3
print('Part 3: the primes 2, 3, 5, 7, 13 for tau5+ against tau+ (exact_local; random ratios with 4|m, 25|m^2+n^2, 7|m^2-n^2)')
stat = {}
n3 = 0
while n3 < 400:
    m = 4*rng.randrange(1, 25000); n = rng.randrange(1, m)
    if n % 2 == 0 or gcd(m, n) != 1 or (m*m + n*n) % 25 or (m*m - n*n) % 7 or L.degenerate(m, n): continue
    n3 += 1; F = L.forms5(m, n)
    for p in (2, 3, 5, 7, 13):
        L5, a5 = X.allowed_at(F, p); L4, a4 = X.allowed_at(F[:4], p)
        g5 = tuple(L5.dlabel(d) for d in TAU5) in a5; g4 = tuple(L4.dlabel(d) for d in TAU5[:4]) in a4
        S = m*m + n*n
        if p == 2: key = (2, 'v2(m)=%d' % min(L.vp(m, 2), 5))
        elif p == 5: key = (5, 'v5(S)=%d' % min(L.vp(S, 5), 5))
        elif p == 13: key = (13, 'S' if S % 13 == 0 else ('mn(m2-n2)' if (m*n*(m*m - n*n)) % 13 == 0 else ('octic' if (L.Q1(m, n)*L.Q2(m, n)) % 13 == 0 else 'good')))
        elif p == 7: key = (7, '7|m+n' if (m + n) % 7 == 0 else '7|m-n')
        else: key = (3, 'all')
        s = stat.setdefault(key, [0, 0, 0, 0]); s[0] += 1; s[1] += g4; s[2] += g5; s[3] += (g5 and not g4)
for key in sorted(stat):
    s = stat[key]; print('  p = %2d  %-12s ratios %3d, four-class pass %3d, five-class pass %3d, five without four %d' % (key[0], key[1], *s)); ok &= s[3] == 0

# ------------------------------------------------------------ Part 4
print('Part 4: large bad primes (> 1153) at random admissible ratios, 10^8 <= m < 3*10^8')


def fact(x):
    f = PARI.factor(abs(int(x))); return {int(q): int(e) for q, e in zip(f[0], f[1])}


NS = 3000; n4 = b4 = b5 = 0; per4 = [0]*5; per5 = [0]*5
while n4 < NS:
    m = 4*rng.randrange(25*10**6, 75*10**6); n = rng.randrange(1, m)
    if n % 2 == 0 or gcd(m, n) != 1 or (m*m + n*n) % 25 or (m*m - n*n) % 7: continue
    n4 += 1; p4 = []; p5 = []
    for x in (m*n, m*m - n*n, m*m + n*n, L.Q1(m, n), L.Q2(m, n)):
        qs = [q for q in fact(x) if q > 1153]
        p4.append(all(G.bad_rule(q, m, n) for q in qs)); p5.append(all(rule5(q, m, n) for q in qs))
    for i in range(5): per4[i] += p4[i]; per5[i] += p5[i]
    b4 += all(p4); b5 += all(p5)
names = ('mn', 'm^2-n^2', 'm^2+n^2', 'Q1', 'Q2')
print('  ratios %d (odd valuations assumed at the primes of m^2+n^2 above 1153)' % NS)
print('  per class, four: ' + ', '.join('%s %.3f' % (a, b/NS) for a, b in zip(names, per4)))
print('  per class, five: ' + ', '.join('%s %.3f' % (a, b/NS) for a, b in zip(names, per5)))
beta4 = b4/NS; beta5 = b5/NS
print('  all bad primes above 1153 pass: four classes %d of %d (beta4 = %.4f; LG.md 11.4: 0.0062), five classes %d (beta5 = %.4f)' % (b4, NS, beta4, b5, beta5))

# ------------------------------------------------------------ Part 4b
print('Part 4b: good primes p = 1 (mod 4), 1153 < p < 40000: every 8th such prime, 16 random good residues each')
PG = [p for p in L.primes_upto(40000) if p > 1153 and p % 4 == 1][::8]
lg4 = lg5 = 0.0; k4 = k5 = 0; last4 = last5 = 0; nres = 0
for p in PG:
    rs = []
    while len(rs) < 16:
        r = rng.randrange(2, p - 1)
        if is_good(p, r): rs.append(r)
    a4 = G.good_rows(p, rs, [1]*16); a5 = rows5(p, rs); nres += 16
    f4 = a4.sum()/16; f5 = a5.sum()/16
    if f4 < 1: k4 += 16 - int(a4.sum()); last4 = p
    if f5 < 1: k5 += 16 - int(a5.sum()); last5 = p
    lg4 += np.log(max(f4, 1/32)); lg5 += np.log(max(f5, 1/32))
gam4s = float(np.exp(8*lg4)); gam5s = float(np.exp(8*lg5))
print('  primes sampled %d, residues %d; failures: four classes %d (last at p = %d), five classes %d (last at p = %d)' % (len(PG), nres, k4, last4, k5, last5))
print('  sample estimate of the factor for good primes in (1153, 40000): four classes %.2f (LG.md 11.4: about 0.5), five classes %.1e' % (gam4s, gam5s))
print('  (windows: four classes to 67,583, five classes to 2,370,560; beyond the last failures seen the loss is taken as 0)')

# ------------------------------------------------------------ Part 5
print('Part 5: expected numbers (heuristic: independence of the primes; sample estimates from parts 3-4)')
# density of the wheel class 4 | m, n odd, 25 | m^2+n^2, 7 | m^2-n^2 among coprime pairs n < m: counted for m <= 4000
tot = cls = 0
for m in range(2, 4001):
    for n in range(1, m):
        if gcd(m, n) == 1:
            tot += 1; cls += (m % 4 == 0 and (m*m + n*n) % 25 == 0 and (m*m - n*n) % 7 == 0)
c4 = cls/tot
print('  wheel class: %d of %d coprime pairs with m <= 4000 (1/%.1f; LG.md uses 1/360)' % (cls, tot, tot/cls))
for name, pr, be, ga, c5 in (('four classes', prod4, beta4, gam4s, 1.0), ('five classes', prod5, beta5, gam5s, 0.43)):
    k = (3/pi**2)*c4*c5*pr
    print('  %s: ratios passing the primes <= 1153: %.2e * H^2 (one at H = %.2e)%s' % (name, k, k**-0.5, '' if c5 == 1 else '   [factor %.2f at the prime 5 from part 3]' % c5))
    if be > 0:
        kk = k*be*ga
        print('     with the large bad primes (%.4f) and the sampled factor %.1e for good primes above 1153: %.2e * H^2, one at H = %.2e' % (be, ga, kk, kk**-0.5))
    else:
        print('     with the large bad primes: none of the %d sampled ratios passes; beta < about %.1e' % (NS, 3/NS))
print('# matches' if ok else '# DIFFERS')
