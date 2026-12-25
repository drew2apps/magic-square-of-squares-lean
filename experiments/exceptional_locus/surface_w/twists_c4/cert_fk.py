# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# Archimedean threshold comparison for Theorem 108-f, in ball arithmetic, with c0sym's closed-form bounds (Lemmas SR, G,
# LR; modules imported read-only from next/c0sym/v2) evaluated at rho = rho_f = |b|/a, and the f-side threshold:
#   C0*_f < T h(G_f)  follows from  X + B2 < (2T sqrt2 - 2) L - 4T sqrt2 log 2   (h(G_f) >= L/2 - log 2, Chan (2.1)),
#   L = log c_h >= log c_f(rho),  c_f(rho) = max((1+rho^2)/(2 rho^2), 18 (1+rho^2)/(1-rho)^2, 25),
# with the p = 2 allowance either B2 = L + log 2 (the conjectured sup (2 v_2(rs) + 3) log 2 <= L + log 2) or B2 = 0.
# Written with Claude (an AI model), agent B1, 23 Dec 2026. Tier D.
# C4K modification (Theorem 108-f^k on W_k): L = log(k N^2) >= log c_f^k(rho), c_f^k = max((1+rho^2)/(2rho^2),
# 2(1+rho^2)/(1-rho)^2, KMIN) (|b| >= 1, min(|s1|,|s2|) >= 1, kN^2 >= k >= KMIN); p = 2 allowance B2 = L + 2 log 2
# (P2 transferred: (2 + 2 v_2(s2)) log 2 <= log(4 s2^2) < L + 2 log 2).
import sys, math; sys.dont_write_bytecode = True
sys.path.insert(0, '../degenerate_sym')
from flint import arb
import smallrho as S, largerho as Lr, general as G
LOG2 = arb(2).log()
KMIN = int(sys.argv[1]) if len(sys.argv) > 1 else 17
def thr_f(rho, T, p2):
    rho = arb(rho)
    cf = ((1 + rho*rho)/(2*rho*rho)).max(2*(1 + rho*rho)/((1 - rho)**2)).max(arb(KMIN))
    L = cf.log(); k = 2*arb(T)*arb(2).sqrt()
    t = (k - 2)*L - 2*k*LOG2
    if p2: t = t - L - 2*LOG2
    return t
def sweep(T, p2):
    res = {}
    worst = None
    for j in range(400):          # SR on [1e-4, 0.1], log-spaced (as c0sym)
        lo, hi = 1e-4, 0.1
        a = lo*(hi/lo)**(j/400); b = lo*(hi/lo)**((j + 1)/400)
        rho = arb((a + b)/2, (b - a)/2*(1 + 1e-9)); bd = S.bounds(rho)
        for c in ('1', 'i'):
            m = float((thr_f(rho, T, p2) - bd[c]['Bball']).lower())
            if worst is None or m < worst[0]: worst = (m, a, b, c)
    res['SR'] = worst; worst = None
    for j in range(300):          # G on [0.1, 0.995]
        lo, hi = 0.1, 0.995
        a, b = lo + (hi - lo)*j/300, lo + (hi - lo)*(j + 1)/300
        rho = arb((a + b)/2, (b - a)/2*(1 + 1e-9)); best = {}
        for r in (0.1, 0.18, 0.25):
            try: bd = G.bounds(rho, r)
            except (AssertionError, ValueError): continue
            for c in ('1', 'i'):
                m = float((thr_f(rho, T, p2) - bd[c]).lower())
                if c not in best or m > best[c]: best[c] = m
        for c in ('1', 'i'):
            m = best.get(c, -1e9)
            if worst is None or m < worst[0]: worst = (m, a, b, c)
    res['G'] = worst; worst = None
    lo, hi = 0.891125, 0.999999999999
    for j in range(600):          # LR, uniform in -log(1 - rho)
        ua = -math.log(1 - lo) + (-math.log(1 - hi) + math.log(1 - lo))*j/600
        ub = -math.log(1 - lo) + (-math.log(1 - hi) + math.log(1 - lo))*(j + 1)/600
        a, b = 1 - math.exp(-ua), 1 - math.exp(-ub)
        rho = arb((a + b)/2, (b - a)/2*(1 + 1e-9)); bd = Lr.bounds(rho, 0.25)
        for c in ('1', 'i'):
            m = float((thr_f(rho, T, p2) - bd[c]).lower())
            if worst is None or m < worst[0]: worst = (m, a, b, c)
    res['LR'] = worst
    return res
if __name__ == '__main__':
    Tlist = [arb(x) for x in sys.argv[2:]] if len(sys.argv) > 2 else [arb(145)/2]
    for T in Tlist:
        for p2 in (True,):
            print('KMIN', KMIN, 'T =', float(T), 'p2 allowance L + 2 log 2' if p2 else 'p2 allowance 0', sweep(T, p2), flush=True)
