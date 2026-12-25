# Written with Claude (an AI model), agent C4K, 23 Dec 2026. Tier D.
# Per-fibre hypothesis (H'_k) of Theorem 108-f^k on W_k: E'_k(Q(i)) = Z[i] P1' + E'_k[2], where
# E'_k: y^2 = x^3 + (abk/2)^2 x (integral model Y^2 = X^3 + 4(abk)^2 X, X = 4x, Y = 8y), P1' = (k b^2/2, k^2 b^2 N/2).
# Checks: (a) PARI ellrank [1,1] over Q; (b) P1' generates E'(Q) mod torsion: ellsaturation at all primes <= n_max with
#   n_max^2 <= h(P1') / ((1/4) log D' - (1/2) log 2)/2   (BST lower bound on E_{D'}, D' = core|abk|, pulled back through the
#   2-isogeny E_{abk} -> E'_k: h_{E'}(Q) = h_{E_{abk}}(dual(Q))/2);  (c) over Q(i): torsion = E'[2] and no P1' + T is
#   (1+i)-divisible ((1-i)(P1' + T) not in 2E'(Q(i)), T in E'[2]); with (a), (b) these give index 1 (2-power index argument).
import sys, math, json, time; sys.path.insert(0, '.')
from ct import pari, pi_of_k, fibres, core, factorint
KQ = pari.nfinit('w^2+1'); w = pari('Mod(w, w^2+1)')
def run(k, r, s, s1, s2, effort=1):
    a, b = s1 + s2, s1 - s2; N = math.isqrt((s1*s1 + s2*s2)//k); assert k*N*N == s1*s1 + s2*s2
    out = dict(tau=[r, s], ab_sign=1 if a*b > 0 else -1)
    if a*b > 0: return out           # root number +1 with the forced point: rank >= 2 expected, hypothesis fails
    A4 = 4*(a*b*k)**2
    E = pari.ellinit([0, 0, 0, A4, 0]); P = [2*k*b*b, 4*k*k*b*b*N]; assert pari.ellisoncurve(E, P)
    rk = pari.ellrank(E, effort); lo, hi = int(rk[0]), int(rk[1]); out['rank'] = [lo, hi]
    if not (lo == hi == 1): return out
    h = float(pari.ellheight(E, P)); out['h'] = h
    Dp = core(abs(a*b*k)); lb = (0.25*math.log(Dp) - 0.5*math.log(2))/2
    nmax = int(math.sqrt(h/lb)) + 1
    sat = pari.ellsaturation(E, [P], max(nmax, 2)); hs = float(pari.ellheight(E, sat[0]))
    out['index_sq'] = round(h/hs, 6); out['nmax'] = nmax
    EK = pari.ellinit([0, 0, 0, A4, 0], KQ)
    tors = pari.elltors(EK); out['torsQi'] = int(tors[0])
    m = 2*a*b*k   # E'[2] = {O, (0,0), (+- i m, 0)} on the integral model (x^2 + 4(abk)^2 = 0)
    Ts = [[0], [0, 0], [m*w, 0], [-m*w, 0]]
    def mulI(Q): return [-Q[0], w*Q[1]] if len(Q) == 2 else Q
    bad = []
    for j, T in enumerate(Ts):
        lam = pari.elladd(EK, P, T)
        if len(lam) == 1: lam = [0]
        # (1 - i) lam = lam - [i] lam
        il = mulI(lam); lm = pari.elladd(EK, lam, [il[0], -il[1]]) if len(lam) == 2 else [0]
        if pari.ellisdivisible(EK, lm, 2): bad.append(j)
    out['one_plus_i_saturated'] = (len(bad) == 0)
    out['H'] = bool(out['index_sq'] == 1.0 and out['torsQi'] == 4 and not bad)
    return out
if __name__ == '__main__':
    k, R0, R, tmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    t0 = time.time(); fo = open(f'fibres_fk_k{k}_r{R0}-{R}.jsonl', 'w')
    for (r, s, s1, s2) in fibres(k, R0, R):
        if time.time() - t0 > tmax: print('time cap at', (r, s)); break
        o = run(k, r, s, s1, s2); fo.write(json.dumps(o) + '\n'); fo.flush()
    print('done', k, R0, R, round(time.time() - t0))
