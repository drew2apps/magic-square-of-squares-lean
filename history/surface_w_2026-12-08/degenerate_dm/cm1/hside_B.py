# Written with Claude (an AI model). Tier D. The divisor B_c on Y (c = 1, i), supported on degenerate pairs, its
# push-forwards pr1_*, pr2_* (check = -c kappa, -conj(c) kappa mod E[2]) and pi_H*, and the points
# b_{c,j} = q_j*(pi_H* B_c) in E_j(K), j = a, b, c, with canonical heights (PARI, over nf).
import sys, json, math
sys.path.insert(0, '.')
from hside import *

def run(r, s, verbose=True):
    F = setup(r, s); S = F['S']
    G = D_to_S(F, W, F['q']); iG = [-G[0], W*G[1]]
    kap0 = D_to_S(F, P(1), -F['q']); T0 = [P(0), P(0)]
    O = [0]
    def eq(A, B): return (len(A) == 1 and len(B) == 1) or (len(A) > 1 and len(B) > 1 and A[0] == B[0] and A[1] == B[1])
    def imul(R): return R if len(R) == 1 else [-R[0], W*R[1]]
    deg = []
    for x in [P(1), P(-1), W, -W]:
        for sg in [1, -1]:
            deg.append(D_to_S(F, x, sg*F['q']))
    pairs = [(R1, R2) for R1 in deg for R2 in deg if S_to_D(F, R1)[0]*S_to_D(F, R2)[0] == 1]
    out = {}
    hG = P.ellheight(S, G)
    for cname, cmul in [('1', lambda R: R), ('i', imul)]:
        phi = [(R1, R2) for (R1, R2) in pairs if len(P.elladd(S, R1, cmul(R2))) == 1]
        mult = 4 // len(phi)
        div = [(mult, R1, R2) for (R1, R2) in phi]
        div += [(-1, R1, R2) for (R1, R2) in pairs if len(R1) == 1]
        div += [(-1, R1, R2) for (R1, R2) in pairs if len(R2) == 1]   # [c]^*O = (O) for a unit c
        assert sum(d[0] for d in div) == 0, div
        # push-forwards to E
        s1_ = [0]; s2_ = [0]
        for (k, R1, R2) in div:
            s1_ = P.elladd(S, s1_, P.ellmul(S, R1, k)); s2_ = P.elladd(S, s2_, P.ellmul(S, R2, k))
        c = P(1) if cname == '1' else W
        pred1 = P.ellneg(S, P.elladd(S, P.ellmul(S, kap0, 1), O) if cname == '1' else imul(kap0))
        pred2 = P.ellneg(S, kap0) if cname == '1' else imul(kap0)  # -conj(c) kappa: conj(i) = -i -> +i kappa
        d1 = P.elladd(S, s1_, P.ellneg(S, pred1)); d2 = P.elladd(S, s2_, P.ellneg(S, pred2))
        ok1 = int(P.ellorder(S, d1)) in (1, 2); ok2 = int(P.ellorder(S, d2)) in (1, 2)
        # H-side
        bs = {}
        for j, E in (('a', F['Ea']), ('b', F['Eb']), ('c', F['Ec'])):
            tot = [0]
            for (k, R1, R2) in div:
                z = H_of_pair(F, R1, R2)
                pt = qa(F, z) if j == 'a' else qbc(F, z, j)
                tot = P.elladd(E, tot, P.ellmul(E, pt, k))
            o = int(P.ellorder(E, tot)) if len(tot) > 1 else 1
            h = float(P.ellheight(E, tot)) if len(tot) > 1 else 0.0
            bs[j] = dict(pt=str(tot)[:120], order=o, height=h)
        out[cname] = dict(n_phi=len(phi), mult=mult, pr1_ok=ok1, pr2_ok=ok2, b=bs)
    res = dict(tau=[r, s], hG_K=float(hG), out=out)
    if verbose: print(json.dumps(res), flush=True)
    return res

if __name__ == '__main__':
    taus = [(2, 1), (4, 1), (5, 4), (8, 3), (10, 1), (13, 6), (22, 19), (31, 10)]
    res = [run(r, s) for (r, s) in taus]
    json.dump(res, open('hside_B.json', 'w'), indent=1)
