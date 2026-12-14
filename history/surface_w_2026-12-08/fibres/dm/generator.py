# Written with Claude (an AI model). That G generates E(Q) modulo torsion, for every closing route curve, without PARI:
#  (a) 2: full 2-torsion (E1, E3, H12): the Kummer map delta(P) = (x - e1, x - e2) (exact square classes) is injective
#      on E(Q)/2E(Q); G - T in 2E(Q) iff delta(G) delta(T) is trivial; checked false for every torsion T.
#      One 2-torsion point (Epc, Epq, Euw): exact_last_pair.saturation at l = 2 (G and G + T not doubles mod q).
#  (b) odd l <= 97: ea_dm.saturation_odd / wdm2.saturation_odd2 (exact, reduction mod good q).
#  (c) index: every point of infinite order has hhat >= hhat(G)_hi / 100^2 (lam_exact with torsion excluded and every
#      point found in the box checked to have hhat >= m^2 * need by an exact enclosure), so G = k G1 + T forces k <= 100 (k^2 <= hhat(G)/need <= 100^2),
#      and (a), (b) exclude every prime factor of such k.
import os, sys, json
from fractions import Fraction as Fr
from math import gcd, isqrt
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import dm_fibre as D
sys.path.insert(0, HERE)
import wdm2 as D2, wdm3 as D3
import index_bound as IB
from routes import route, ainv
from routes2 import route2
P, X, RI, SE = D.P, D.X, D.RI, D.SE
def issq(q): return D.issq(q)
def kummer_ok(E, es, G, tors):
    e1, e2, e3 = [Fr(e) for e in es]
    def dl(Q):
        if Q is None: return (Fr(1), Fr(1))
        x = Q[0]
        if x == e1: return ((e1 - e2) * (e1 - e3), e1 - e2)
        if x == e2: return (e2 - e1, (e2 - e1) * (e2 - e3))
        return (x - e1, x - e2)
    dG = dl(G)
    for T in tors:
        dT = dl(T)
        if issq(dG[0] * dT[0]) and issq(dG[1] * dT[1]): return False
    return True
def run(key, ai, G, es=None):
    E = X.Ell(*ai); Ep = P.ellinit([0, ai[0], 0, ai[1], ai[2]])
    tors = D.torsion_from(E, [[str(q[0]), str(q[1])] for q in D2.tp(Ep)])
    if es is not None: two = kummer_ok(E, es, G, tors)
    else:
        T = [t for t in tors if t is not None and t[1] == 0][0]
        X.saturation(E, G, T, 2); two = True
    odd = D2.saturation_odd2(E, G, 97)
    lo, hi, B, U, k = D.EAD.enclose(E, G)
    need = hi / 100 ** 2
    Mm = P('(E)->my(v,M=ellminimalmodel(E,&v)); [M.a1,M.a2,M.a3,M.a4,M.a6,v]')(Ep)
    a1, a2m, a3, a4m, a6m, v = Mm
    assert int(a1) == 0 and int(a3) == 0
    Em = X.Ell(int(a2m), int(a4m), int(a6m))
    torsx = set(Fr(str(q[0])) for q in D2.tp(P.ellinit([0, int(a2m), 0, int(a4m), int(a6m)])))
    res = IB.lam_tors(Em, need, torsx)
    assert 'refused' not in res, res
    for xs in res['found']:
        x0 = Fr(xs); y0 = Fr(isqrt((Em.f(x0) * x0.denominator ** 6).numerator), x0.denominator ** 3)
        assert Em.on((x0, y0))
        qlo, qhi, _, _, _ = D.EAD.enclose(Em, (x0, y0))
        assert qlo >= res['m'] ** 2 * need, ('a small point found in the box', xs)
    ok = two and res is not None
    print(key, '2-saturated: %s; odd l <= 97: done; index: every point of infinite order has hhat >= %.3g (m=%d, box %d, '
          'found %s, each with hhat >= m^2 need) => G generates' % (two, float(need), res['m'], res['X0'], res['found']), flush=True)
    assert two
    return True
if __name__ == '__main__':
    mw = json.load(open(os.path.join(HERE, 'mw.json')))
    for key, rec in mw.items():
        if rec.get('rank') != 1: continue
        name, rs = key.split(); r, s = map(int, rs.split(','))
        es = route(name, r, s)['es']
        run(key, ainv(es), (Fr(rec['gens'][0][0]), Fr(rec['gens'][0][1])), es=es)
    for rec in json.load(open(os.path.join(HERE, 'wdm2.json'))):
        run('%s %d,%d' % (rec['route'], *rec['tau']), route2(rec['route'], *rec['tau'])['ainv'], (Fr(rec['G'][0]), Fr(rec['G'][1])))
    for rec in json.load(open(os.path.join(HERE, 'wdm3.json'))):
        run('%s %d,%d' % (rec['route'], *rec['tau']), D3.curve('u', *rec['tau'])['ainv'], (Fr(rec['G'][0]), Fr(rec['G'][1])))
    print('ALL GENERATORS CONFIRMED')
