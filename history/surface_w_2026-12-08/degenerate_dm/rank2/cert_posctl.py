# Written with Claude (an AI model). Tier D. Positive control for cert.py: the 8 degenerate (real) (alpha, T) pairs
# must come out UNDECIDED (ball for |x_D| - 1 contains 0), and their x_D balls must contain +-1, +-i.
import sys, json
sys.path.insert(0, '.')
import run_fibre
from r2ctx import *
import cert
r, s = 3, 2
out, ctx = context(r, s)
S, Rb, T, B, Cm, g = ctx['S'], ctx['Rb'], ctx['T'], ctx['B'], ctx['Cm'], ctx['g']
I = P('I')
gq = [P(g[j][0]) + P(g[j][1])*I for j in range(2)]
Cmat = P.matrix(2, 2, [Cm[0][0], Cm[1][0], Cm[0][1], Cm[1][1]]); Cinv = P.matsolve(Cmat, P.matid(2))
cands = []
for u in [0, 1, I, 1 + I]:
    al = [u*gq[0], u*gq[1]]
    kap = [P.component(P.component(Cinv, 1), j+1)*al[0] + P.component(P.component(Cinv, 2), j+1)*al[1] for j in range(2)]
    cands.append(((0, 0, 0, 0), kap, al))
res = cert.certify_candidates(B, S, Rb, T, cands, 400, set())
print(json.dumps(res))
