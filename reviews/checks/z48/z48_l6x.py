"""Written by an AI model (z48), not read by a person.
z48_l6x.py: cross-check of the L6 survivor files against LG-C, with z48's own exact verdict tables only
(z48_tables.verdicts: depth-1 exact decision at every residue of every prime 11..1153; z48_13: 13 || m^2+n^2 fails,
169 | m^2+n^2 passes for valuations 2..5).  L6 keeps every bad residue in its tables and tests bad primes only in its exact
stage; LG-C (proved, z48_tables) excludes them already in the table.  So every L6 survivor must FAIL at some prime
<= 1153 by z48's tables (otherwise it would be a survivor of lg_sieve as well), and the failing prime must be a bad
prime of the ratio.  Also checks the rule 4 | m, 25 | m^2+n^2, 7 | m^2-n^2 on the rule file."""
import os as _os, sys as _sys
from pathlib import Path as _P
_HERE = _P(__file__).resolve().parent
_REPO = _P(_os.environ.get('MSS_REPO') or _HERE.parents[2])   # reviews/referee_z48/ -> repository root
_sys.path.insert(0, str(_HERE))
import sys
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from z48_verdicts import verdicts, primes
from math import gcd
D = str(_REPO / 'experiments/local_laws_and_pairings/tau_els_sieve/data') + '/'
PR = [p for p in primes(1153) if p >= 11]
V = {p: verdicts(p) for p in PR}
def Q1(m, n): return m**4 - 2*m**3*n + 2*m*m*n*n + 2*m*n**3 + n**4
def Q2(m, n): return m**4 + 2*m**3*n + 2*m*m*n*n - 2*m*n**3 + n**4
def cls(m, n, p):
    for name, x in (('mn', m*n), ('m2-n2', m*m - n*n), ('m2+n2', m*m + n*n), ('Q1', Q1(m, n)), ('Q2', Q2(m, n))):
        if x % p == 0: return name
    return 'good'
def first_fail(m, n):
    out = []
    for p in PR:
        r = p if n % p == 0 else (m * pow(n, -1, p)) % p
        v = V[p][r]
        if p == 13 and v == 'U':
            ok = (m*m + n*n) % 169 == 0
        else:
            ok = v != 'F'
        if not ok: out.append((p, cls(m, n, p)))
    return out
allok = True
for f in ('survivors_1e7.txt', 'survivors_3e7.txt', 'pass25_3e7.txt', 'survivors_1e8_rule.txt'):
    pairs = [tuple(map(int, l.split()[1:3])) for l in open(D + f) if l.startswith('S ')]
    pairs = [(m, n) for m, n in pairs if gcd(m, n) == 1]
    rule = [(m, n) for m, n in pairs if m % 4 == 0 and (m*m + n*n) % 25 == 0]
    tally = {}; nofail = []; goodfail = 0
    for m, n in rule:
        ff = first_fail(m, n)
        if not ff: nofail.append((m, n)); continue
        p, c = ff[0]; tally[(p, c)] = tally.get((p, c), 0) + 1
        if any(c == 'good' for _, c in ff): goodfail += 1
    print('%s: %d coprime pairs, %d with 4 | m and 25 | m^2+n^2; 7 | m^2-n^2 on all: %s' % (f, len(pairs), len(rule),
          all((m*m - n*n) % 7 == 0 for m, n in pairs)))
    print('  of these, passing every z48 table 11..1153: %s' % nofail)
    print('  first failing prime (class) by z48 tables: %s' % sorted(tally.items()))
    print('  pairs with a failing good residue <= 1153 (should be 0: L6 tables already exclude them): %d' % goodfail)
    if goodfail or (f != 'survivors_1e7.txt' and nofail) or (f == 'survivors_1e7.txt' and nofail != [(4, 3)]): allok = False
print('# matches' if allok else '# DIFFERS')
