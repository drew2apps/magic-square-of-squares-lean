"""Written by an AI model, not read by a person.

lg_search.py: the direct experiment of LG.md section 10.  All coprime m > n > 0 with 25 | m^2 + n^2 and 7 | m^2 - n^2,
m <= H, non-degenerate; tau+ = (2,1,1,7) (tau- passes with it, LL-S).
 Part 1 (4 | m, m <= H1): for every ratio the five bad-prime classes by the closed forms LG-1..LG-6 (complete
   factorisation of m, n, m-n, m+n, m^2+n^2, Q1, Q2), the first failing class and prime; for the ratios that pass all
   five: cross-check against ll_lib.exact_allowed at every bad prime < XB, then the good primes (p = 1 mod 4 below
   67,583, p = 7 mod 8 below 1154) in increasing order, first killing prime recorded.
 Part 2: exact local densities f_p (residue tables modulo p, 11 <= p <= B) and the count expected from them.
 Part 3 (every m, m <= H3, vectorised): how many ratios pass every odd prime, by 2-adic class of (m, n).
Run from the repository root:  python3 -I experiments/local_laws_and_pairings/weak_form_tau/lg_search.py
Needs numpy and cypari2.  Deterministic.  Last line: # matches / # DIFFERS (internal cross-checks only).
"""
import sys, time
from math import gcd, isqrt
from pathlib import Path
import numpy as np
import cypari2
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'local_law_2_5'))
from ll_lib import exact_allowed, tuple_label, TAU
pari = cypari2.Pari()
H1, H3, B, XB, WIN1, WIN3 = 20000, 60000, 1153, 1500, 67583, 1154
TAUP = (2, 1, 1, 7)
def leg(a, p):
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p - 1)//2, p) == 1 else -1)
def Q1(m, n): return m**4 - 2*m**3*n + 2*m*m*n*n + 2*m*n**3 + n**4
def Q2(m, n): return m**4 + 2*m**3*n + 2*m*m*n*n - 2*m*n**3 + n**4
def primes_upto(N):
    s = bytearray([1])*(N + 1); s[0] = s[1] = 0
    for i in range(2, isqrt(N) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [p for p in range(N + 1) if s[p]]
PR = primes_upto(WIN1)
def chitab(p):
    c = -np.ones(p, dtype=np.int8); c[(np.arange(1, p, dtype=np.int64)**2) % p] = 1; c[0] = 0
    return c
def sqrtm1(p): return next(x for x in range(2, p) if (x*x + 1) % p == 0)

def good_rows(p, MU, NN):
    """For arrays MU, NN (the ratio MU:NN modulo p, assumed a good residue): does tau+ pass at p?  Enumerates t in P^1(F_p)."""
    MU = np.asarray(MU, dtype=np.int64).reshape(-1, 1) % p; NN = np.asarray(NN, dtype=np.int64).reshape(-1, 1) % p
    c = chitab(p); u = np.concatenate([np.arange(p, dtype=np.int64), [1]]).reshape(1, -1)
    v = np.concatenate([np.ones(p, dtype=np.int64), [0]]).reshape(1, -1)
    re = [MU*v, NN*v, (MU + NN)*(u - v), (MU - NN)*(u - v)]; im = [NN*u, -MU*u, (MU - NN)*(u + v), (MU + NN)*(u + v)]
    if p % 4 == 1:
        io = sqrtm1(p); npos = np.zeros((MU.shape[0], p + 1), dtype=np.int8); nneg = npos.copy()
        for d, a, b in zip(TAUP, re, im):
            for s in (1, -1):
                x = c[(d*(a + s*io*b)) % p]; npos += x == 1; nneg += x == -1
        return (((npos == 0) | (nneg == 0)) & (npos + nneg >= 7)).any(axis=1)
    okk = np.ones((MU.shape[0], p + 1), dtype=bool)
    for a, b in zip(re, im): okk &= c[(a*a + b*b) % p] == 1
    return okk.any(axis=1)

def bad_rule(p, m, n):
    """Closed form at an odd prime p >= 11 dividing m n (m^4 - n^4) Q1 Q2; None if p is good for the ratio."""
    if (m*n) % p == 0: return p % 4 == 3 or leg(7, p) == 1
    if (m*m - n*n) % p == 0: return p % 4 == 3 or p % 8 == 1
    if (m*m + n*n) % p == 0: return leg(14, p) == 1 and (p != 13 or (m*m + n*n) % 169 == 0)
    if Q1(m, n) % p == 0: return leg(2, p) == 1 and leg(7, p) == 1
    if Q2(m, n) % p == 0: return leg(14, p) == 1
    return None

def table(p):
    """T[r] for r = m/n mod p (index p: n = 0): tau+ passes at p; bad residues by the closed forms (valuation 1)."""
    T = np.zeros(p + 1, dtype=bool); G = np.zeros(p + 1, dtype=bool)
    good = [r for r in range(p) if bad_rule(p, r, 1) is None]
    if good:
        if p % 8 == 3: T[good] = True                      # quoted: never kills (checked for p < 200 below)
        else: T[good] = good_rows(p, good, [1]*len(good))
        G[good] = True
    for r in range(p):
        b = bad_rule(p, r, 1)
        if b is not None: T[r] = b and not (p == 13 and (r*r + 1) % 13 == 0)
    T[p] = bad_rule(p, 1, 0)
    return T, G

ok = True; t0 = time.time()
# ---- tables and exact local densities -------------------------------------------------------------------------------
TB = {}; dens = {}
for p in PR:
    if 11 <= p <= B:
        T, G = table(p); TB[p] = T; dens[p] = (int(T.sum()), p + 1, int((T & G).sum()), int(G.sum()))
chk = bad = 0
for p in [q for q in PR if 11 <= q < 200 and q % 8 == 3]:
    good = [r for r in range(p) if bad_rule(p, r, 1) is None]
    chk += len(good); bad += int((~good_rows(p, good, [1]*len(good))).sum())
print('check: good residues at p = 3 mod 8, p < 200: %d residues, %d killed' % (chk, bad)); ok &= bad == 0
chk = bad = 0
for p in [q for q in PR if 11 <= q <= 61]:
    lab = tuple_label(TAUP, p)
    for r in range(1, p):
        m, n = r + p*(3 + r % 5), 1 + p*0
        if gcd(m, n) != 1 or m*n*(m*m - n*n) == 0: continue
        if bad_rule(p, m, n) is not None and any(q(m, n) % (p*p) == 0 for q in (lambda a, b: a*a + b*b, Q1, Q2)): continue
        chk += 1; bad += (lab in exact_allowed(p, m, n)) != bool(TB[p][r] if not (p == 13 and (m*m+n*n) % 169 == 0) else True)
print('check: tables against ll_lib.exact_allowed, all residues 1..p-1, 11 <= p <= 61: %d cases, %d differ' % (chk, bad)); ok &= bad == 0

# ---- enumeration -----------------------------------------------------------------------------------------------------
def enum(H, four):
    ms = []; ns = []
    cls = [(a, b) for a in range(175) for b in range(175) if (a*a + b*b) % 25 == 0 and (a*a - b*b) % 7 == 0 and (a % 5 or b % 5) and (a % 7 or b % 7)]
    by = {}
    for a, b in cls: by.setdefault(a, []).append(b)
    for m in range(4 if four else 2, H + 1, 4 if four else 1):
        for b in by.get(m % 175, ()):
            n = np.arange(b if b else 175, m, 175, dtype=np.int64)
            if len(n): ms.append(np.full(len(n), m, dtype=np.int64)); ns.append(n)
    m = np.concatenate(ms); n = np.concatenate(ns)
    k = np.gcd(m, n) == 1; m, n = m[k], n[k]
    c = m*m + n*n; r = np.sqrt(c.astype(np.float64)).round().astype(np.int64); r2 = np.sqrt(c/2).round().astype(np.int64)
    k = (r*r != c) & (2*r2*r2 != c)
    return m[k], n[k]
def sieve(m, n):
    alive = np.ones(len(m), dtype=bool)
    for p in sorted(TB):
        inv = np.array([pow(x, -1, p) if x else 0 for x in range(p)], dtype=np.int64)
        nm = n % p; idx = np.where(nm == 0, p, (m % p)*inv[nm] % p)
        t = TB[p][idx]
        if p == 13: t |= (m*m + n*n) % 169 == 0
        alive &= t
    return alive
def fac(N): 
    f = pari.factor(N); return [(int(f[0][i]), int(f[1][i])) for i in range(len(f[0]))]
def classes(m, n):
    """The five bad-prime classes: (passes, smallest failing prime or 0) each; primes 2, 3, 5, 7 are not judged here."""
    out = []
    for name, N in (('mn', m*n), ('m2-n2', m*m - n*n), ('m2+n2', m*m + n*n), ('Q1', Q1(m, n)), ('Q2', Q2(m, n))):
        f = [p for p, e in fac(N) if p > 7]; fails = [p for p in f if not bad_rule(p, m, n)]
        out.append((name, not fails, min(fails) if fails else 0, f))
    return out
def good_stage(m, n, badset, start=11):
    """First good prime that kills tau+ (0 if none), primes from start upward within the windows."""
    for p in PR:
        if p < start or p in badset or p % 8 == 3: continue
        if p % 4 == 3 and p >= WIN3: continue
        if not good_rows(p, [m], [n])[0]: return p
    return 0

# ---- Part 1 ----------------------------------------------------------------------------------------------------------
m1, n1 = enum(H1, True); N1 = len(m1)
print('\nPART 1.  4 | m, 25 | m^2+n^2, 7 | m^2-n^2, coprime, non-degenerate, m <= %d: %d ratios' % (H1, N1))
names = ['mn', 'm2-n2', 'm2+n2', 'Q1', 'Q2']; sep = dict.fromkeys(names, 0); first = {}; allfive = []
for m, n in zip(m1.tolist(), n1.tolist()):
    cl = classes(m, n); f1 = None
    for name, okc, p, f in cl:
        sep[name] += okc
        if not okc and f1 is None: f1 = (name, p)
    if f1 is None: allfive.append((m, n, set(p for c in cl for p in c[3])))
    else: first[f1[0]] = first.get(f1[0], 0) + 1
print('  pass each class separately:', ', '.join('%s %d (%.4f)' % (k, sep[k], sep[k]/N1) for k in names))
exp5 = N1
for k in names: exp5 *= sep[k]/N1
print('  pass all five bad-prime classes: observed %d; product of the five frequencies times N: %.1f' % (len(allfive), exp5))
print('  first failing class (order mn, m2-n2, m2+n2, Q1, Q2):', ', '.join('%s %d' % (k, first.get(k, 0)) for k in names))
# cross-check of the closed forms on the ratios that pass all five, bad primes < XB
chk = bad = 0; lab_cache = {}
for m, n, bs in allfive:
    for p in sorted(bs):
        if p < XB:
            chk += 1; bad += tuple_label(TAUP, p) not in exact_allowed(p, m, n)
print('  cross-check: ll_lib.exact_allowed at every bad prime 7 < p < %d of these ratios: %d (ratio, prime) cases, %d fail' % (XB, chk, bad)); ok &= bad == 0
kill = {}; survivors = []
gp = [p for p in PR if p >= 11 and p % 8 != 3 and (p % 4 == 1 or p < WIN3)]
reach = dict.fromkeys(gp[:12], 0); passd = dict.fromkeys(gp[:12], 0)
for m, n, bs in allfive:
    p = good_stage(m, n, bs)
    if p == 0: survivors.append((m, n))
    else: kill[p] = kill.get(p, 0) + 1
    for q in gp[:12]:
        if p and p < q: break
        if q in bs: continue
        reach[q] += 1; passd[q] += (p == 0 or p > q)
print('  good primes on these %d ratios: killed first at' % len(allfive), ', '.join('%d: %d' % kv for kv in sorted(kill.items())))
print('  per prime (ratios reaching it with the prime good: passed / reached; exact density of passing good residues):')
print('   ', ', '.join('%d: %d/%d (%.3f)' % (q, passd[q], reach[q], dens[q][2]/max(dens[q][3], 1)) for q in gp[:12] if dens[q][3]))
print('  RATIOS PASSING EVERY PRIME (closed forms at bad primes, good primes in the window): %d %s' % (len(survivors), survivors[:5]))

# ---- Part 2 ----------------------------------------------------------------------------------------------------------
print('\nPART 2.  exact local densities f_p = (passing residues)/(p + 1), bad residues by the closed forms (valuation 1)')
prod = 1.0; line = []
for p in sorted(dens):
    prod *= dens[p][0]/dens[p][1]
    if p in (13, 17, 29, 37, 41, 53, 61, 73, 97, 101, 197, 397, 601, 797, 997, 1153): line.append('%d: %.2e' % (p, prod))
print('  cumulative product over 11 <= p <= P:', ', '.join(line))
al = sieve(m1, n1)
print('  ratios of Part 1 passing every table prime 11..%d: observed %d, expected N * product = %.3g' % (B, int(al.sum()), N1*prod))
for P in (17, 29, 41, 61):
    pr = 1.0; a = np.ones(N1, dtype=bool)
    for p in sorted(TB):
        if p > P: break
        pr *= dens[p][0]/dens[p][1]
        inv = np.array([pow(x, -1, p) if x else 0 for x in range(p)], dtype=np.int64); nm = n1 % p
        t = TB[p][np.where(nm == 0, p, (m1 % p)*inv[nm] % p)]
        if p == 13: t = t | ((m1*m1 + n1*n1) % 169 == 0)
        a &= t
    print('    primes 11..%d: observed %d, expected %.1f' % (P, int(a.sum()), N1*pr))

# ---- Part 3 ----------------------------------------------------------------------------------------------------------
m3, n3 = enum(H3, False); N3 = len(m3)
def cls2(m, n):
    if m % 4 == 0: return '4 | m'
    if n % 4 == 0: return '4 | n'
    if m % 2 == 0 or n % 2 == 0: return '2 || mn'
    return 'm, n odd'
al = sieve(m3, n3); S = list(zip(m3[al].tolist(), n3[al].tolist()))
print('\nPART 3.  every m <= %d (25 | m^2+n^2, 7 | m^2-n^2, coprime, non-degenerate): %d ratios; %d pass every table prime 11..%d' % (H3, N3, len(S), B))
tot = {}; full = {}
for m, n in S:
    c = cls2(m, n); tot[c] = tot.get(c, 0) + 1
    cl = classes(m, n)
    if all(x[1] for x in cl):
        bs = set(p for x in cl for p in x[3])
        if good_stage(m, n, bs, start=B + 1) == 0: full.setdefault(c, []).append((m, n))
    print('   survivor of the tables: (%d, %d) [%s]: classes failing: %s' % (m, n, c, ', '.join('%s at %d' % (x[0], x[2]) for x in cl if not x[1]) or 'none'))
print('  table survivors by 2-adic class:', tot, '; passing every odd prime:', {k: v for k, v in full.items()})
exp3 = N3
for p in dens: exp3 *= dens[p][0]/dens[p][1]
print('  expected number of table survivors from the densities: %.3g' % exp3)
print('# matches' if ok else '# DIFFERS')
