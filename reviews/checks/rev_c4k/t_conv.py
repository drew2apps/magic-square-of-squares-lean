# Written with Claude (an AI model), reviewer rev_c4k. Convention test of rct.pairing on full Sel^2 (all 6 matchings),
# against PARI ellrank upper bounds: dim Sel^2 - 2 - rank(CT matrix) should equal PARI's upper bound when PARI uses CT.
import sys, itertools, time; sys.path.insert(0, '.')
from rct import *
def f2rank(M):
    return rank_f2([[0 if x == 1 else 1 for x in row] for row in M]) if M else 0
ns = [int(t) for t in sys.argv[1:]]
for n in ns:
    t0 = time.time()
    e = (0, n, -n)
    sel, places = selmer2(e)
    places_ext = sorted(set(places + [3, 5, 7, 11, 13]))
    tors = [tuple(kummer(t, e)) for t in e]
    E = pari.ellinit([0, 0, 0, -n*n, 0]); rk = pari.ellrank(E, 1)
    res = {}
    for perm in itertools.permutations(range(3)):
        M = [[pairing(e, a, b, places_ext, perm) for b in sel] for a in sel]
        alt = all(M[i][i] == 1 for i in range(len(sel))) and all(M[i][j] == M[j][i] for i in range(len(sel)) for j in range(len(sel)))
        res[perm] = (alt, f2rank(M))
    print(n, 'dimSel', len(sel), 'PARI', [int(rk[0]), int(rk[1])], {''.join(map(str, p)): v for p, v in res.items()}, round(time.time()-t0, 1), flush=True)
