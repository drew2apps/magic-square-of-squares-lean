"""Written by an AI model, not read by a person.

XF_class_step2.py -- extension of XF_class_step.py (sub-agent `exc`, follow-up, 29 November 2026).

Same test with the repository's first descent (scripts/census/cover_descent/tuple_descent.py, four classes, bad primes and
good primes up to 150, then 600 when more than the two degenerate tuples are left) for the square-type ratios with
RMIN <= r < RMAX, and the surviving tuples of the one exception found before, (2664, 73).
  weak : every surviving tuple has d0 * d8 = 2 modulo squares;  only : only the two degenerate tuples survive.
Run from the repository root:  python3 -I experiments/exceptional_locus/exceptional_family/XF_class_step2.py
Uses sympy only.  About 6 minutes.  Not done: r >= RMAX.
"""
import sys, pathlib, time
from math import gcd
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / 'scripts' / 'census' / 'cover_descent'))
from tuple_descent import magic, descend, sqf
from sympy import factorint
print("Written by an AI model, not read by a person.")
RMIN, RMAX = 45, 58
forms, sup, known = magic(2664, 73)
S, used, sizes = descend(forms, sup, known, 600)
print('(2664,73): r, s = 37, 36; a = 2591 (prime), b = 2737 = 7*17*23, k = 2665 = 5*13*41')
print('(2664,73): degenerate tuples %s' % (known,))
print('(2664,73): tuples left after the bad primes and the good primes to 600: %s' % (S,))
print('(2664,73): the extra tuples have (d0, d8) = %s; quotient by a degenerate tuple: %s'
      % (sorted(set((t[0], t[1]) for t in S if t not in known)),
         sorted(set(tuple(sqf(x*y) for x, y in zip(t, known[0])) for t in S if t not in known))))
ok = all(sqf(t[0]*t[1]) == 2 for t in S)
pairs = []
for r in range(RMIN, RMAX):
    for s in range(1, r):
        if gcd(r, s) == 1 and (r - s) % 2 == 1:
            pairs.append((max(r*r - s*s, 2*r*s), min(r*r - s*s, 2*r*s)))
pairs.sort(); t0 = time.time(); st = {}; exc = []
for (m, n) in pairs:
    forms, sup, known = magic(m, n)
    S, used, sizes = descend(forms, sup, known, 150)
    if S != known: S, used, sizes = descend(forms, sup, known, 600)
    S1 = not any(p % 8 in (1, 7) for p in factorint(m*n))
    weak = all(sqf(t[0]*t[1]) == 2 for t in S); only = (S == known)
    key = (S1, weak, only); st[key] = st.get(key, 0) + 1
    if not only: exc.append((m, n, len(S)))
print('square-type ratios with %d <= r < %d: %d (m from %d to %d)' % (RMIN, RMAX, len(pairs), pairs[0][0], pairs[-1][0]))
for key in sorted(st): print('  S1 %s, weak %s, only the degenerate tuples %s: %d' % (key + (st[key],)))
print('ratios where more than the two degenerate tuples survive: %s' % exc)
ok = ok and all(k[1] for k in st)
print('# matches' if ok else '# DIFFERS')
