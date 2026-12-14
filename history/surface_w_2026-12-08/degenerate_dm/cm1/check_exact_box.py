# Written with Claude (an AI model). Tier D. Independent check of the sieve: exact PARI computation of x(V/U) for
# every alpha G + T with |a|, |b| <= K on one fibre, testing N(x) = 1 directly (no modular shortcuts).
import sys, json, time
sys.path.insert(0, '.')
from step1 import *
r, s, K = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
B = build(r, s); En = B['En']
Rk = P.ellrank(En, 1); G = P.ellsaturation(En, [Rk[3][0]], 200)[0]
S = B['S']; GS = toS_from_En(G, B['roots'][0]); iGS = iS(GS)
tors = P.elltors(S)
T = [[0]]
for g, o in zip(list(tors[2]), [int(o) for o in tors[1]]):
    newT = []
    for t in T:
        cur = t
        for j in range(o): newT.append(cur); cur = P.elladd(S, cur, g)
    T = newT
t0 = time.time(); real = []; cnt = 0
rowstart = P.ellmul(S, GS, -K)
for a in range(-K, K+1):
    cur = P.elladd(S, P.ellmul(S, GS, a), P.ellmul(S, iGS, -K))
    for b in range(-K, K+1):
        for ti, Tt in enumerate(T):
            R = P.elladd(S, cur, Tt)
            x = xD_from_S(B, R); cnt += 1
            xx = P(x)
            nrm = P.norm(xx) if str(P.type(xx)) == 't_POLMOD' else xx**2
            if nrm == 1: real.append((a, b, ti, str(x)))
        cur = P.elladd(S, cur, iGS)
print(json.dumps(dict(tau=[r, s], K=K, tested=cnt, real=real, secs=round(time.time()-t0, 1))))
