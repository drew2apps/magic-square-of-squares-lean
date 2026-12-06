# Written by an AI model (ms), not read by a person.
# Round 11, item 2: census program experiments/census_extended/census_1000_3000/dm_pari.py (dm_curve) on E_tau1 at (12204,9853).
# Positive control first: the census row (12959,2287) with the census's own curves (as in item14/dm_new.py control).
# Two documented deviations, both forced: rank_bounds is replaced by the certified value (1,1) for this curve
# (upper bound from Magma TwoPowerIsogenyDescentRankBound, item17/ms_14_answer.txt; PARI ellrank gives [1,3]), and the
# generator (Magma's point, transferred to this model) is supplied where dm_curve calls ellrank(E,2)[3]; the rest of
# dm_curve runs unchanged (saturation <= 1000, height bounds, enumeration, relation polynomials, classify_t).
import sys, math, json, importlib.util, inspect
from fractions import Fraction as Fr
spec = importlib.util.spec_from_file_location("dm_pari", str(__import__('pathlib').Path(__file__).resolve().parents[4] / 'experiments' / 'census_extended' / 'census_1000_3000' / 'dm_pari.py'))
dm = importlib.util.module_from_spec(spec); spec.loader.exec_module(dm)
pari = dm.pari
mode = sys.argv[1]
if mode == 'control':
    for ainv, rel, Cx, to_t, name in dm.all_curves(12959, 2287):
        print("CONTROL", json.dumps(dm.dm_curve(12959, 2287, ainv, rel, Cx, to_t, name), default=str)[:300], flush=True)
    raise SystemExit
d = json.loads([l for l in open('etau1.out') if l.startswith('{')][0])
m, n = d['pair']; c3, c2, c1, c0 = d['c']; ainv = d['ainv']
E = pari.ellinit(ainv); Em = pari.ellminimalmodel(E); v = pari.ellisisom(Em, E)   # E = Em^v
xm = pari(53580562017559880486221249); ym = pari.ellordinate(Em, xm)[0]
Gm = [xm, ym]; G = pari.ellchangepoint(Gm, v)
assert pari.ellisoncurve(E, G)
print("generator on the model", ainv[:2], "...: G =", G, " hhat =", pari.ellheight(E, G), flush=True)
LOG = []
_ct = dm.classify_t
def classify_logged(mm, nn, t):
    r = _ct(mm, nn, t); LOG.append((str(t), r)); return r
dm.classify_t = classify_logged
dm.rank_bounds = lambda E_: (1, 1)
src = inspect.getsource(dm.dm_curve).replace("pts = pari.ellrank(E, 2)[3]", "pts = [SUPPLIED_G]")
ns = dict(vars(dm)); ns['SUPPLIED_G'] = G
exec(src, ns)
rel = (-(c3 * c3) + 0 * pari('x'), pari('x'))          # X1 * X2 = c3^2
Cx = 2 * math.log(c3 * c3 + 2)
def to_t(X):
    w = X / c3
    if w < 0 or not dm.issq(w): return []
    out = []
    for sv in {dm.sqrt_fr(w), -dm.sqrt_fr(w)}:
        if sv != 1: out.append((1 + sv) / (1 - sv))          # s = 1 is t = infinity (not on C_08L: 2S not a square)
    return out
res = ns['dm_curve'](m, n, ainv, rel, Cx, to_t, 'E_tau1 pair (08L/tau, 08U/tau iota)')
# t = +-1 (s = 0, infinity): there one of the two maps is O, outside DM1; tested directly
direct = {str(tt): dm.classify_t(m, n, Fr(tt)) for tt in (1, -1)}
print(json.dumps(dict(result=res, all_t_tested=sorted(set(LOG)), direct_t_pm1=direct), default=str)[:3000], flush=True)
