"""Written by an AI model (z48), not read by a person.
z48_survivor.py: the single non-degenerate survivor of lg_sieve to 3e8, (224032728, 55281971), with z48's own code:
factorisations (sympy), the LG-C rule at every bad prime (own implementation of the table), and the exact test
z48_local.passes at every bad prime below 4e6 and every prime 11..5000 (both tuples)."""
import os as _os, sys as _sys
from pathlib import Path as _P
_HERE = _P(__file__).resolve().parent
_REPO = _P(_os.environ.get('MSS_REPO') or _HERE.parents[2])   # reviews/referee_z48/ -> repository root
_sys.path.insert(0, str(_HERE))
import sys, time
from sympy import factorint, primerange
from z48_local import passes, leg, TAUP, TAUM
t0 = time.time()
m, n = 224032728, 55281971
Q1 = m**4 - 2*m**3*n + 2*m*m*n*n + 2*m*n**3 + n**4
Q2 = m**4 + 2*m**3*n + 2*m*m*n*n - 2*m*n**3 + n**4
assert Q1*Q2 == m**8 + 14*m**4*n**4 + n**8
print('m %% 4 = %d, (m^2+n^2) %% 25 = %d, (m^2-n^2) %% 7 = %d' % (m % 4, (m*m + n*n) % 25, (m*m - n*n) % 7))
F = {}
for name, x in (('m', m), ('n', n), ('m-n', m - n), ('m+n', m + n), ('m2+n2', m*m + n*n), ('Q1', Q1), ('Q2', Q2)):
    f = factorint(x); F[name] = f; print('  %s = %s' % (name, f))
def rule(q, cls):
    if cls in ('m', 'n'): return q % 4 == 3 or leg(7, q) == 1
    if cls in ('m-n', 'm+n'): return q % 4 == 3 or q % 8 == 1
    if cls == 'm2+n2': return leg(14, q) == 1
    if cls == 'Q1': return leg(2, q) == 1 and leg(7, q) == 1
    if cls == 'Q2': return leg(14, q) == 1
fails = []
for cls, f in F.items():
    for q, e in f.items():
        if q <= 7: continue
        r = rule(q, cls)
        ex = None
        if q < 4 * 10**6:
            P = 8 if q < 10**4 else 4
            ex = passes(m, n, TAUP, q, prec=P); assert ex == passes(m, n, TAUM, q, prec=P)
        print('  bad prime %d (%s, exponent %d, q mod 8 = %d): closed form %s; exact test %s'
              % (q, cls, e, q % 8, 'pass' if r else 'FAIL', '-' if ex is None else ('pass' if ex else 'FAIL')))
        if ex is not None and ex != r: print('    MISMATCH'); fails.append('mismatch')
        if not r: fails.append(q)
badset = {q for f in F.values() for q in f}
good_fail = []
for p in primerange(11, 5001):
    if p in badset: continue
    a = passes(m, n, TAUP, p, prec=8)
    if not a: good_fail.append(p)
print('good primes 11..5000 at which tau+ fails (exact test): %s' % good_fail)
print('time %.1f s' % (time.time() - t0))
print('# matches' if 'mismatch' not in fails and 3443893 in fails and good_fail == [1277] else '# DIFFERS')
