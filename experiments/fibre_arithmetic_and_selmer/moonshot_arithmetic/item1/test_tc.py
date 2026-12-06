# Written by an AI model (ms), not read by a person.
from arr_pi1 import *
from tc import todd_coxeter
# controls of the coset enumerator
print("S3 = <a,b|a^2,b^3,(ab)^2>:", todd_coxeter(2, [[1,1],[2,2,2],[1,2,1,2]]))
print("Z2^3:", todd_coxeter(3, [[1,1],[2,2],[3,3],comm([1],[2]),comm([1],[3]),comm([2],[3])]))
def gamma(L, seed=0, nodes=False):
    n, rels, g, mult = presentation(L, seed=seed)
    R = list(rels) + [[k, k] for k in range(1, n+1)]
    if nodes:
        for S, prod in mult.get(3, []): R.append(mul(prod, prod))
    return n, R
for name, L in [("generic4", [(1,0,0),(0,1,0),(0,0,1),(1,1,1)]),
                ("A3", [(1,0,0),(0,1,0),(0,0,1),(1,-1,0),(0,1,-1),(1,0,-1)]),
                ("cells9", CELLS)]:
    for nodes in (True,):
        n, R = gamma(L, nodes=nodes)
        try: print(name, "Gamma/<<node loops>> order:", todd_coxeter(n, R, max_cosets=500000))
        except OverflowError as e: print(name, "overflow")
