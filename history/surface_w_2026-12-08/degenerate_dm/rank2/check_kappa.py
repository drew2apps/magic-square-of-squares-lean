# Written with Claude (an AI model). Tier D. conj(kappa) - kappa torsion?  conj(G) vs [mu]G.
import sys; sys.path.insert(0, '.')
from r2core import *
for (r, s) in [(3, 2), (5, 2), (7, 4), (2, 1), (4, 1)]:
    B = build(r, s); S = B['S']
    G = nfify(S_from_D(B, W, 1)); kap = nfify(S_from_D(B, P(1), -1))
    d = add(S, conjpt(kap), neg(S, kap))
    cg = conjpt(G); mus = [(a, b) for (a, b) in [(1,0),(0,1),(-1,0),(0,-1)] if P.ellorder(S, add(S, cg, neg(S, gmul(S, G, a, b)))) > 0]
    print((r, s), 'ab', B['ab'], 'order(conj kappa - kappa) =', int(P.ellorder(S, d)), 'conj G = [mu]G + T for mu in', mus)
