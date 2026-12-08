# Written with Claude (an AI model). Rank (PARI ellrank: lower and upper bound), torsion (elltors, every point), and a
# generator saturated at every prime <= 1000 (PARI ellsaturation) for the route curves.  (Sage at /usr/local/bin/sage
# does not start in this container: "sage-run: not found"; so PARI is the program here, with exact checks in dm_fibre.)
import json, os, sys, cypari2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from routes import route, ainv
P = cypari2.Pari(); P.allocatemem(2 * 10 ** 9, silent=True)
PLAN = {'E1': [(4,1),(8,7),(11,8),(11,10),(12,7),(12,11)],
        'E3': [(4,1),(5,2),(8,7),(11,8),(11,10),(12,7),(13,6),(13,8)],
        'H12': [(5,2),(9,4),(10,3),(11,8),(11,10),(13,6)]}
tp = P('(E)->my(T=elltors(E),L=List()); if(T[1]==1,return([]));' +
       'if(#T[2]==1, for(i=1,T[2][1]-1, listput(L, ellmul(E,T[3][1],i))),' +
       'for(i=0,T[2][1]-1, for(j=0,T[2][2]-1, if(i||j, listput(L, elladd(E, ellmul(E,T[3][1],i), ellmul(E,T[3][2],j))))))); Vec(L)')
out = {}
for name, fl in PLAN.items():
    for (r, s) in fl:
        R = route(name, r, s); a2, a4, a6 = ainv(R['es'])
        E = P.ellinit([0, a2, 0, a4, a6])
        rk = P.ellrank(E, 4)
        rec = dict(route=name, tau=[r, s], ainv=[a2, a4, a6], rank_bounds=[int(rk[0]), int(rk[1])])
        rec['rank'] = int(rk[0]) if int(rk[0]) == int(rk[1]) else None
        if rec['rank'] == 1:
            G = P.ellsaturation(E, rk[3], 1000)
            G = [g for g in G if P.ellorder(E, g) == 0]
            assert len(G) == 1
            rec['gens'] = [[str(G[0][0]), str(G[0][1])]]
            rec['hhat'] = float(P.ellheight(E, G[0]))
        T = P.elltors(E)
        rec['tors'] = [int(v) for v in T[1]]
        rec['torspts'] = [[str(Q[0]), str(Q[1])] for Q in tp(E)]
        out['%s %d,%d' % (name, r, s)] = rec
        print(name, (r, s), {k: v for k, v in rec.items() if k != 'torspts'}, flush=True)
json.dump(out, open('mw.json', 'w'), indent=1)
