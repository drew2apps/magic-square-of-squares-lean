# Written with Claude (an AI model). Tier D. Step 1 over all primitive tau with r <= RMAX and rank E_n(Q) = 1.
import sys, math, json
sys.path.insert(0, '.')
from step1 import *
RMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 22
out = []
def add(E, X, Y): return P.elladd(E, X, Y)
def neg(E, X): return P.ellneg(E, X)
def mul(E, X, k): return P.ellmul(E, X, k)
for r in range(2, RMAX+1):
    for s in range(1, r):
        if (r - s) % 2 == 0 or math.gcd(r, s) != 1: continue
        B = build(r, s)
        En = B['En']; n = B['n']
        R = P.ellrank(En, 1)
        if not (int(R[0]) == 1 and int(R[1]) == 1): continue
        G = R[3][0]
        G = P.ellsaturation(En, [G], 200)[0]
        c = B['s1']**2 + B['s2']**2; aa = B['ab']; bb = 2*B['s1']*B['s2']
        Ptri = [P(c*c)/4, P(c*(aa*aa - bb*bb))/8]
        assert P.ellisoncurve(En, Ptri)
        hG = P.ellheight(En, G); hT = P.ellheight(En, Ptri)
        idx = round(math.sqrt(float(hT/hG)))
        lam = B['roots'][0]
        S = B['S']
        GS = toS_from_En(G, lam); assert P.ellisoncurve(S, GS)
        iGS = iS(GS); assert P.ellisoncurve(S, iGS)
        tors = P.elltors(S)
        # list torsion points: generate group
        gens = list(tors[2]); orders = [int(o) for o in tors[1]]
        T = [[0]]
        for g, o in zip(gens, orders):
            newT = []
            for t in T:
                cur = t
                for j in range(o):
                    newT.append(cur); cur = add(S, cur, g)
            T = newT
        Tset = [str(t) for t in T]
        hS = P.ellheight(S, GS)
        # degenerate points
        degen = []
        for x in [P(1), P(-1), W, -W]:
            for sg in [1, -1]:
                Rpt = S_from_D(B, x, sg)
                assert P.ellisoncurve(S, Rpt)
                # back-map check
                xb = xD_from_S(B, Rpt)
                assert xb == x, (x, xb)
                if len(Rpt) == 1: degen.append((str(x), sg, (0, 0), '[0]')); continue
                if int(P.ellorder(S, Rpt)) > 0: degen.append((str(x), sg, (0, 0), str(Rpt))); continue
                h = P.ellheight(S, Rpt); rat = float(h/hS); N = round(rat)
                found = None
                for a in range(-int(math.isqrt(N))-1, int(math.isqrt(N))+2):
                    for b in range(-int(math.isqrt(N))-1, int(math.isqrt(N))+2):
                        if a*a + b*b != N: continue
                        cand = add(S, mul(S, GS, a), mul(S, iGS, b))
                        diff = add(S, Rpt, neg(S, cand))
                        if int(P.ellorder(S, diff)) > 0: found = (a, b, str(diff)); break
                    if found: break
                degen.append((str(x), sg, (found[0], found[1]) if found else None, found[2] if found else ('ratio %.6f' % rat)))
        # (1+i)-divisibility of GS + t
        div = []
        for t in T:
            X = add(S, GS, t)
            Y = add(S, X, neg(S, iS(X)))   # (1 - i) X
            d = P.ellisdivisible(S, Y, 2)
            if d: div.append(str(t))
        row = dict(tau=[r, s], n=n, core_n=int(P.core(abs(n))), e0=B['e0'], eps=B['eps'], G=str(G), Ptri_index=idx,
                   hG=float(hG), tors_S=str(tors[1]), degen=degen, one_plus_i_divisible=div, lam=str(lam))
        out.append(row)
        print(json.dumps(row), flush=True)
json.dump(out, open('step1_r%d.json' % RMAX, 'w'), indent=1)
