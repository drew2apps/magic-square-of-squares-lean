"""Written by an AI model (z48), not read by a person.
z48_l9.py: L9's atlas tallies for m <= 2*10^4 recomputed from LG-C and z48's own exact tables, with no L9 or
repository code.  Ratios: coprime, 1 <= n < m <= B, 4 | m, 25 | m^2 + n^2, m^2 + n^2 not a square.
  primes p <= 1153: the verdict of z48_tables.verdicts at r = m/n mod p (depth-1 exact; bad residues valid at every
    valuation; at 13 the two residues with 13 | m^2+n^2 by z48_13: fail iff 169 does not divide m^2 + n^2);
  7: LL-7 (fails iff 7 does not divide m^2 - n^2);  2, 3, 5: pass (LL-2, LL-3, LL-5 on this set);
  bad primes q > 1153: the LG-C rule (closed forms; complete factorisations by PARI);
  good primes > 1153: not computed (L9's p = 1 mod 4 good count includes them, so only the parts listed are compared).
Compares with runs/l9/tally_2e4.txt and summary_2e4.txt of the round-18 bundle (numbers copied below)."""
import os as _os, sys as _sys
from pathlib import Path as _P
_HERE = _P(__file__).resolve().parent
_REPO = _P(_os.environ.get('MSS_REPO') or _HERE.parents[1])   # reviews/referee_z48/ -> repository root
_sys.path.insert(0, str(_HERE))
import sys, time
import numpy as np
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from z48_verdicts import verdicts, primes
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**8)
t0 = time.time(); B = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
Ms, Ns = [], []
for m in range(4, B + 1, 4):
    n = np.arange(1, m, dtype=np.int64)
    k = ((m*m + n*n) % 25 == 0) & (np.gcd(m, n) == 1)
    Ms.append(np.full(int(k.sum()), m, dtype=np.int64)); Ns.append(n[k])
M = np.concatenate(Ms); N = np.concatenate(Ns)
S = M*M + N*N; r = np.round(np.sqrt(S.astype(np.float64))).astype(np.int64); deg = (r*r == S)
M = M[~deg]; N = N[~deg]; R = len(M)
print('ratios: %d (L9: 1350269)' % R)
tally = {}        # (kind, q mod 4) -> count
byq = {}          # (q, kind) -> count, q < 60
bycls = {'octic': 0, 'm2+n2': 0, 'n': 0, 'm': 0, 'm+n': 0, 'm-n': 0}
def add(d, k, v): d[k] = d.get(k, 0) + v
# 7
r7 = np.where(N % 7 == 0, 7, (M * np.array([0, 1, 4, 5, 2, 3, 6])[N % 7]) % 7)
fail7 = ((M*M - N*N) % 7 != 0); bad7 = (M % 7 == 0) | (N % 7 == 0) | ((M*M - N*N) % 7 == 0)
add(tally, ('7g', 3), int((fail7 & ~bad7).sum())); add(tally, ('b', 3), int((fail7 & bad7).sum()))
add(byq, (7, '7g'), int((fail7 & ~bad7).sum())); add(byq, (7, 'b'), int((fail7 & bad7).sum()))
bycls['m'] += int((fail7 & (M % 7 == 0)).sum()); bycls['n'] += int((fail7 & (N % 7 == 0)).sum())
# primes 11..1153 by residue tables
for p in [p for p in primes(1153) if p >= 11]:
    V = verdicts(p)
    inv = np.zeros(p, np.int64); inv[1:] = [pow(x, -1, p) for x in range(1, p)]
    res = np.where(N % p == 0, p, (M % p) * inv[N % p] % p)
    badres = np.zeros(p + 1, bool); clsname = {}
    for x in range(p + 1):
        if x == p: c = 'n'
        elif x == 0: c = 'm'
        elif x == 1: c = 'm-n'
        elif x == p - 1: c = 'm+n'
        elif (x*x + 1) % p == 0: c = 'm2+n2'
        elif (x**8 + 14*x**4 + 1) % p == 0: c = 'octic'
        else: continue
        badres[x] = True; clsname[x] = c
    F = (V == 'F')[res]
    if p == 13:
        F |= ((V == 'U')[res]) & ((S[~deg] % 169) != 0)
    isbad = badres[res]
    gb, gg = int((F & isbad).sum()), int((F & ~isbad).sum())
    add(tally, ('b', p % 4), gb); add(tally, ('g', p % 4), gg)
    if p < 60:
        if gb: add(byq, (p, 'b'), gb)
        if gg: add(byq, (p, 'g'), gg)
    for x, c in clsname.items():
        bycls[c] += int((F & (res == x)).sum())
print('tables to 1153 done, %.1f s' % (time.time() - t0))
# bad primes above 1153: LG-C rule on complete factorisations
spf = np.zeros(2*B + 2, np.int64)
for i in range(2, 2*B + 2):
    if spf[i] == 0: spf[i::i][spf[i::i] == 0] = i
def small_primes(x):
    out = set()
    while x > 1:
        q = int(spf[x]); out.add(q); x //= q
    return out
def leg(a, q): return pow(a % q, (q - 1)//2, q) == 1
bigfail = 0
for i in range(R):
    m = int(M[i]); n = int(N[i])
    for c, x in (('m', m), ('n', n), ('m-n', m - n), ('m+n', m + n)):
        for q in small_primes(x):
            if q > 1153 and q % 4 == 1:
                ok = leg(7, q) if c in ('m', 'n') else (q % 8 == 1)
                if not ok: add(tally, ('b', 1), 1); bycls[c] += 1; bigfail += 1
    s = m*m + n*n
    q1 = m**4 - 2*m**3*n + 2*m*m*n*n + 2*m*n**3 + n**4; q2 = m**4 + 2*m**3*n + 2*m*m*n*n - 2*m*n**3 + n**4
    for c, x in (('m2+n2', s), ('Q1', q1), ('Q2', q2)):
        for q in pari.factor(x)[0]:
            q = int(q)
            if q <= 1153: continue
            assert q % 4 == 1
            if c == 'Q1': ok = leg(2, q) and leg(7, q)
            else: ok = leg(14, q)
            if not ok:
                add(tally, ('b', 1), 1); bycls['octic' if c != 'm2+n2' else 'm2+n2'] += 1; bigfail += 1
print('bad primes above 1153 done, %.1f s; failures there: %d' % (time.time() - t0, bigfail))
L9_tally = {('7g', 3): 675405, ('b', 1): 8230533, ('b', 3): 337739, ('g', 1): 25632062, ('g', 3): 2016473}
L9_byq = {(7, '7g'): 675405, (7, 'b'): 337739, (13, 'b'): 950007, (17, 'b'): 300379, (17, 'g'): 600432, (23, 'g'): 450482,
          (29, 'b'): 180075, (29, 'g'): 720627, (31, 'g'): 675814, (37, 'b'): 426636, (37, 'g'): 569000, (41, 'b'): 128268,
          (41, 'g'): 772543, (47, 'g'): 225185, (53, 'b'): 100145, (53, 'g'): 600126}
L9_cls = {'octic': 4546184, 'm2+n2': 1586273, 'n': 705097, 'm': 668440, 'm+n': 552883, 'm-n': 509395}
ok = True
if B == 20000:
    for k in sorted(L9_tally):
        mine = tally.get(k, 0)
        note = '' if k != ('g', 1) else ' (z48: good p = 1 mod 4 up to 1153 only; L9 to 67,583)'
        same = mine == L9_tally[k]
        if k != ('g', 1): ok &= same
        print('  failures %s: z48 %d, L9 %d%s%s' % (k, mine, L9_tally[k], note, '' if k == ('g', 1) else (' same' if same else ' DIFFER')))
    for k in sorted(set(L9_byq) | set(byq)):
        same = byq.get(k, 0) == L9_byq.get(k, 0); ok &= same
        print('  q < 60 %s: z48 %d, L9 %d %s' % (k, byq.get(k, 0), L9_byq.get(k, 0), 'same' if same else 'DIFFER'))
    for k in L9_cls:
        same = bycls[k] == L9_cls[k]; ok &= same
        print('  bad failures dividing %s: z48 %d, L9 %d %s' % (k, bycls[k], L9_cls[k], 'same' if same else 'DIFFER'))
elif B == 1000:   # L9's l9_tally.py on its shipped data/atlas_m1000.tsv.gz (round 18), copied
    T1 = {('7g', 3): 1702, ('b', 1): 17054, ('b', 3): 824, ('g', 3): 5027}
    Q1k = {(7, '7g'): 1702, (7, 'b'): 824, (13, 'b'): 2396, (17, 'b'): 744, (17, 'g'): 1515, (23, 'g'): 1151, (29, 'b'): 447,
           (29, 'g'): 1783, (31, 'g'): 1675, (37, 'b'): 1064, (37, 'g'): 1424, (41, 'b'): 317, (41, 'g'): 1926, (47, 'g'): 555,
           (53, 'b'): 249, (53, 'g'): 1473}
    for k in T1: ok &= tally.get(k, 0) == T1[k]
    for k in set(Q1k) | set(byq): ok &= byq.get(k, 0) == Q1k.get(k, 0)
    print('m <= 1000: kinds %s; q < 60 cells equal to L9: %s' % ({k: tally.get(k, 0) for k in T1}, all(byq.get(k, 0) == Q1k.get(k, 0) for k in set(Q1k) | set(byq))))
else:
    print(tally, byq, bycls)
print('time %.1f s' % (time.time() - t0))
print('# matches' if ok else '# DIFFERS')
