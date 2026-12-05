# Written by an AI model (ms), not read by a person.
import time
from cover_h1 import *
for name, L in [("generic4", [(1,0,0),(0,1,0),(0,0,1),(1,1,1)]),
                ("A3", [(1,0,0),(0,1,0),(0,0,1),(1,-1,0),(0,1,-1),(1,0,-1)]),
                ("cells9", CELLS)]:
    for extra in (False, True):
        t = time.time()
        n, R, mult = gamma_rels(L, extra_nodes=extra)
        act, N = abelian2_action(n)
        d = h1_dims(n, R, act, N)
        print(name, "node loops killed" if extra else "orbifold (V^o)", "dim H1(cover; F_p) by p:", d,
              "(%.1fs)" % (time.time()-t), flush=True)
