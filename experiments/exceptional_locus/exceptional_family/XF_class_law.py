"""Written by an AI model, not read by a person.

XF_class_law.py -- Theorem XF-8 of EXCEPTIONAL_FAMILY.md (sub-agent `exc`, follow-up, 29 November 2026).

Five forms of a square-type ratio m:n (m^2 + n^2 = k^2): gamma0 = mv + i nu, gamma8 = nv - i mu, (1+i)gammaL,
(1+i)gammaU as in scripts/census/cover_descent/tuple_descent.py, and the centre gamma4 = (1+i)(u + iv); classes
(d0, d8, dL, dU, d4).  By Theorem E (per form) and the law at 2: d0 = 2^e D0, d8 = 2^(1-e) D8, D0, D8 products of
primes = +-1 mod 8 of mn (the set P1); "wrong" means D0*D8 != 1.

Laws tested (stated and proved in EXCEPTIONAL_FAMILY.md, section 11):
  L1  at l | mn:                 not both l | d0 and l | d8.
  L2k at p | k:                  chi_p(d0 d8) = chi_p(2).
  L2a at p | m^2 - n^2, p = 1 mod 8:   chi_p(d0 d8) = +1.
  L3  at l | mn, l = 1 mod 8:    if l | d0: chi_l(d8 d4) = eps_l chi_l(c);  if l | d8: chi_l(d0 d4) = eps_l chi_l(c),
                                 eps_l = chi_l(1 + iota), iota^2 = -1 mod l, c = n if l | m, c = m if l | n.
Criterion S3(m, n): no assignment of the primes of P1 to (D0, D8), not both 1, satisfies L1, L2k, L2a, L3
(with chi_l(d4) = chi_l(2) = 1 and, on the square type, chi_l(c) = +1).

Part A: for every square-type ratio with r < RA and every bad prime (2, primes of mn, of m^2 - n^2, of k):
        every label tuple in the allowed set of the repository's local test (Local(...).allowed(), five forms)
        satisfies L1, L2k, L2a, L3.
Part B: the stages.  Candidates restricted by Theorem E (classes supported on 2 and primes = +-1 mod 8).  The
        tuples that pass the cumulative stages 2; + primes = +-3 mod 8 of mn; + primes = +-1 mod 8 of mn;
        + primes of m^2 - n^2; + primes of k; + good primes <= 150.  For each ratio: the first stage after which
        no wrong tuple is left; and S3 implies "none left after the primes of k".
Part C: criteria only, the 5,356 square-type ratios with m <= 30000: S1, S3, and the rank-0 criteria of XF-1/XF-4
        (copied from XF_family.py).
Run from the repository root:  python3 -I experiments/exceptional_locus/exceptional_family/XF_class_law.py
Uses sympy only.  About 5 minutes.  Not done: Part B for r >= RA; good primes above 150 in Part B.
"""
import sys, pathlib, time
from math import gcd, isqrt
from itertools import product
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / 'scripts' / 'census' / 'cover_descent'))
from tuple_descent import Local, magic, sqf
from sympy import factorint, primerange, isprime
print("Written by an AI model, not read by a person.")
RA = 36; MMAX = 30000

def leg(a, p): return 1 if pow(a % p, (p - 1)//2, p) == 1 else -1
def iota(l): return next(x for x in range(2, l) if (x*x + 1) % l == 0)
_eps = {}
def eps(l):
    if l not in _eps: _eps[l] = leg(1 + iota(l), l)
    return _eps[l]
def S3(m, n, k):
    P1 = [l for l in sorted(factorint(m*n)) if l % 8 in (1, 7)]
    Q = sorted(factorint(k)) + [p for p in sorted(factorint(m*m - n*n)) if p % 8 == 1]
    for asg in product((0, 1, 2), repeat=len(P1)):
        if not any(asg): continue
        D0 = D8 = 1
        for l, x in zip(P1, asg):
            if x == 1: D0 *= l
            if x == 2: D8 *= l
        if any(leg(D0*D8, p) == -1 for p in Q): continue
        good = True
        for l, x in zip(P1, asg):
            if l % 8 != 1 or x == 0: continue
            c = n if m % l == 0 else m
            if leg(D8 if x == 1 else D0, l) != eps(l)*leg(c, l): good = False; break
        if good: return False, (D0, D8)
    return True, None

ok = True; t0 = time.time()
pairs = []
for r in range(2, RA):
    for s in range(1, r):
        if gcd(r, s) == 1 and (r - s) % 2 == 1:
            pairs.append((max(r*r - s*s, 2*r*s), min(r*r - s*s, 2*r*s)))
pairs.sort()
def divs(P):
    ds = [1]
    for q in P: ds += [x*q for x in ds]
    return ds
def join(dv, loc):
    S = [()]
    for j in range(len(dv)):
        projs = [(L, set(a[:j + 1] for a in al), {d: L.dlabel(d) for d in dv[j]}) for L, al in loc]
        new = []
        for s in S:
            keys = [tuple(L.dlabel(d) for d in s) for (L, _, _) in projs]
            for d in dv[j]:
                if all(keys[i] + (lab[d],) in proj for i, (L, proj, lab) in enumerate(projs)): new.append(s + (d,))
        S = new
    return S
ORDER = ['2', 'mn, +-3 mod 8', 'mn, +-1 mod 8', 'm^2-n^2', 'k', 'good <= 150']
lawA = {'L1': [0, 0], 'L2k': [0, 0], 'L2a': [0, 0], 'L3': [0, 0]}          # [label tuples tested, violations]
first = {}; s3_cnt = 0; s3_bad = 0; nonS1 = 0; counter = []
for (m, n) in pairs:
    k = isqrt(m*m + n*n); fm = factorint(m*n); fab = factorint(m*m - n*n); fk = factorint(k)
    forms, sup, known = magic(m, n); forms = list(forms) + [((1, 1), (-1, 1))]
    P1 = [l for l in sorted(fm) if l % 8 in (1, 7)]
    dv = [divs([2] + P1), divs([2] + P1), divs([2] + sorted(fab)), divs([2] + sorted(fab)), [1, 2]]
    stage = {'2': [2], 'mn, +-3 mod 8': [p for p in sorted(fm) if p % 8 in (3, 5)], 'mn, +-1 mod 8': P1,
             'm^2-n^2': sorted(fab), 'k': sorted(fk)}
    bad = set(p for v in stage.values() for p in v)
    stage['good <= 150'] = [p for p in primerange(3, 151) if p not in bad]
    loc = []; hist = []
    for st in ORDER:
        for p in stage[st]:
            L = Local(forms, p, 12 if p == 2 else (6 if p < 50 else 3)); al = L.allowed(); loc.append((L, al))
            if st == 'good <= 150' or p == 2: continue
            for t in al:                                       # Part A: the laws on the whole allowed set at p
                if st.startswith('mn'):
                    lawA['L1'][0] += 1; lawA['L1'][1] += (t[0][0] == 1 and t[1][0] == 1)
                    if p % 8 == 1 and t[0][0] + t[1][0] == 1:
                        c = n if m % p == 0 else m; other = t[1] if t[0][0] == 1 else t[0]
                        want = eps(p)*leg(c, p)
                        got = (1 if other[1] == 0 else -1)*(1 if t[4][1] == 0 else -1)
                        lawA['L3'][0] += 1; lawA['L3'][1] += (other[0] != 0 or got != want)
                elif st == 'k':
                    lawA['L2k'][0] += 1
                    lawA['L2k'][1] += (t[0][0] != 0 or t[1][0] != 0 or (1 if (t[0][1] + t[1][1]) % 2 == 0 else -1) != leg(2, p))
                elif p % 8 == 1:
                    lawA['L2a'][0] += 1
                    lawA['L2a'][1] += (t[0][0] != 0 or t[1][0] != 0 or (t[0][1] + t[1][1]) % 2 != 0)
        S = join(dv, loc)
        hist.append((st, sum(1 for t in S if sqf(t[0]*t[1]) != 2)))
    S1 = not P1
    f = next((st for st, w in hist if w == 0), 'not by the good primes <= 150')
    if not S1:
        nonS1 += 1; first[f] = first.get(f, 0) + 1
        if f in ('good <= 150', 'not by the good primes <= 150'): counter.append((m, n))
    c3, wit = S3(m, n, k)
    if c3:
        s3_cnt += 1
        if dict(hist)['k'] != 0: s3_bad += 1
print('A: square-type ratios with r < %d: %d (m <= %d); five forms; laws on every label tuple of the allowed sets at the bad primes' % (RA, len(pairs), pairs[-1][0]))
for name in ('L1', 'L2k', 'L2a', 'L3'): print('A:   %s: %d label tuples tested, %d violations' % (name, lawA[name][0], lawA[name][1]))
ok &= all(v[1] == 0 for v in lawA.values())
print('B: ratios without S1: %d; first stage after which no tuple with d0*d8 != 2 is left:' % nonS1)
for st in ORDER + ['not by the good primes <= 150']:
    if st in first: print('B:   %-32s %d' % (st, first[st]))
print('B: ratios (without S1) where the wrong tuples die only at good primes or later: %s' % counter)
print('B: S3 holds at %d of the %d ratios; of these, a wrong tuple left after the primes of k: %d' % (s3_cnt, len(pairs), s3_bad))
ok &= s3_bad == 0
# Part C (criteria only)
def corank(al, be, k):
    A = sorted(factorint(abs(al))); B = [q for q in sorted(factorint(abs(be))) if q % 8 == 1]; K = sorted(factorint(k))
    P = [(0, p) for p in A] + [(1, q) for q in B] + [(2, l) for l in K]
    nn = len(P); M = [[(1 - leg(pj, pi))//2 if ti != tj else 0 for (tj, pj) in P] for (ti, pi) in P]; rk = 0
    for c in range(nn):
        piv = next((i for i in range(rk, nn) if M[i][c]), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        for i in range(nn):
            if i != rk and M[i][c]: M[i] = [x ^ y for x, y in zip(M[i], M[rk])]
        rk += 1
    return nn - rk
def closed(r, s, a, b, k, fb):
    p = abs(a); t = -1 if (s % 4 == 0 and a < 0) else 1
    if p % 32 not in (1, 15): t = -t
    for q, e in fb.items():
        if e % 2 and leg(k, q) == -1 and leg(p, q) == -1: t = -t
    return t
rank0 = {}
R = isqrt(2*MMAX) + 2
for r in range(1, R, 2):
    for s in range(-R - (R % 2), R, 2):
        if s == 0 or gcd(r, s) != 1: continue
        a = r*r - 2*r*s - s*s; b = r*r + 2*r*s - s*s; k = r*r + s*s
        m = (abs(a) + abs(b))//2; n = abs(abs(b) - abs(a))//2
        if m > MMAX: continue
        z = corank(a, b, k) == 0
        if not z and abs(a) > 1 and isprime(abs(a)) and isprime(k):
            fb = factorint(abs(b))
            if all(q % 8 == 7 for q in fb): z = (a % 16 == 9) or closed(r, s, a, b, k, fb) == -1
        rank0[(m, n)] = rank0.get((m, n), False) or z
N = len(rank0); cS1 = cS3 = cR = cRS1 = cRS3 = 0
for (m, n), z in rank0.items():
    k = isqrt(m*m + n*n); s1 = not any(l % 8 in (1, 7) for l in factorint(m*n)); s3 = S3(m, n, k)[0]
    assert s3 or not s1
    cS1 += s1; cS3 += s3; cR += z; cRS1 += (z and s1); cRS3 += (z and s3)
print('C: square-type ratios with m <= %d: %d; S1: %d; S3: %d (S1 implies S3)' % (MMAX, N, cS1, cS3))
print('C: rank 0 by XF-1 or XF-4: %d; with S1: %d; with S3 (closed by XF-8, given step (C)): %d' % (cR, cRS1, cRS3))
ok &= N == 5356
print('run time %s' % ('under 8 minutes' if time.time() - t0 < 480 else 'over 8 minutes'))
print('# matches' if ok else '# DIFFERS')
