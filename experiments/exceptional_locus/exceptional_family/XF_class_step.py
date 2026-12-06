"""Written by an AI model, not read by a person.

XF_class_step.py -- test of Theorem XF-5 (the weak class step) of EXCEPTIONAL_FAMILY.md against the repository's
first descent scripts/census/cover_descent/tuple_descent.py (sub-agent `exc`, 29 November 2026).

For every square-type ratio (m, n) = (r^2 - s^2, 2 r s) up to order with r < RMAX: run `descend` (the four rational
classes d0, d8, dL, dU; all bad primes and the good primes up to 150, then up to 600 if more than the two degenerate
tuples are left) and record
  S1    : no prime = +-1 mod 8 divides m n                    (the hypothesis of XF-5)
  weak  : every surviving tuple has d0 * d8 = 2 modulo squares  (what the curve E_b needs: class d = 1)
  only  : only the two degenerate tuples survive                (the full step (A))
  thmE  : every odd prime of d0, d8, dL, dU of a surviving tuple is = +-1 mod 8, d0 * d8 is even
XF-5 says S1 implies weak for every solution; here it is compared with what the local descent leaves.
Run from the repository root:  python3 -I experiments/exceptional_locus/exceptional_family/XF_class_step.py
Uses sympy only (through tuple_descent.py).  About 3 minutes.  Not done: ratios with r >= RMAX.
"""
import sys, pathlib, time
from math import gcd
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / 'scripts' / 'census' / 'cover_descent'))
from tuple_descent import magic, descend, sqf
from sympy import factorint
print("Written by an AI model, not read by a person.")
RMAX = 45
pairs = []
for r in range(2, RMAX):
    for s in range(1, r):
        if gcd(r, s) == 1 and (r - s) % 2 == 1:
            pairs.append((max(r*r - s*s, 2*r*s), min(r*r - s*s, 2*r*s)))
pairs.sort(); t0 = time.time()
st = {}; thmE_bad = 0; seven = {'7|mn': 0, '7|mn and S1': 0, '7|m^2-n^2': 0, '7|mn, a surviving tuple with 7|d0*d8': 0}; exc = []
for (m, n) in pairs:
    forms, sup, known = magic(m, n)
    S, used, sizes = descend(forms, sup, known, 150)
    if S != known: S, used, sizes = descend(forms, sup, known, 600)
    S1 = not any(p % 8 in (1, 7) for p in factorint(m*n))
    weak = all(sqf(t[0]*t[1]) == 2 for t in S); only = (S == known)
    assert len(known) == 2 and all(sqf(t[0]*t[1]) == 2 for t in known)
    for t in S:
        if any(p != 2 and p % 8 not in (1, 7) for d in t for p in factorint(d)) or (t[0]*t[1]) % 2: thmE_bad += 1
    key = (S1, weak, only); st[key] = st.get(key, 0) + 1
    if (m*n) % 7 == 0:
        seven['7|mn'] += 1; seven['7|mn and S1'] += S1
        if any((t[0]*t[1]) % 7 == 0 for t in S): seven['7|mn, a surviving tuple with 7|d0*d8'] += 1
    else:
        assert (m*m - n*n) % 7 == 0; seven['7|m^2-n^2'] += 1
    if not only: exc.append((m, n, len(S)))
print('square-type ratios with r < %d: %d' % (RMAX, len(pairs)))
for key in sorted(st): print('  S1 %s, weak %s, only the degenerate tuples %s: %d' % (key + (st[key],)))
print('ratios where more than the two degenerate tuples survive (good primes to 600): %s' % exc)
print('surviving tuples violating Theorem E per form or with d0*d8 odd: %d' % thmE_bad)
print('the prime 7: %s' % sorted(seven.items()))
ok = all(k[1] for k in st) and thmE_bad == 0 and seven['7|mn and S1'] == 0 and seven['7|mn, a surviving tuple with 7|d0*d8'] == 0
print('run time %s' % ('under 6 minutes' if time.time() - t0 < 360 else 'over 6 minutes'))
print('# matches' if ok else '# DIFFERS')
