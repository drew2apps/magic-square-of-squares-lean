# Written with Claude (an AI model), 5 December 2026 (UTC), research round r27 (source `r27/item2/crosstab15000.py`); copied into the repository by
# INT31 for release 0.9.1. Not checked by a person.
"""Item 2 cross-check (AI-written, unreviewed): on the ratios of the repository's class_selmer_15000_list.txt that satisfy
the edge-norm law, does <(1,2b,2b), s> = -1 for some s in Sel^2(E') (the ratio is 'closed'), and how many classes does
the list leave?  A closed ratio with a nonzero count would be a flag (not a contradiction: different methods).
Uses the repository's full_selmer2 and DFull only.  Usage: python3 -I crosstab15000.py <repo> out.txt"""
import sys, os, random, collections
repo = sys.argv[1]; sys.path.insert(0, repo + '/scripts/census/g1_full')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compare as CMP
RS = CMP.RS; RI = RS.RI
from cassels_own import sqf
L = os.path.join(repo, 'scripts/census/cover_descent/structure/class_selmer_15000_list.txt')
out = open(sys.argv[2], 'w'); tab = collections.Counter()
for line in open(L):
    mn, k = line.split(); m, n = map(int, mn.split(',')); k = int(k)
    if not CMP.law(m, n) or sqf(2*(m*m+n*n)) == 1: continue
    b = m*m + n*n; es = [-2*b*m*m*n*n, -2*b*m**4, -2*b*n**4]
    try:
        sel = RS.full_selmer2(es, random.Random(1))[2]
        D = RS.DFull(es, (1, RI.sqfree_part(2*b)))
        closed = any(D.pairing(s)[0] == -1 for s in sel)
    except AssertionError as e:
        print(m, n, k, 'FAILED', file=out, flush=True); tab['failed'] += 1; continue
    tab[(closed, k > 0)] += 1
    print(m, n, k, 'closed' if closed else 'open', len(sel), file=out, flush=True)
print('(closed, list leaves a class) counts:', dict(tab), file=out, flush=True)
