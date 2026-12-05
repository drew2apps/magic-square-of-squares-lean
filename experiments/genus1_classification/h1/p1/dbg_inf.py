# Written by an AI model (h1), not read by a person.
import sys
sys.path.insert(0, '.')
from p1lib import *
import json, sympy as sp
for seed in (1, 2):
    ch = [c for c in make_charts(seed) if c.name == 'line at infinity'][0]
    print(seed, ch.Xts, ch.Yts, ch.Wts)
om = json.loads(open('omegas.json').read().split('\n', 1)[1])['omega_4']
xs, ys, dxs, dys, t, s = sp.symbols('x y dx dy t s')
num = sum(int(c) * xs**int(k.split(',')[0]) * ys**int(k.split(',')[1]) * dxs**int(kk) * dys**(4 - int(kk))
          for kk, d in om['A'].items() for k, c in d.items())
den = 1
for (a, b, c, n) in om['den']:
    den *= (a * xs + b * ys + c)**n
for seed in (1, 2):
    ch = [c for c in make_charts(seed) if c.name == 'line at infinity'][0]
    g1 = sp.sympify(str(ch.Xts).replace('^', '**')); g2 = sp.sympify(str(ch.Yts).replace('^', '**'))
    X = g1 / t; Y = g2 / t
    dt, ds = sp.symbols('dt ds')
    dX = sp.diff(X, t) * dt + sp.diff(X, s) * ds
    dY = sp.diff(Y, t) * dt + sp.diff(Y, s) * ds
    e = sp.together((num / den).subs({xs: X, ys: Y, dxs: dX, dys: dY}))
    N, D = sp.fraction(e)
    Np = sp.Poly(sp.expand(N), dt, ds)
    print('seed', seed, 'den', sp.factor(D))
    for mon, c in Np.terms():
        cc = sp.factor(c)
        print('  ', mon, 'ord_t numerator', min(m[0] for m in sp.Poly(sp.expand(c), t).monoms()))
