# Written with Claude (an AI model), 5 December 2026 (UTC), research round r27 (source `r27/item1/check_law.py`); copied into the repository by
# INT31 for release 0.9.1. Not checked by a person.
"""Item 1, second program: compare the direct local solubility of D (els_D2.py output) with the stated law.
AI-written (Claude), unreviewed.  Usage: python3 -I check_law.py <repo_path> els_*.txt
Law L(m, n), coprime m > n >= 1:
  (P5) every prime p = 5 (mod 8) divides b = m^2 + n^2 to an even power, and
  (P2) 4 | mn if m, n have opposite parity; b = 2 (mod 16) if m, n are both odd.
Also: the 425 census pairs of the repository (G1Census1000.lean) all satisfy L and D is ELS there, and the
squareness of b modulo 7, 17, 31, 47 (the other clauses of IsMSS.edge_norm) is independent of D's solubility.
"""
import sys, re, collections
def factor(x):
    f = {}; d = 2
    while d*d <= x:
        while x % d == 0: f[d] = f.get(d, 0)+1; x //= d
        d += 1 if d == 2 else 2
    if x > 1: f[x] = f.get(x, 0)+1
    return f
def P5(m, n): return all(e % 2 == 0 for p, e in factor(m*m+n*n).items() if p % 8 == 5)
def P2(m, n):
    if (m*n) % 2 == 1: return (m*m+n*n) % 16 == 2
    return (m*n) % 4 == 0
def issq_mod(x, p): return any((y*y - x) % p == 0 for y in range(p))
repo = sys.argv[1]
census = set(tuple(map(int, t)) for t in re.findall(r'\((\d+), (\d+)\)', open(repo + '/MagicSquareOfSquares/G1Census1000.lean').read()))
cnt = collections.Counter(); fails_by = collections.Counter(); mism = []; ELS = {}
for fn in sys.argv[2:]:
    for line in open(fn):
        t = line.split(); m, n = int(t[0]), int(t[1]); r = t[2]
        ELS[(m, n)] = r
        law = P5(m, n) and P2(m, n)
        cnt[(r, law)] += 1
        if (r == 'True') != law: mism.append((m, n, r))
        for p in t[3:]:
            p = int(p)
            fails_by['2' if p == 2 else ('p|b, p=%d mod 8' % (p % 8) if (m*m+n*n) % p == 0 else 'other')] += 1
print('ratios checked:', sum(cnt.values()), ' max m:', max(m for m, n in ELS))
print('(direct ELS, law) counts:', dict(cnt))
print('mismatches:', len(mism), mism[:10])
print('failing places:', dict(fails_by))
print('undetermined:', sum(1 for v in ELS.values() if v == 'None'))
cin = [(m, n) for (m, n) in census if (m, n) in ELS]
print('census pairs found in the run:', len(cin), ' ELS among them:', sum(ELS[c] == 'True' for c in cin),
      ' satisfying the law:', sum(P5(*c) and P2(*c) for c in cin))
ind = collections.Counter()
for (m, n), r in ELS.items():
    if r == 'True':
        b = m*m + n*n
        for p in (7, 17, 31, 47):
            if b % p and not issq_mod(b, p): ind[p] += 1
print('ELS ratios with b a non-square modulo p (so the mod-p clauses of edge_norm are not implied):', dict(ind))
