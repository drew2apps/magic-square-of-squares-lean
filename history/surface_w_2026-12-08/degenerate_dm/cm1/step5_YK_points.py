# Written with Claude (an AI model). Tier D.
# Search for Q(i)-points of Y_K = {(P1, P2) in D x D : x(P1) x(P2) = 1} with P_j = alpha_j G + T_j, |a|,|b| <= K.
# Real points are the special case P2 = conj(P1). Purpose: calibrate the DM sketch R3b (all K-points of Y_K have
# End-rank 1, so R3b bounds them too). Sieve by split primes (both embeddings), exact check of survivors.
import sys, math, json
import numpy as np
sys.path.insert(0, '.')
from step1 import *
import step4_mwsieve as M4

def run(r, s, K=10, nprimes=8):
    B = build(r, s); En = B['En']
    Rk = P.ellrank(En, 1)
    if not (int(Rk[0]) == 1 and int(Rk[1]) == 1): return None
    G = P.ellsaturation(En, [Rk[3][0]], 200)[0]
    S = B['S']; GS = toS_from_En(G, B['roots'][0]); iGS = iS(GS)
    tors = P.elltors(S)
    T = [[0]]
    for g, o in zip(list(tors[2]), [int(o) for o in tors[1]]):
        newT = []
        for t in T:
            cur = t
            for j in range(o): newT.append(cur); cur = P.elladd(S, cur, g)
        T = newT
    nT = len(T)
    A_, B_, T_ = np.meshgrid(np.arange(-K, K+1), np.arange(-K, K+1), np.arange(nT), indexing='ij')
    a = A_.ravel(); b = B_.ravel(); t = T_.ravel(); npts = len(a)
    alive = np.ones((npts, npts), dtype=bool)
    bad = abs(2*B['n']*B['e0']*B['k']*B['s1']*B['s2'])
    used = []
    p = 50
    while len(used) < nprimes:
        p += 1
        if p % 4 != 1 or not P.isprime(p) or bad % p == 0: continue
        tab = M4.prime_table(B, GS, iGS, T, p)
        if tab is None: continue
        for (lg, lig, lT, num, den, und) in tab['embs']:
            lt = np.array(lT)
            i = (a*lg[0] + b*lig[0] + lt[t, 0]) % tab['d1']; j = (a*lg[1] + b*lig[1] + lt[t, 1]) % tab['d2']
            nn = num[i, j]; dd = den[i, j]; uu = und[i, j]
            cond = ((np.outer(nn, nn) - np.outer(dd, dd)) % p == 0) | uu[:, None] | uu[None, :]
            alive &= cond
        used.append(p)
    idx = np.argwhere(alive)
    # exact check
    cache = {}
    def xof(k):
        if k not in cache:
            R = P.elladd(S, P.elladd(S, P.ellmul(S, GS, int(a[k])), P.ellmul(S, iGS, int(b[k]))), T[int(t[k])])
            cache[k] = xD_from_S(B, R)
        return cache[k]
    found = []
    for (k1, k2) in idx:
        x1 = xof(k1); x2 = xof(k2)
        if P(x1)*P(x2) == 1:
            found.append(((int(a[k1]), int(b[k1]), int(t[k1])), (int(a[k2]), int(b[k2]), int(t[k2])), str(x1), str(x2)))
    nondeg = [f for f in found if P(f[2])**4 != 1]
    return dict(tau=[r, s], K=K, primes=used, survivors=len(idx), found=len(found), nondegenerate=nondeg[:50], n_nondeg=len(nondeg))

if __name__ == '__main__':
    K = int(sys.argv[1]); res = []
    for (r, s) in [(2, 1), (4, 1), (5, 4), (8, 3), (10, 1), (13, 6)]:
        out = run(r, s, K)
        if out: print(json.dumps(out), flush=True); res.append(out)
    json.dump(res, open('step5_YK_K%d.json' % K, 'w'), indent=1)
