# Copied from review r3 (reviews/r3/scripts/sanity.py) by the writer w3, 5 December 2026; only the import path
# was changed (sys.path now points at this file's own folder, which holds r3_indep_hT.py).
# reviewer r3: sanity checks of indep_hT.build: m = 0 (only constants, T = empty), N-invariance, timing of one m=4
import sys, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r3_indep_hT import build, rank, even_sets, label
ok0 = []
for T in even_sets():
    n, rows, _ = build(0, T)
    ok0.append((label(T), n - rank(n, rows, "exact")))
print("m=0 nonzero:", [x for x in ok0 if x[1]])
for m, Ts in [(2, [frozenset(), frozenset({(-1,0),(0,0)})]), (3, [frozenset({(-1,0),(1,0),(0,-1),(0,1)})]), (4, [frozenset()])]:
    for T in Ts:
        for extra in (0, 2):
            eps = {c: int(c in T) for c in [(i,j) for i in (-1,0,1) for j in (-1,0,1)]}
            degP = sum((m + e)//2 for e in eps.values())
            t0 = time.time()
            n, rows, _ = build(m, T, N=degP - m + extra)
            h = n - rank(n, rows, "exact")
            print("m=%d T=%s N=%d unknowns=%d h=%d (%.1fs)" % (m, label(T), degP-m+extra, n, h, time.time()-t0), flush=True)
