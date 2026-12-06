"""Written by an AI model (z23), not read by a person.
Comparison: how many of the 3,566 tier-A passers m <= 5000 are excluded by the Lean laws of CLASS.md on the product
class d = sqf(d0 d8 dL dU) (Theorems 2-5b: d = 2 * prod T, T primes = +-1 (8) of mn(m^2-n^2); d a square modulo every
odd prime of m^2+n^2 and of the octic W = m^8+14m^4n^4+n^8 (primes of W below 10^5 only, as in Lean); the law at 5),
against Theorem E (Cand empty on a side) and E or G (passers_5000.txt from z23_g.py).
usage: python3 -I z23_classcrit.py"""
import sys, collections
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import z23lib as Z
from sympy import primerange
PR = list(primerange(3, 10 ** 5))
c = collections.Counter(); ex = []
for l in open(Z.HERE + '/passers_5000.txt'):
    m, n, a, b = l.split(); m, n = int(m), int(n)
    E = 'E' in (a, b); EG = (a, b) != ('None', 'None')
    A, C = m * m - n * n, m * m + n * n
    W = m ** 8 + 14 * m ** 4 * n ** 4 + n ** 8
    T = [p for p in Z.fac(m * n * A) if p > 2 and p % 8 in (1, 7)]
    conds = [q for q in Z.fac(C) if q > 2] + [p for p in PR if W % p == 0]
    v5 = Z.fac(m * n * A).get(5, 0)
    S = []
    for mask in range(1 << len(T)):
        d = 2
        for j, p in enumerate(T):
            if mask >> j & 1: d *= p
        if not all(Z.legendre(d, q) == 1 for q in conds): continue
        if v5 == 1 and d % 5 not in (2, 3): continue
        S.append(d)
    lean = not S
    c['passers'] += 1; c['class criterion (Lean laws) excludes'] += lean
    c['Theorem E excludes'] += E; c['E or G excludes'] += EG
    c['E and class criterion'] += E and lean; c['E, not class criterion'] += E and not lean
    c['class criterion, not E'] += lean and not E
    c['E or G, not class criterion'] += EG and not lean; c['class criterion or E or G'] += lean or EG
    c['class criterion or E'] += lean or E
    if E and not lean and len(ex) < 6: ex.append((m, n, S))
for k, v in c.items(): print('%s: %d' % (k, v))
print('examples, E but not the class criterion:', ex)
exp = {'passers': 3566, 'class criterion (Lean laws) excludes': 1825, 'Theorem E excludes': 1851, 'E or G excludes': 3082,
       'E and class criterion': 1057, 'E, not class criterion': 794, 'class criterion or E': 2619, 'class criterion or E or G': 3301}
print('# matches' if all(c[k] == v for k, v in exp.items()) else '# DIFFERS')
