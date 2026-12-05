# Written by an AI model (ms), not read by a person.
from arr_pi1 import *
for name, L in [("generic4", [(1,0,0),(0,1,0),(0,0,1),(1,1,1)]),
                ("A3", [(1,0,0),(0,1,0),(0,0,1),(1,-1,0),(0,1,-1),(1,0,-1)]),
                ("3concurrent+1", [(1,0,0),(0,1,0),(1,1,0),(0,0,1)]),
                ("cells9", CELLS)]:
    for seed in (0, 1):
        n, rels, g, mult = presentation(L, seed=seed)
        print(name, "seed", seed, "n", n, "#rels", len(rels), "maxlen", max(len(r) for r in rels),
              "mult", {k: len(v) for k, v in mult.items()}, "H1:", abelian_invariants(n, rels))
