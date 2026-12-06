# Written by an AI model (ms), not read by a person.
# The code of even sets of nodes of V: for each class chi in H^1(V^o; F_2) (dim 7), the set of nodes at which
# the double cover Y_chi is branched = nodes whose link loop (abc)^2 has chi = 1.
import itertools
from cover_h1 import gamma_rels, abelian2_action
from twisted import complex_data, cocycle_basis_F2
from arr_pi1 import CELLS, presentation
n, R, mult = gamma_rels(CELLS)
act, N = abelian2_action(n)
inv_act, cells = complex_data(n, R, act, N)
basis, free = cocycle_basis_F2(n, act, N, cells)
_, _, gen_of_line, _ = presentation(CELLS)
line_of_gen = {g: l for l, g in gen_of_line.items()}
def walk(s, word, chi):
    par = 0
    for g in word:
        if g > 0: e = s*n + g-1; par ^= (e in chi); s = act[g-1][s]
        else:
            t = inv_act[-g-1][s]; e = t*n + (-g-1); par ^= (e in chi); s = t
    return s, par
def img(word):  # image in A = F_2^8 (bitmask) of a word
    s, _ = walk(0, word, set()); return s
nodes = []   # (triple point lines, representative sheet)
for S, prod in mult[3]:
    sheets_seen = set()
    # local subgroup: images of the three lines' generators
    gens = [ (1 << (gen_of_line[l]-1)) if gen_of_line[l] < n else (1 << (n-1)) - 1 for l in S]
    sub = {0}
    for g in gens:
        sub |= {x ^ g for x in sub}
    for s in range(N):
        if s in sheets_seen: continue
        orb = {s ^ x for x in sub}; sheets_seen |= orb
        nodes.append((tuple(CELLS[l][1:] for l in S), s, prod))
print("number of nodes:", len(nodes), " (expect 256)")
vecs = []
for chi in basis:
    v = 0
    for k, (lines, s, prod) in enumerate(nodes):
        s2, par = walk(s, prod + prod, chi)
        assert s2 == s
        # consistency: the value must not depend on the sheet chosen in the orbit
        v |= (par << k)
    vecs.append(v)
# check independence of the representative sheet for one chi
code = {0}
for v in vecs: code |= {x ^ v for x in code}
wts = sorted(bin(x).count('1') for x in code)
from collections import Counter
print("code size:", len(code), " weight distribution:", sorted(Counter(wts).items()))
allones = (1 << len(nodes)) - 1
print("all 256 nodes form an even set:", allones in code)
union = 0
for v in vecs: union |= v
print("nodes covered by some even set:", bin(union).count('1'))
# per triple point: how many of its 32 nodes in each codeword
tp = {}
for k, (lines, s, prod) in enumerate(nodes): tp.setdefault(lines, []).append(k)
print("triple points (cells as (i,j)):")
for lines, ks in tp.items(): print("  ", lines, len(ks))
print("codewords by number of nodes per triple point:")
for x in sorted(code, key=lambda x: bin(x).count('1')):
    if x == 0: continue
    print("  weight", bin(x).count('1'), [sum((x >> k) & 1 for k in ks) for lines, ks in tp.items()])
