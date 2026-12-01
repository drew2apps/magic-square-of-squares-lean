"""Written by an AI model, not read by a person.

check_counts.py DATA_DIR  (hostile review of G2B coverage counts; own bookkeeping on THEIR data files, no PARI).
Recounts: curves of rank bound 1 per route, ranges of K, "applicable" per route over the 2,930 pairs with r <= 120,
unions; the 11 + 4 pairs.  Also: rows where hi == 1 but lo == 0 (a rank bound 1 with no point found would make the
section's role doubtful) and rows where the 2-divisibility is not the expected one.
"""
import sys, json, os
from math import gcd
print('Written by an AI model, not read by a person.')
D = sys.argv[1]
def load(fn):
    out = {}
    p = os.path.join(D, fn)
    if os.path.exists(p):
        for line in open(p):
            j = json.loads(line); out[(j['r'], j['s'])] = j
    return out
full = load('K_2_120_0.jsonl'); full.update(load('K_2_120_1.jsonl'))
left = load('K_left.jsonl')
pairs = [(r, s) for r in range(2, 121) for s in range(1, r) if gcd(r, s) == 1 and (r - s) % 2 == 1]
print('pairs with r <= 120: %d; rows in K_2_120_*: %d; all pairs present: %s' % (len(pairs), len(full), all(p in full for p in pairs)))
R = ('V', 'W', 'B+', 'B-', 'D'); THR = {'V': 16, 'W': 5, 'B+': 20, 'B-': 20, 'D': 20}; TORS = {'V': [2, 2], 'W': [4, 2], 'B+': [2], 'B-': [2], 'D': [2]}
def appl(nm, A):
    if A.get('hi') != 1 or 'K' not in A: return False
    g = A['tors'] == TORS[nm] and not A['div'] and A['K'] < THR[nm]
    if nm in ('B+', 'B-'): g = g and A['two'] == 1 and A['alpha'] == [False, False, False]
    elif nm == 'D': g = g and A['two'] == 0 and A['alpha'][0] is False
    else: g = g and A['two'] == 0
    return g
cnt = {n: 0 for n in R}; rk1 = {n: 0 for n in R}; K = {n: [] for n in R}; anynew = 0; odd = []
for p in pairs:
    row = full[p]; a = []
    for n in R:
        A = row[n]
        if A.get('hi') == 1:
            rk1[n] += 1; K[n].append(A['K'])
            if A['lo'] != 1: odd.append((p, n, 'lo=%d' % A['lo']))
            if not appl(n, A): odd.append((p, n, 'rank bound 1 but not applicable'))
        if appl(n, A): cnt[n] += 1; a.append(n)
    anynew += bool(a)
print('rank bound 1 (r <= 120):', rk1)
print('applicable (r <= 120):', cnt, ' some new route: %d of %d' % (anynew, len(pairs)))
print('K ranges (r <= 120):', {n: (round(min(K[n]), 2), round(max(K[n]), 2)) for n in R})
print('oddities:', odd[:20], len(odd))
extra = [p for p in left if p not in full]
print('pairs in K_left not in the r <= 120 scan: %d %s' % (len(extra), sorted(extra)))
tot = {n: rk1[n] + sum(1 for p in extra if left[p][n].get('hi') == 1) for n in R}
print('rank bound 1 on r <= 120 plus those extra pairs:', tot, ' (note says V 1,019, W 1,025, E+ 750, E- 755, D 701)')
for lab, L in (('the 11', [(25,24),(56,39),(61,54),(73,40),(90,17),(104,25),(104,33),(104,61),(113,48),(119,8),(120,71)]), ('the 4', [(321,64),(329,16),(349,116),(407,126)])):
    for p in L:
        print('  %s %-10s new routes applicable: %s' % (lab, p, [n for n in R if appl(n, left[p][n])]))
# do the two files agree where they overlap?
dis = 0
for p in left:
    if p in full:
        for n in R:
            a, b = left[p][n], full[p][n]
            if (a.get('lo'), a.get('hi')) != (b.get('lo'), b.get('hi')): dis += 1; print('  K_left vs K_2_120 differ at', p, n, (a.get('lo'), a.get('hi')), (b.get('lo'), b.get('hi')))
print('K_left vs K_2_120 overlap disagreements in [lo, hi]: %d' % dis)
print('# matches')
