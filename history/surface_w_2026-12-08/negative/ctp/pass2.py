# Written with Claude (an AI model). Tier D. Second pass on the undecided ('?') residual classes of classify.py:
# use the whole isogeny class (ellisomat): the rank upper bound is min over the class of ellrank's r2 (2-descent +
# 2-part of the Cassels pairing on each curve), and points found on any isogenous curve are mapped back to E by the
# dual isogeny, then 2-saturated on E. Re-decide (i)/(ii) for every residual class of the fibre.
# Usage: pass2.py cls.json out.json [effort]
import sys, json, time
from functools import reduce
sys.path.insert(0, '.'); sys.dont_write_bytecode = True
from ctplib import *

def prod(c): return reduce(lambda u, v: u*v, c, 1)

def indep(E, pts):
    out = []
    for Q in pts:
        if pari.ellorder(E, Q): continue
        M = pari.ellheightmatrix(E, out + [Q])
        if abs(float(pari.matdet(M))) > 1e-8 * max(1.0, float(pari.matdet(pari.ellheightmatrix(E, out))) if out else 1.0):
            out.append(Q)
    return out

def analyse2(r, s, which, effort):
    P = params(r, s); E = curve(P, which)
    M = pari.ellisomat(E)
    r2min = 10**9; pts = []; info = []
    for tr in M[0]:
        Ei = pari.ellinit(tr[0])
        R = pari.ellrank(Ei, effort)
        r2min = min(r2min, int(R[1])); info.append((int(R[0]), int(R[1]), int(R[2])))
        for Q in R[3]:
            pts.append(pari.ellisogenyapply(tr[2], Q))
    pts = [Q for Q in pts if len(Q) == 2 and pari.ellisoncurve(E, Q)]
    L = indep(E, pts)
    if L: L = list(pari.ellsaturation(E, L, 3))
    T = pari.elltors(E)
    tg = [kummer(E, which, P, g) for g in T[2]]
    I = span(tg + [kummer(E, which, P, g) for g in L])
    return dict(r2min=r2min, npts=len(L), full=(len(L) == r2min), iso=info, I=I)

if __name__ == '__main__':
    cls = json.load(open(sys.argv[1])); eff = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    cnt = {}
    for key, ent in cls.items():
        r, s = map(int, key.split(','))
        for which, v in ent.items():
            if not any(x['case'] == '?' for x in v['res']):
                for x in v['res']: cnt[(which, x['case'])] = cnt.get((which, x['case']), 0) + 1
                continue
            t0 = time.time()
            a2 = analyse2(r, s, which, eff)
            v['r2min'] = a2['r2min']; v['npts2'] = a2['npts']; v['iso'] = a2['iso']
            v['image2'] = [sorted(x) for x in a2['I']]
            for x in v['res']:
                if x['case'] == '?':
                    c = frozenset(x['primes'])
                    if c in a2['I']: x['case'] = 'i'; x['how'] = 'isogenous-curve points'
                    elif a2['full']: x['case'] = 'ii'; x['how'] = 'rank %d = r2min, points saturated' % a2['r2min']
                cnt[(which, x['case'])] = cnt.get((which, x['case']), 0) + 1
            print(key, which, 'r2min', a2['r2min'], 'pts', a2['npts'], [(x['d'], x['case']) for x in v['res']],
                  '%.1fs' % (time.time() - t0), flush=True)
    print('COUNTS', sorted(cnt.items()))
    json.dump(cls, open(sys.argv[2], 'w'))
