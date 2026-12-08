# Written with Claude (an AI model). Index bound for the generators of the closing routes: exact_last_pair.lam_exact
# (Cremona-Prickett-Siksek Thms 2, 15 and Silverman 1990 as the repository quotes them; exact search) with one change:
# rational torsion points are excluded from the search (lam_exact asserts that the box holds no point at all, which
# fails when a torsion point has small height). need = hhat(G)_hi / 1009^2: a point G1 with G = k G1 + T and k > 1 has
# k divisible by a prime >= 1009 (G saturated at every prime <= 1000 by PARI and at 2 by the Kummer image) -- so if every
# point of infinite order has hhat >= need, G generates E(Q) modulo torsion.
import os, sys, json
from fractions import Fraction as Fr
from math import gcd, isqrt
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import dm_fibre as D
sys.path.insert(0, HERE)
import wdm2 as D2, wdm3 as D3
from routes import route, ainv
from routes2 import route2
P, X, RI, SE = D.P, D.X, D.RI, D.SE
XMAX = 3 * 10 ** 6
def lam_tors(Em, need, torsx):
    bad = sorted(RI.factor_int(Em.D))
    for p in bad: assert X.minimal_at(Em, p), ('not minimal at', p)
    m = 12
    for p in bad:
        if Em.c4 % p: m = m * RI.vp(Em.D, p) // gcd(m, RI.vp(Em.D, p))
    j = Fr(Em.c4 ** 3, Em.D)
    Binf = SE.lnplus_hi(abs(j)) / 4 + SE.lnplus_hi(Fr(abs(Em.b2), 12)) + (SE.LN2[1] if Em.b2 else 0) + Fr(1946, 1000)
    hb = m * m * need + Binf
    if not SE.ln_bounds(XMAX)[0] > hb: return dict(m=m, hb=float(hb), refused='box too large')
    X0 = 1
    while SE.ln_bounds(X0 + 1)[0] <= hb: X0 += 1
    found = []; e = 1
    while e * e <= X0:
        e2 = e * e; e4 = e2 * e2; e6 = e4 * e2
        for a in range(-X0, X0 + 1):
            v = a * a * a + Em.a2 * a * a * e2 + Em.a4 * a * e4 + Em.a6 * e6
            if v >= 0 and isqrt(v) ** 2 == v and gcd(a, e) == 1 and Fr(a, e2) not in torsx: found.append(Fr(a, e2))
        e += 1
    return dict(m=m, hb=float(hb), X0=X0, found=[str(f) for f in found])
if __name__ != "__main__": jobs = None
else:
  jobs = []
  mw = json.load(open(os.path.join(HERE, 'mw.json')))
  for key, rec in mw.items():
      if rec.get('rank') == 1:
          name, rs = key.split(); r, s = map(int, rs.split(','))
          jobs.append((key, ainv(route(name, r, s)['es']), (Fr(rec['gens'][0][0]), Fr(rec['gens'][0][1]))))
  for rec in json.load(open(os.path.join(HERE, 'wdm2.json'))):
      jobs.append(('%s %d,%d' % (rec['route'], *rec['tau']), route2(rec['route'], *rec['tau'])['ainv'], (Fr(rec['G'][0]), Fr(rec['G'][1]))))
  for rec in json.load(open(os.path.join(HERE, 'wdm3.json'))):
      jobs.append(('%s %d,%d' % (rec['route'], *rec['tau']), D3.curve('u', *rec['tau'])['ainv'], (Fr(rec['G'][0]), Fr(rec['G'][1]))))
  only = sys.argv[1:]
  out = {}
  for key, ai, G in jobs:
      if only and key not in only: continue
      E = X.Ell(*ai)
      lo, hi, B, U, k = D.EAD.enclose(E, G)
      Ep = P.ellinit([0, ai[0], 0, ai[1], ai[2]])
      Mm = P('(E)->my(v,M=ellminimalmodel(E,&v)); [M.a1,M.a2,M.a3,M.a4,M.a6,v]')(Ep)
      a1, a2m, a3, a4m, a6m, v = Mm
      if int(a1) != 0 or int(a3) != 0:
          out[key] = dict(skipped='minimal model has a1 or a3 != 0'); print(key, out[key], flush=True); continue
      u, rr = Fr(str(v[0])), Fr(str(v[1]))
      Em = X.Ell(int(a2m), int(a4m), int(a6m))
      torsx = set()
      for Q in D2.tp(P.ellinit([0, int(a2m), 0, int(a4m), int(a6m)])): torsx.add(Fr(str(Q[0])))
      res = lam_tors(Em, hi / 1009 ** 2, torsx)
      res['hi'] = float(hi)
      out[key] = res; print(key, {k_: v_ for k_, v_ in res.items()}, flush=True)
      json.dump(out, open(os.path.join(HERE, 'index_bound.json' if not only else 'index_bound_part.json'), 'w'), indent=1)
