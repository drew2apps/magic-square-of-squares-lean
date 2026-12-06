# Copied into the repository by the integrator (I14, run 14); the absolute paths of the reviewer's scratch folder are replaced by paths relative to this file.
"""Written by an AI model (z29), not read by a person. GOOD_PRIME.md s5: aggregate claims from the stored files,
and five ratios in detail with own code (Cand: my_cand; good-prime kills: propN_check.allowed_good, an exact own
decision at good p = 1 (4)); residual tuples from the stored jsonl compared with the repository oracle."""
import sys, json, re, math, collections
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from my_cand import cand_prose, partner
from propN_check import allowed_good, good
from sympy import primerange
D = __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', '..', '..', 'experiments', 'local_laws_and_pairings', 'good_prime_mechanism', '')
recs = [json.loads(l) for l in open(D + 'uncovered25_pairings.jsonl')]
txt = open(D + 'uncovered25.txt').read().splitlines()
mixed = {'0L', '8U', '0U', '8L'}
c = collections.Counter(); nk = []
for r in recs:
    for t, k in r['t4']:
        ks = {cv for cv, v in k.items() if v == 1}
        c['t4'] += 1; c['on mixed'] += bool(ks & mixed); c['exactly the four mixed maps'] += ks == mixed
        c['on 08 or LU'] += bool(ks & {'08', 'LU'})
    for t, k1, k2 in r['t5']:
        ks = {cv for cv in k1 if k1[cv] == 1 or k2[cv] == 1}
        c['t5'] += 1; c['t5 on a centre curve'] += bool(ks); c['t5 on all four centre maps'] += ks == {'04', '84', 'L4', 'U4'}
print('stored pairings:', dict(c))
OK = dict(c) == {'t4': 136, 'on mixed': 136, 'exactly the four mixed maps': 94, 'on 08 or LU': 36, 't5': 56, 't5 on a centre curve': 56, 't5 on all four centre maps': 40}
# per-ratio Cand and radical numbers from the txt; E nearly / G nearly counts
rows = [l for l in txt if l.startswith('(')]
E1 = G1 = both = 0; other = []
for l in rows:
    mm = re.match(r'\((\d+),(\d+)\) \| (\d+), (\d+); (\d+), (\d+) \| (\d+), (\d+)', l)
    m, n, ca, ra, cb, rb, n4, n5 = map(int, mm.groups())
    E1 += (ca == 1 or cb == 1); both += (ca == 1 and cb == 1); G1 += (ra == 1 or rb == 1)
    if not (ra == 1 or rb == 1): other.append((m, n, ra, rb, n4, n5))
    M, N = partner(m, n)
    assert len(cand_prose(m, n)) == ca and len(cand_prose(M, N)) == cb, (m, n)
OK &= (E1, both, G1, len(other)) == (13, 1, 21, 4)
print('|Cand| = 1 on a side: %d of %d (both sides: %d); exactly one candidate in the radical on a side: %d; the others: %s' % (E1, len(rows), both, G1, other))
print('all 25 |Cand| (ratio; partner) recomputed with my Cand: equal')
kmin = 99; kmax = 0
for l in txt:
    if l.startswith('    ('):
        gp = eval(l.split('good primes ')[1]); kmin = min(kmin, len(gp)); kmax = max(kmax, len(gp))
OK &= (kmin, kmax) == (5, 15)
print('good primes p = 1 (4) < 200 killing a four-form tuple (from the txt): between %d and %d per tuple' % (kmin, kmax))
# five ratios in detail: good-prime kills with my own decision
PR = [p for p in primerange(17, 200) if p % 4 == 1]
for (m, n) in ((1225, 528), (1488, 487), (2632, 727), (3887, 3512), (4728, 3329)):
    r = next(x for x in recs if (x['m'], x['n']) == (m, n))
    lines = [l for l in txt if l.startswith('    (')]
    start = txt.index(next(l for l in txt if l.startswith('(%d,%d)' % (m, n))))
    per = {}
    for l in txt[start + 1:]:
        if not l.startswith('    ('): break
        t = eval(l.split(':')[0].strip()); per[t] = eval(l.split('good primes ')[1])
    agree = 0
    for t, k in r['t4']:
        t = tuple(t)
        mine = [p for p in PR if good(m, n, p) and not allowed_good(m, n, t, p)]
        agree += mine == per[t]
    OK &= agree == len(r['t4'])
    print('(%d,%d): Cand %s; partner %s %s; 4-tuples %d, 5-tuples %d; my good-prime kill lists equal to the txt for %d of %d tuples' % (
        m, n, sorted(cand_prose(m, n)), partner(m, n), sorted(cand_prose(*partner(m, n))), r['n4'], r['n5'], agree, len(r['t4'])))
print('# matches' if OK else '# DIFFERS')
