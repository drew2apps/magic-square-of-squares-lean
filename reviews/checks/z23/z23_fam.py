"""Written by an AI model (z23), not read by a person.
(1) The classes mod 40 of Corollary E3; (2) every prime p = +-3 (8), p = +-1 (5), p < PMAX: Cand(p, 4) empty (E1);
(3) the ratios (p, 4), p prime = +-3 (8), p < PMAX: which pass tier A (own tier-A code: modp_classes.txt as data and
a prime = 5 (8) to an odd power in p^2+16); (4) Corollaries E1, E2, G1 against my Cand / Theta on every
opposite-parity ratio with 4 | mn and m <= MM satisfying their hypotheses.
usage: python3 -I z23_fam.py PMAX MM"""
import sys, math, collections
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import z23lib as Z
import z23_g as G
from sympy import isprime
PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 10**5
MM = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
cls = [r for r in range(40) if math.gcd(r, 40) == 1 and r % 8 in (3, 5) and r % 5 in (1, 4)]
print('(1) E3 classes mod 40:', cls, '(%d of %d units)' % (len(cls), sum(math.gcd(r, 40) == 1 for r in range(40))))
CL = collections.defaultdict(set)
for l in open(Z.REPO + '/scripts/census/g1_full/modp_classes.txt'):
    p, r = map(int, l.split()); CL[p].add(r)
def tierA(m, n):
    if any(n % p and (m * pow(n, -1, p)) % p in CL[p] for p in CL): return True
    return any(q % 8 == 5 and e % 2 for q, e in Z.fac(m * m + n * n).items())
c = collections.Counter(); passers = []
for p in range(5, PMAX):
    if p % 8 not in (3, 5) or not isprime(p): continue
    c['primes p = +-3 (8), 5 <= p < PMAX'] += 1
    fam = p % 5 in (1, 4)
    if fam:
        c['E3 family'] += 1
        c['E3 family: Cand(p,4) empty'] += not Z.cand(p, 4)
    if not tierA(p, 4):
        passers.append((p, fam, Z.theorem_E(p, 4), G.crit(p, 4)))
print('(2,3)', dict(c))
print('    (p, 4) passing tier A (p, in E3 family, E excludes, (E/G on ratio, on partner)):', passers)
d = collections.Counter(); bad = []
def all35(x): return all(q == 2 or q % 8 in (3, 5) for q in Z.fac(x))
def has5(x): return any(q % 8 == 5 for q in Z.fac(x))
for m in range(2, MM + 1):
    for n in range(1, m):
        if math.gcd(m, n) != 1 or (m * n) % 4: continue
        a35 = all35(m) and all35(n)
        A, C = m * m - n * n, m * m + n * n
        if a35 and has5(A):
            d['E1 hypotheses'] += 1; ok = not Z.cand(m, n); d['E1: Cand(m,n) empty'] += ok
            if not ok: bad.append(('E1', m, n))
        if all35(A) and has5(C):
            d['E2 hypotheses'] += 1; ok = not Z.cand(*Z.partner(m, n)); d['E2: Cand(partner) empty'] += ok
            if not ok: bad.append(('E2', m, n))
        if a35 and (m * n) % 8 == 4 and all(q % 8 == 1 for q in Z.fac(C)):
            d['G1 hypotheses'] += 1; s = G.side(m, n)[0]; ok = s in ('E', 'G'); d['G1: E or G on E_08 of the ratio'] += ok
            d['G1 hypotheses, degenerate'] += Z.exceptional(m, n)
            if not ok: bad.append(('G1', m, n))
        # the statement is false for 8 | mn (note's remark): count those that would satisfy the rest
        if a35 and (m * n) % 8 == 0 and all(q % 8 == 1 for q in Z.fac(C)) and not has5(A):
            d['G1 with 8 | mn instead (no claim)'] += 1; d['  of them exceptional'] += Z.exceptional(m, n)
            d['  of them E or G'] += G.side(m, n)[0] in ('E', 'G')
print('(4) m <= %d:' % MM, dict(d)); print('failures:', bad[:10], len(bad))
print('# matches' if not bad else '# DIFFERS')
