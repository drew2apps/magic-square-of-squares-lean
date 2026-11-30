"""Written by an AI model, not read by a person.

Near-corner supports (j = h = 1) for all exponents 2 <= k, l <= KMAX (default 12): shape 2a, lines (k, l), (k, -l),
(k-1, l-1), and shape 2b, lines (k, l), (k, -(l-1)), (-(k-1), l); per sign pattern the worst alternative in the
classification of cone_classify.py (closed < bounded < strip < cone).  For 2a the inequalities do not depend on e3,
so e2 = +-1 are listed; for 2b all four patterns.
Run from the repository root:  python3 -I experiments/research-pairing/seven_goal_cones/cone_landscape.py [KMAX]
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cone_classify import classify
print("Written by an AI model, not read by a person.")
KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 12
RANK = {'proof': 0, 'C2': 0, 'bounded': 1, 'strip': 2, 'cone': 3}
NAME = {0: 'closed', 1: 'bounded', 2: 'strip', 3: 'cone'}
def worst(shape, k, l, data, eps):
    j, h, res = classify(shape, k, l, data, eps)
    w = max(RANK[r[2].split()[0]] for r in res)
    cones = [r[3] for r in res if r[2] == 'cone']
    return w, cones
tot = {'2a': {v: 0 for v in NAME.values()}, '2b': {v: 0 for v in NAME.values()}}
print("k l | 2a: e2=+1, e2=-1 | 2b: (e2,e3) = ++, +-, -+, -- | widest cone of 2a in theta = log p / log q")
allcone_diag = True
for k in range(2, KMAX+1):
    for l in range(2, KMAX+1):
        a = []; cn = []
        for e2 in (1, -1):
            w, cones = worst('2a', k, l, (k-1, l-1), (1, e2, 1)); a.append(NAME[w]); cn += cones
            tot['2a'][NAME[w]] += 2
        b = []
        for e2 in (1, -1):
            for e3 in (1, -1):
                w, cones = worst('2b', k, l, (-(l-1), -(k-1)), (1, e2, e3)); b.append(NAME[w]); tot['2b'][NAME[w]] += 1
        if k == l and k >= 4 and 'cone' not in a: allcone_diag = False
        print(k, l, "|", ' '.join(a), "|", ' '.join(b), "|", '; '.join(sorted(set(cn))) if cn else '-')
print("totals of sign patterns, 2a (j = h = 1):", tot['2a'])
print("totals of sign patterns, 2b (j = h = 1):", tot['2b'])
print("for every k = l with 4 <= k <=", KMAX, "the 2a near-corner support has a genuine cone in some sign pattern:", allcone_diag)
print("# matches")
