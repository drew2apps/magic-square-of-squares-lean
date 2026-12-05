"""Written by an AI model (g2), not read by a person.
Positive control for starJ.py: the same system with the third relation replaced by rel = rel(planted point), for a
planted point over GF(32003) (pattern (2,2,1,1,1,1), x = (2, 3, 5), mu = (2, 3, 7)); the solver must return a non-unit ideal that
contains the planted point.  usage: starJ_plant.py"""
import sys
sys.argv = ['starJ.py', '32003', 'norel']
src = open('starJ.py').read().split('t0 = time.time(); tot = 0')[0]
exec(src)
from sage.all__sagemath_singular import GF
QQ = GF(32003)
m = (2, 2, 1, 1, 1, 1); trs = triples(m)
ok = 0
for tr in trs[:3]:
    pass  # build() without the relation (NOREL stays True); the planted relation is added below
    R, I, roots, D = build(m, tr); G = R.gens_dict()
    pt = {G['x0']: 2, G['x1']: 3, G['x2']: 5, G['mu1']: 2, G['mu2']: 3, G['mu3']: 7, G['nu1']: QQ(1) / 2, G['nu2']: QQ(1) / 3, G['nu3']: QQ(1) / 7}
    zz = 1 / R(G['zz'] * 0 + 1)
    rel = sum(EPS[k] * (G['mu%d' % (k + 1)] * D(a) ** 2 + G['nu%d' % (k + 1)] * D(tuple(x - y for x, y in zip(m, a))) ** 2) for k, a in enumerate(tr))
    R0 = rel.subs(pt)
    eqs = [(rel - R0).coefficient({G['t']: 8 - j, G['s']: j}) for j in range(9)] + list(I.gens())
    J = R.ideal(eqs)
    full = dict(pt); full[G['zz']] = 1 / (QQ(2 * 1 * 3 * 2 * 5 * 4) * (2 - 3) * (2 - 5) * (3 - 5))
    inside = all(g.subs(full).subs({G['t']: 1, G['s']: 1}) == 0 for g in J.gens())
    print('planted, triple', tr, ': unit =', J.is_one(), '; planted point satisfies the generators:', inside)
    ok += (not J.is_one()) and inside
print('CONTROL', 'PASS' if ok == 3 else 'FAIL')
