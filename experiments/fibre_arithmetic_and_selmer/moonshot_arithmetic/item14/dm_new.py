# Written by an AI model (ms), not read by a person.
# Demjanenko-Manin at (12201,7360) on the new pair: E1: y^2 = g(x), E2: y^2 = x g(x), x = t^2, g(t^2) = F_L F_U F_4,
# using the census program experiments/census_extended/census_1000_3000/dm_pari.py (dm_curve) unchanged except rank_bounds effort.
# Weierstrass models: E1: Y^2 = X^3 + c2 X^2 + c1 c3 X + c0 c3^2, X = c3 x;  E2: Y^2 = X^3 + c1 X^2 + c2 c0 X + c3 c0^2,
# X = c0 / x.  An isomorphism E2 -> E1 (ellisisom: X1 = u^2 X2 + r) gives X1' = u^2 c0 / x + r = u^2 c0 c3 / X1 + r:
# relation  -(r X + u^2 c0 c3) + X * X' = 0.  to_t: t = +-sqrt(X / c3).
import sys, math, importlib.util, json
from fractions import Fraction as Fr
spec = importlib.util.spec_from_file_location("dm_pari", str(__import__('pathlib').Path(__file__).resolve().parents[4] / 'experiments' / 'census_extended' / 'census_1000_3000' / 'dm_pari.py'))
dm = importlib.util.module_from_spec(spec); spec.loader.exec_module(dm)
pari = dm.pari
def rank_bounds4(E):
    isos = [pari.ellinit(c) for c in pari.ellisomat(pari.ellminimalmodel(E), 0, 1)[0]]
    lo, hi = 0, 99
    for eff in (0, 1, 2, 4):
        for F in isos:
            rk = pari.ellrank(F, eff); lo = max(lo, int(rk[0])); hi = min(hi, int(rk[1]))
            if lo == hi: return lo, hi
    return lo, hi
dm.rank_bounds = rank_bounds4
mode = sys.argv[1]
if mode == 'control':
    m, n = int(sys.argv[2]), int(sys.argv[3])
    for ainv, rel, Cx, to_t, name in dm.all_curves(m, n):
        print(json.dumps(dm.dm_curve(m, n, ainv, rel, Cx, to_t, name), default=str)[:400], flush=True)
else:
    m, n = int(sys.argv[2]), int(sys.argv[3])
    x = pari('x'); t = pari('t')
    FL = (m+n)**2*(t-1)**2 + (m-n)**2*(t+1)**2; FU = (m-n)**2*(t-1)**2 + (m+n)**2*(t+1)**2; F4 = 2*(m*m+n*n)*(t*t+1)
    g = pari.substpol(FL*FU*F4, 't^2', 'x')
    c3, c2, c1, c0 = (int(pari.polcoef(g, k, 'x')) for k in (3, 2, 1, 0))
    a1 = [0, c2, 0, c1*c3, c0*c3*c3]; a2 = [0, c1, 0, c2*c0, c3*c0*c0]
    E1 = pari.ellinit(a1); E2 = pari.ellinit(a2)
    iso = pari.ellisisom(E2, E1)
    print("ellisisom(E2,E1):", iso, flush=True)
    u, r, s, tt = (pari(iso[k]) for k in range(4))
    assert s == 0 and tt == 0, "isomorphism with s, t != 0 (a1 = a3 = 0 on both, so expected s = t = 0)"
    K = u**2 * c0 * c3     # X1(iota P2) = u^2 X2 + r, X2 = c0 / x = c0 c3 / X1
    # check the coordinate maps on a sample t
    rel = (-(r*x + K), x)
    Cx = 2*math.log(abs(float(r)) + abs(float(K)) + 2)
    def to_t(X):
        w = X / c3
        if w < 0 or not dm.issq(w): return []
        q = dm.sqrt_fr(w); return [q, -q] if q != 0 else [q]
    out = dm.dm_curve(m, n, a1, rel, Cx, to_t, 'LU4 pair (new)')
    print(json.dumps(out, default=str)[:1500], flush=True)
