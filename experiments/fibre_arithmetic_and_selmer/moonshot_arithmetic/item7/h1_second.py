# Written by an AI model (ms), not read by a person.
# Second method for H^1(C2, N), C2 = <a>, <b>, <ab>: from 0 -> K -> P -> N -> 0 (P = Z^400 permutation module,
# K = radical of the Gram matrix, rank 38), H^1(C2, P) = 0, so H^1(C2, N) = ker( H^2(C2,K) -> H^2(C2,P) ) with
# H^2(C2, M) = M^s/(1+s)M; H^2(C2, P) = F_2^{fixed curves}. Only K (rank 38) is used, not a basis of N.
import json, cypari2
pari = cypari2.Pari(); pari.allocatemem(1500*10**6)
D = json.load(open("gram400.json")); M = D["M"]; pa = D["pa"]; pb = D["pb"]; n = len(M)
G = pari.matrix(n, n, [M[i][j] for i in range(n) for j in range(n)])
K = pari.matkerint(G); k = int(pari.matsize(K)[1]); print("rank of K (radical):", k)
def perm_apply(p, v): 
    w = [0]*n
    for j in range(n): w[p[j]] += v[j]
    return w
Kc = [[int(K[i, c]) for i in range(n)] for c in range(k)]
def coords(vecs):   # express vectors of K in the basis K
    X = pari.matrix(n, len(vecs), [vecs[c][i] for i in range(n) for c in range(len(vecs))])
    C = pari.matinverseimage(K, X); assert K * C == X; return C
pab = [pa[pb[u]] for u in range(n)]
for name, p in (("a", pa), ("b", pb), ("ab", pab)):
    S = coords([perm_apply(p, v) for v in Kc])          # action on K in basis K (k x k)
    I = pari.matid(k)
    Kfix = pari.matkerint(S - I)                         # K^s (in K-coordinates)
    Tr = (I + S)                                          # (1+s)K
    # H^2(C2,K) = K^s / (1+s)K : (1+s)K inside K^s
    C = pari.matinverseimage(Kfix, Tr); assert Kfix * C == Tr
    snf = [int(x) for x in pari.matsnf(C)]
    h2K = sum(1 for x in snf if x % 2 == 0)     # number of even invariant factors (all are 1 or 2 for C2)
    # map K^s -> P^s/(1+s)P = F_2^{fixed points}: coordinates at fixed curves mod 2
    fixed = [u for u in range(n) if p[u] == u]
    Kfix_full = K * Kfix
    rows = [[int(Kfix_full[u, c]) % 2 for c in range(int(pari.matsize(Kfix)[1]))] for u in fixed]
    # kernel of the composite K^s -> F_2^fixed, modulo (1+s)K: dim = dim ker(map on H^2(K)) 
    # compute over F_2: H^2(K) = K^s/(1+s)K; map induced. dim ker = h2K - rank(induced map)
    # induced map rank = rank over F_2 of [rows] restricted to a complement of (1+s)K-images; (1+s)K maps to 0 in P^s/(1+s)P
    Mrows = pari.matrix(len(fixed), int(pari.matsize(Kfix)[1]), [x for r in rows for x in r]) if fixed else None
    rk = int(pari.matrank(pari.Mod(1, 2) * Mrows)) if fixed else 0
    print("C2 = <%s>: H^2(C2, K) = (Z/2)^%d, fixed curves %d, rank of H^2(K) -> H^2(P) = %d  =>  dim H^1(C2, N) = %d"
          % (name, h2K, len(fixed), rk, h2K - rk))
