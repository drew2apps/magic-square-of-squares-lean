# Written by an AI model (ms), not read by a person.
# Coset enumeration of Gamma (cells9) over the trivial subgroup, and A3 as a control (infinite: must overflow).
import sys, time
from cover_h1 import gamma_rels
from arr_pi1 import CELLS
from tc import todd_coxeter
for name, L, lim in [("A3", [(1,0,0),(0,1,0),(0,0,1),(1,-1,0),(0,1,-1),(1,0,-1)], 300000), ("cells9", CELLS, int(sys.argv[1]))]:
    n, R, mult = gamma_rels(L)
    t = time.time()
    try: print(name, "order of Gamma:", todd_coxeter(n, R, max_cosets=lim), "(%.0fs)" % (time.time()-t), flush=True)
    except OverflowError: print(name, "coset limit", lim, "exceeded (%.0fs)" % (time.time()-t), flush=True)
