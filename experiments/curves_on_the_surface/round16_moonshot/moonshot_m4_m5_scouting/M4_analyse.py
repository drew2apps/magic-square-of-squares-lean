"""Written by an AI model, not read by a person.

M4_analyse.py -- lane M4, first computation, part 2: reads M4_scan.jsonl (written by M4_scan.py; 1,954 ratios of
the two degenerate types with m <= 6400) and prints the comparison "descent set versus degenerate tuples".

Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m4_m5_scouting/M4_analyse.py
Standard library and sympy.  A few seconds.  Facts printed depend only on the file.
Expected ratios are recomputed here (every coprime m > n > 0, m <= 6400, of the two types), so a missing or
duplicated line of the checkpoint file is detected.
"""
import sys, pathlib, json
from math import gcd, isqrt
from sympy import factorint
HERE = pathlib.Path(__file__).resolve().parent
print('Written by an AI model, not read by a person.')
MMAX = 6400
def sqf(x):
    r = 1
    for q, e in factorint(abs(x)).items():
        if e % 2: r *= q
    return r
rows = {}
for l in (HERE / 'M4_scan.jsonl').read_text().splitlines():
    if l.strip():
        d = json.loads(l); rows[(d['m'], d['n'])] = d
exp = []
for m in range(2, MMAX + 1):
    for n in range(1, m):
        if gcd(m, n) != 1: continue
        S = m*m + n*n
        if isqrt(S)**2 == S: exp.append((m, n, 'sq'))
        elif isqrt(2*S)**2 == 2*S: exp.append((m, n, 'tw'))
ok = set((m, n) for m, n, _ in exp) == set(rows) and all(rows[(m, n)]['type'] == ty for m, n, ty in exp)
print('ratios of the two types with m <= %d: %d (square type %d, twice-square type %d); all present in the scan: %s'
      % (MMAX, len(exp), sum(1 for e in exp if e[2] == 'sq'), sum(1 for e in exp if e[2] == 'tw'), ok))
for lim in (3000, MMAX):
    for ty in ('sq', 'tw'):
        X = [rows[(m, n)] for m, n, t in exp if t == ty and m <= lim]
        two = sum(1 for d in X if len(d['known']) == 2)
        eq150 = sum(1 for d in X if d['pmax'] == 150)
        eq600 = sum(1 for d in X if d['S'] == d['known'])
        cont = sum(1 for d in X if all(k in d['S'] for k in d['known']))
        print('  m <= %d, %s: %d ratios; two distinct degenerate tuples at %d; descent set = degenerate tuples after the good primes to 150: %d;'
              ' after 600: %d; degenerate tuples always in the set: %s' % (lim, ty, len(X), two, eq150, eq600, cont == len(X)))
        ok = ok and cont == len(X) and two == len(X)
exc = [rows[(m, n)] for m, n, t in exp if rows[(m, n)]['S'] != rows[(m, n)]['known']]
print('ratios where the bad primes and the good primes to 600 leave more than the degenerate tuples: %d' % len(exc))
for d in exc:
    m, n = d['m'], d['n']; a, b = m - n, m + n
    extra = [t for t in d['S'] if t not in d['known']]
    q = sorted(set(tuple(sqf(x*y) for x, y in zip(t, k)) for t in extra for k in d['known']))
    print('  (%d,%d) %s: m-n = %s, m+n = %s, m^2+n^2 = %s' % (m, n, d['type'], dict(factorint(a)), dict(factorint(b)), dict(factorint(m*m + n*n))))
    print('     degenerate %s  extra %s  quotients %s' % (d['known'], extra, q))
    # is the extra tuple the degenerate tuple of another ratio?  (dL, dU) = (a', b') would need a'^2 + b'^2 = 2 k'^2
    for t in extra:
        x, y = (t[2], t[3]) if d['type'] == 'sq' else (t[0], t[1])
        print('     extra pair (%d, %d): x^2 + y^2 = %d, twice a square: %s; a square: %s'
              % (x, y, x*x + y*y, (x*x + y*y) % 2 == 0 and isqrt((x*x + y*y)//2)**2 == (x*x + y*y)//2, isqrt(x*x + y*y)**2 == x*x + y*y))
# the weak statement: d0*d8 = 2 (square type), dL*dU = 2 (twice-square type) at every tuple left
weak = all(sqf(t[0]*t[1]) == 2 for d in rows.values() if d['type'] == 'sq' for t in d['S']) and \
       all(sqf(t[2]*t[3]) == 2 for d in rows.values() if d['type'] == 'tw' for t in d['S'])
print('every tuple left has d0*d8 = 2 (square type), dL*dU = 2 (twice-square type): %s' % weak)
# partner symmetry: the scan of (m+n, m-n) is the scan of (m, n) with (d0, d8) and (dL, dU) exchanged?
sym = 0; tot = 0
for (m, n, ty) in exp:
    if ty != 'sq' or m + n > MMAX: continue
    tot += 1
    A = sorted(tuple(t) for t in rows[(m, n)]['S']); B = sorted((t[2], t[3], t[0], t[1]) for t in rows[(m + n, m - n)]['S'])
    B2 = sorted((t[3], t[2], t[1], t[0]) for t in rows[(m + n, m - n)]['S'])
    sym += (A == B or A == B2)
print('square-type ratios whose partner (m+n, m-n) is in the scan: %d; descent sets correspond under the exchange of (d0,d8) and (dL,dU): %d' % (tot, sym))
ok = ok and weak and len(exc) == 5
print('# matches' if ok else '# DIFFERS')
