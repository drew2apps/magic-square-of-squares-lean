# Written with Claude (an AI model), reviewer rev_c4k. Re-certification of Proposition B4 on an own subdivision
# (finer, shifted grids), with my own threshold formula; c0sym's bound functions (Lemmas SR, G, LR) imported read-only.
#   need: X_c(rho) + B2 + 2L < 4 sqrt2 T (L/2 - log 2),  B2 = L + 2 log 2,  L >= log c(rho),
#   c(rho) = max((1+rho^2)/(2 rho^2), 2(1+rho^2)/(1-rho)^2, KMIN)
import sys, math, time; sys.dont_write_bytecode = True
sys.path.insert(0, '../../../experiments/exceptional_locus/surface_w/degenerate_sym')
from flint import arb
import smallrho as S, largerho as Lr, general as G
T = arb(145)/2; KMIN = int(sys.argv[1]); NSR, NG, NLR = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); off = float(sys.argv[5])
LOG2 = arb(2).log()
def margin(rho, X):
    c = ((1 + rho*rho)/(2*rho*rho)).max(2*(1 + rho*rho)/((1 - rho)**2)).max(arb(KMIN)); L = c.log()
    rhs = 4*arb(2).sqrt()*T*(L/2 - LOG2)   # 8 C0(c) <= X + 2L + B2, C0* <= sqrt2 max C0(c), C0* < T hhat <= T (L/2 - log2)
    return rhs - (X + (L + 2*LOG2) + 2*L)
def ball(a, b): return arb((a + b)/2, (b - a)/2*(1 + 1e-9))
res = {}; t0 = time.time()
# SR on [1e-4, 0.1], log grid shifted by `off` of a cell, plus overlap
lo, hi = 1e-4, 0.1; w = None
for j in range(NSR + 1):
    a = max(lo, lo*(hi/lo)**((j - off)/NSR)); b = min(hi, lo*(hi/lo)**((j + 1 - off)/NSR))
    if a >= b: continue
    rho = ball(a, b); bd = S.bounds(rho)
    for c in ('1', 'i'):
        m = float(margin(rho, bd[c]['Bball']).lower())
        if w is None or m < w[0]: w = (m, a, b, c)
res['SR'] = w; w = None
lo, hi = 0.1, 0.995
for j in range(NG + 1):
    a = max(lo, lo + (hi - lo)*(j - off)/NG); b = min(hi, lo + (hi - lo)*(j + 1 - off)/NG)
    if a >= b: continue
    rho = ball(a, b); best = {}
    for r in (0.1, 0.18, 0.25):
        try: bd = G.bounds(rho, r)
        except (AssertionError, ValueError): continue
        for c in ('1', 'i'):
            m = float(margin(rho, bd[c]).lower())
            if c not in best or m > best[c]: best[c] = m
    for c in ('1', 'i'):
        m = best.get(c, -1e9)
        if w is None or m < w[0]: w = (m, a, b, c)
res['G'] = w; w = None
lo, hi = 0.891125, 0.999999999999
U0, U1 = -math.log(1 - lo), -math.log(1 - hi)
for j in range(NLR + 1):
    ua = max(U0, U0 + (U1 - U0)*(j - off)/NLR); ub = min(U1, U0 + (U1 - U0)*(j + 1 - off)/NLR)
    if ua >= ub: continue
    a, b = 1 - math.exp(-ua), 1 - math.exp(-ub)
    rho = ball(a, b); bd = Lr.bounds(rho, 0.25)
    for c in ('1', 'i'):
        m = float(margin(rho, bd[c]).lower())
        if w is None or m < w[0]: w = (m, a, b, c)
res['LR'] = w
# tails (c0sym's tail bounds as quoted: X <= 2 log(1/rho) + 3.71 (rho < 1e-4), X <= 2 log(1/(1-rho)) + 10.82 (1-rho < 1e-12))
tl = min(float(margin(arb(r), 2*arb(1/r).log() + arb(3.71)).lower()) for r in (1e-4, 1e-6, 1e-10, 1e-30))
tr = min(float(margin(arb(1) - arb(d), 2*arb(1/d).log() + arb(10.82)).lower()) for d in (1e-12, 1e-15, 1e-30))
print('KMIN', KMIN, 'grid', NSR, NG, NLR, 'offset', off, 'min margins', res, 'tails', round(tl, 1), round(tr, 1), 'time', round(time.time() - t0))
