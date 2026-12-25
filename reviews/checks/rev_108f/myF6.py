# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); a program of the review rev_108f. INT094 added this line and made the machine paths relative; nothing else changed.
# rev_108f: re-check of Proposition F6 on an own subdivision (c0sym's bound functions imported read-only).
# Threshold (re-derived): 8 C0^f(c) <= X_c(rho_f) + NA_c + B2, NA_c <= 2L, C0* <= sqrt2 max_c C0(c), h(G_f) >= L/2 - log 2;
# C0* < T h  <=  (sqrt2/8)(X + 2L + B2) < T (L/2 - log 2)  <=>  X + B2 < (2 sqrt2 T - 2) L - 4 sqrt2 T log 2.
# B2 = L + log 2 + 341 (P2's allowance incl. the 341 margin claimed) is tested directly: margin must stay > 0.
# Written with Claude (an AI model), reviewer rev_108f, 23 Dec 2026.
import sys, math, random
sys.path.insert(0, '../../../experiments/exceptional_locus/surface_w/degenerate_sym')
from flint import arb
import smallrho as S, largerho as Lr, general as G
LOG2 = arb(2).log()
def thr(rho, T, extra):
    rho = arb(rho)
    cf = ((1 + rho*rho)/(2*rho*rho)).max(18*(1 + rho*rho)/((1 - rho)**2)).max(arb(25))
    L = cf.log(); k = 2*arb(T)*arb(2).sqrt()
    return (k - 2)*L - 2*k*LOG2 - (L + LOG2 + extra)
def ball(a, b): return arb((a + b)/2, (b - a)/2*(1 + 1e-9))
T = arb(145)/2; EXTRA = int(sys.argv[1]) if len(sys.argv) > 1 else 0
random.seed(7)
worst = {}
def upd(key, m, a, b):
    if key not in worst or m < worst[key][0]: worst[key] = (m, a, b)
# SR: 517 log-spaced balls on [1e-4, 0.1] with jittered breakpoints
n = 517; pts = sorted(set([1e-4, 0.1] + [1e-4*(1000)**((j + 0.5*random.random())/n) for j in range(1, n)]))
for a, b in zip(pts[:-1], pts[1:]):
    bd = S.bounds(ball(a, b))
    for c in ('1', 'i'): upd('SR', float((thr(ball(a, b), T, EXTRA) - bd[c]['Bball']).lower()), a, b)
# G: 389 balls on [0.1, 0.995], radii r in (0.12, 0.2, 0.25) (own choice)
n = 389; pts = [0.1 + 0.895*j/n for j in range(n + 1)]
for a, b in zip(pts[:-1], pts[1:]):
    best = {}
    for r in (0.12, 0.2, 0.25):
        try: bd = G.bounds(ball(a, b), r)
        except (AssertionError, ValueError): continue
        for c in ('1', 'i'):
            m = float((thr(ball(a, b), T, EXTRA) - bd[c]).lower())
            best[c] = max(best.get(c, -1e9), m)
    for c in ('1', 'i'): upd('G', best.get(c, -1e9), a, b)
# LR: 733 balls uniform in log(1/(1 - rho)) on [0.9, 1 - 1e-12], r = 0.25 and 0.2
lo, hi = 0.9, 1 - 1e-12; n = 733
u = [-math.log(1 - lo) + (-math.log(1 - hi) + math.log(1 - lo))*j/n for j in range(n + 1)]
pts = [1 - math.exp(-x) for x in u]
for a, b in zip(pts[:-1], pts[1:]):
    best = {}
    for r in (0.25, 0.2):
        try: bd = Lr.bounds(ball(a, b), r)
        except (AssertionError, ValueError): continue
        for c in ('1', 'i'):
            best[c] = max(best.get(c, -1e9), float((thr(ball(a, b), T, EXTRA) - bd[c]).lower()))
    for c in ('1', 'i'): upd('LR', best.get(c, -1e9), a, b)
print('EXTRA =', EXTRA, {k: (round(v[0], 2), v[1], v[2]) for k, v in worst.items()})
# tails (c0sym's tail statements): rho < 1e-4: X <= 2 log(1/rho) + 3.71; 1 - rho < 1e-12: X <= 2 log(1/(1 - rho)) + 10.82
for rho in (1e-4, 1e-8, 1e-30, 1e-150):
    L = max(math.log((1 + rho*rho)/(2*rho*rho)), math.log(25)); k = 2*72.5*math.sqrt(2)
    print('SR tail rho=%g margin %.1f' % (rho, (k - 2)*L - 2*k*math.log(2) - (L + math.log(2) + EXTRA) - (2*math.log(1/rho) + 3.71)))
for e in (1e-12, 1e-30, 1e-150):
    L = math.log(18*2/(e*e)); k = 2*72.5*math.sqrt(2)
    print('LR tail eps=%g margin %.1f' % (e, (k - 2)*L - 2*k*math.log(2) - (L + math.log(2) + EXTRA) - (2*math.log(1/e) + 10.82)))
