# Written by an AI model (ms), not read by a person.
import json, cypari2
from curves400 import *
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
M = gram()
n = len(M)
print("node degrees: conics per node", sorted(set(sum(M[u][v] for v in range(256, 384)) for u in range(256))),
      " centre curves per E=0 node", sorted(set(sum(M[u][v] for v in range(384, 400)) for u in range(256) if TP[curves[u]['tp']][0][0] == 0)))
print("nodes per conic:", sorted(set(sum(M[u][v] for u in range(256)) for v in range(256, 384))),
      " nodes per centre curve:", sorted(set(sum(M[u][v] for u in range(256)) for v in range(384, 400))))
print("C_alpha.C_beta values:", sorted(set(M[u][v] for u in range(256, 320) for v in range(320, 384))))
Mp = pari.matrix(n, n, [M[i][j] for i in range(n) for j in range(n)])
print("rank of Gram:", pari.matrank(Mp))
# L = pi^* O_{P^2}(1) three ways
import itertools
def vec(terms):
    v = [0]*n
    for u, c in terms: v[u] += c
    return v
col_nodes = [u for u in range(256) if curves[u]['tp'].startswith('col')]
row_nodes = [u for u in range(256) if curves[u]['tp'].startswith('row')]
e0_nodes = [u for u in range(256) if TP[curves[u]['tp']][0][0] == 0]
La = vec([(u, 1) for u in range(256, 320)] + [(u, 2) for u in col_nodes])
Lb = vec([(u, 1) for u in range(320, 384)] + [(u, 2) for u in row_nodes])
Lc = vec([(u, 2) for u in range(384, 400)] + [(u, sum(M[u][v] for v in range(384, 400))) for u in e0_nodes])
def ip(x, y): return sum(x[i]*M[i][j]*y[j] for i in range(n) if x[i] for j in range(n) if y[j])
print("L.E_n for all n zero:", all(ip(L, vec([(u, 1)])) == 0 for L in (La, Lb, Lc) for u in range(256)))
print("L^2 (expect 256):", ip(La, La), ip(Lb, Lb), ip(Lc, Lc), " La.Lb, La.Lc:", ip(La, Lb), ip(La, Lc))
d1 = [x - y for x, y in zip(La, Lb)]; d2 = [x - y for x, y in zip(La, Lc)]
print("La - Lb, La - Lc in the radical:", all(sum(M[i][j]*d1[j] for j in range(n)) == 0 for i in range(n)),
      all(sum(M[i][j]*d2[j] for j in range(n)) == 0 for i in range(n)))
pa, pb = galois_perm('a'), galois_perm('b')
print("Galois perms are involutions:", all(pa[pa[u]] == u for u in range(n)), all(pb[pb[u]] == u for u in range(n)),
      " commute:", all(pa[pb[u]] == pb[pa[u]] for u in range(n)),
      " preserve Gram:", all(M[pa[u]][pa[v]] == M[u][v] and M[pb[u]][pb[v]] == M[u][v] for u in range(n) for v in range(n)))
from collections import Counter
orb = Counter()
seen = set()
for u in range(n):
    if u in seen: continue
    o = {u, pa[u], pb[u], pa[pb[u]]}; seen |= o; orb[(curves[u]['type'], len(o))] += 1
print("Galois orbits (type, size): count:", dict(orb))
json.dump({"M": M, "pa": pa, "pb": pb}, open("gram400.json", "w"))
