# Written with Claude (an AI model), agent C4K. e-side of class 1 on W_k fibres r <= R: E_core(s1 s2 k); dim Sel^2,
# root number, PARI ellrank (effort 1) bounds; "C4" = dim Sel^2 = 4 and prod (2/p)_4 = -1 (rank 0 by Corollary C4').
import sys, json, time; sys.path.insert(0, '.')
from ct import pari, fibres, core, factorint
k, R0, R, tmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
q4 = 1
for p in factorint(k): q4 *= 1 if pow(2, (p-1)//4, p) == 1 else -1
t0 = time.time(); fo = open(f'eside_k{k}_r{R0}-{R}.jsonl', 'w')
for (r, s, s1, s2) in fibres(k, R0, R):
    if time.time() - t0 > tmax: print('time cap at', (r, s)); break
    n = core(s1*s2*k); E = pari.ellinit([0, 0, 0, -n*n, 0])
    sel = len(pari.ell2cover(E)); w = int(pari.ellrootno(E))
    rk = pari.ellrank(E, 1)
    fo.write(json.dumps(dict(tau=[r, s], sel=sel, w=w, rank=[int(rk[0]), int(rk[1])], C4=(sel == 4 and q4 == -1))) + '\n'); fo.flush()
print('done', k, round(time.time() - t0))
