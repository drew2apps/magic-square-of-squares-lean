# Written with Claude (an AI model). Route E1 (torsion Z/4 x Z/2): the rank is an isogeny invariant, so run the
# repository's complete 2-descent with the Cassels-Tate pairing (ea_dm.rank_exact) on a curve of the isogeny class
# with torsion exactly Z/2 x Z/2 (PARI ellisomat; model y^2 = (x-e1)(x-e2)(x-e3), integer e_i), with a point of
# infinite order found by PARI on that curve (checked on the curve by rank_exact's Kummer step).
import os, sys, json
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import dm_fibre as D
from routes import route, ainv
P = D.P
mw = json.load(open(os.path.join(HERE, 'mw.json')))
res = {}
for key, rec in mw.items():
    name, rs = key.split()
    if name != 'E1': continue
    r, s = map(int, rs.split(','))
    a2, a4, a6 = ainv(route(name, r, s)['es'])
    E = P.ellinit([0, a2, 0, a4, a6]); L = P.ellisomat(E, 0, 1)[0]
    done = None
    for cc in L:
        Ec = P.ellinit(cc)
        T = P.elltors(Ec)
        if [int(v) for v in T[1]] != [2, 2]: continue
        # model with a1 = a3 = 0 and integer roots
        F = P('(E)->my(b2=E.b2,b4=E.b4,b6=E.b6); 4*x^3+b2*x^2+2*b4*x+b6')(Ec)   # y'^2 = F(x), y' = 2y + a1 x + a3
        rts = [Fr(str(z)) for z in P.nfroots(None, F)] if False else None
        R = P.polrootsmod if False else None
        fac = P.factor(F); lin = [fac[0][i] for i in range(len(fac[0])) if int(P.poldegree(fac[0][i])) == 1]
        if len(lin) != 3 and not (len(lin) == 2 and False): continue
        roots = [-Fr(str(P.polcoef(g, 0))) / Fr(str(P.polcoef(g, 1))) for g in lin]
        # y'^2 = 4 prod (x - e); put X = 4x, Y = 4y': Y^2 = prod (X - 4e)
        es = tuple(4 * e for e in roots)
        den = 1
        for e in es: den = den * e.denominator // __import__('math').gcd(den, e.denominator)
        es = tuple(int(e * den * den) for e in es)          # scale X by den^2 (Y by den^3)
        pts = P.ellrank(Ec, 4)[3]
        if len(pts) == 0: continue
        Q = pts[0]
        x0 = Fr(str(Q[0])); y0 = Fr(str(Q[1]))
        yp = 2 * y0 + Fr(str(Ec[0])) * x0 + Fr(str(Ec[2]))
        G = (4 * x0 * den * den, 4 * yp * den ** 3)
        try:
            R = D.EAD.rank_exact(dict(es=es), G)
            done = dict(model_es=[str(e) for e in es], dim=R['dim'], rho=R['rho'], lo=R['lo'], up=R['up'])
        except AssertionError as e:
            done = dict(error=str(e)[:150])
        break
    res[key] = done; print(key, done, flush=True)
json.dump(res, open(os.path.join(HERE, 'rank_exact_e1.json'), 'w'), indent=1)
