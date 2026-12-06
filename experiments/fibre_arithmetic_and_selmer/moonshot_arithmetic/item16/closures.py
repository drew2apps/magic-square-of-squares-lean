# Written by an AI model (ms), not read by a person.
# Round 10, item 1: the full point enumeration behind the two Demjanenko-Manin closures, made explicit.
# Re-runs item14/dm_new.py's setup (census dm_pari.dm_curve, unchanged) on the {L,U,4} pair at (12201,7360) and
# (13348,3795), with classify_t wrapped to record EVERY rational t produced from the candidate set (dm_curve only
# returns the non-'no' ones).  Then: (i) S = m^2 + n^2 is a square; (ii) C_LU4 : y^2 = F_L F_U F_4(t) has no rational
# points at infinity (leading coefficient 8 S^3, a square iff 2S is); (iii) the finite rational points of C_LU4 have
# t in the recorded list, and at t = +-1, F_L F_U F_4 = 64 (m^2 - n^2)^2 S.  So C_LU4(Q) is determined exactly.
import sys, math, json, importlib.util
from fractions import Fraction as Fr
spec = importlib.util.spec_from_file_location("dm_pari", str(__import__('pathlib').Path(__file__).resolve().parents[4] / 'experiments' / 'census_extended' / 'census_1000_3000' / 'dm_pari.py'))
dm = importlib.util.module_from_spec(spec); spec.loader.exec_module(dm)
pari = dm.pari
LOG = []
_ct = dm.classify_t
def classify_logged(m, n, t):
    v = _ct(m, n, t); LOG.append((Fr(t), v)); return v
dm.classify_t = classify_logged
def rank_bounds4(E):
    isos = [pari.ellinit(c) for c in pari.ellisomat(pari.ellminimalmodel(E), 0, 1)[0]]
    lo, hi = 0, 99
    for eff in (0, 1, 2, 4):
        for F in isos:
            rk = pari.ellrank(F, eff); lo = max(lo, int(rk[0])); hi = min(hi, int(rk[1]))
            if lo == hi: return lo, hi
    return lo, hi
dm.rank_bounds = rank_bounds4
for m, n in [(12201, 7360), (13348, 3795)]:
    LOG.clear()
    x = pari('x'); t = pari('t')
    FL = (m+n)**2*(t-1)**2 + (m-n)**2*(t+1)**2; FU = (m-n)**2*(t-1)**2 + (m+n)**2*(t+1)**2; F4 = 2*(m*m+n*n)*(t*t+1)
    g = pari.substpol(FL*FU*F4, 't^2', 'x')
    c3, c2, c1, c0 = (int(pari.polcoef(g, k, 'x')) for k in (3, 2, 1, 0))
    assert c0 == c3 and c1 == c2, "g palindromic"
    a1 = [0, c2, 0, c1*c3, c0*c3*c3]
    E = pari.ellinit(a1)
    K = c0 * c3
    rel = (-(0*x + K), x)                     # X1 * X2 = c3^2 (the identity isomorphism, as in dm_new.out)
    Cx = 2*math.log(abs(K) + 2)
    def to_t(X):
        w = X / c3
        if w < 0 or not dm.issq(w): return []
        q = dm.sqrt_fr(w); return [q, -q] if q != 0 else [q]
    out = dm.dm_curve(m, n, a1, rel, Cx, to_t, 'LU4 pair')
    S = m*m + n*n; rS = math.isqrt(S)
    ts = sorted(set(tt for tt, _ in LOG))
    def val(tt): return dm.fr(pari.subst(FL*FU*F4, 't', pari('%d/%d' % (tt.numerator, tt.denominator))))
    pts = [tt for tt in ts if dm.issq(val(tt))]
    print(json.dumps(dict(pair=[m, n], E=[0, c2, 0, c2*c3, c3**3], c3=c3, rank=out.get('rank'), hG=out.get('hG'), B=out.get('B'),
                          Cextra=Cx, amax=out.get('amax'), ntors=out.get('ntors'), ncand=out.get('ncand'), status=out.get('status'),
                          S_is_square=(rS*rS == S), sqrtS=rS, two_S_square=dm.issq(2*S),
                          all_t_from_candidates=[str(v) for v in ts], verdicts={str(a): b for a, b in LOG},
                          t_with_FLFUF4_square=[str(v) for v in pts],
                          value_at_t1_is_64_m2n2sq_S=(val(Fr(1)) == 64*(m*m-n*n)**2*S))), flush=True)
