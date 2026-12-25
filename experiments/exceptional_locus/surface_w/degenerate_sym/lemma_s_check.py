# Written with Claude (an AI model). Tier D. Checks of Lemma S0 (s is a function of t given by the universal W) and K_W.
import sys, math, cmath, random
sys.path.insert(0, '.')
from geval import Rho, lam, zB, pari, E, OM
zTp = complex(pari.ellpointtoz(E, [pari('2*I'), 0])); zTm = complex(pari.ellpointtoz(E, [pari('-2*I'), 0]))
LT = lam(zTp) + lam(zTm)


def W(X):
    """W(X) = int log|X - X(P)| dmu(P), via W(X(P)) = (1/2)[lam(P - T+) + lam(P - T-) - lam(T+) - lam(T-)]."""
    if X == 0: return 0.0
    V = cmath.sqrt(1 - X**4)
    z = zB(X, V)
    return 0.5*(lam(z - zTp) + lam(z - zTm) - LT)


random.seed(2)
# (i) s(t) - s(0) = 4[W(sqrt(rho) t) + W(t/sqrt(rho)) - 2 log+|t|]
worst = 0
for rho in (0.75, 0.3, 0.06, 0.95):
    R = Rho(rho)
    for c in (1, 1j):
        s0 = R.fs(1e-5, c)[2]
        for k in range(10):
            t = cmath.rect(math.exp(random.uniform(-3, 3)), random.uniform(0, 2*math.pi))
            for sh in (1, -1):
                s = R.fs(t, c, 1, sh)[2]
                pred = s0 + 4*(W(math.sqrt(rho)*t) + W(t/math.sqrt(rho)) - 2*math.log(max(1, abs(t))))
                worst = max(worst, abs(s - pred))
print('Lemma S0 check: max |s - prediction| =', worst, '(t0 = 1e-5 for s(0): expect ~1e-9)')
# (ii) K_W = sup (log+|X| - W(X)) over a polar grid; also inf
best = -1e9; arg = None; lo = 1e9
for i in range(-80, 81):
    r = math.exp(i*0.05)
    for k in range(64):
        X = r*cmath.exp(1j*2*math.pi*(k + 0.5)/64)
        if abs(X**4 - 1) < 1e-6: continue
        d = math.log(max(1, abs(X))) - W(X)
        if d > best: best, arg = d, X
        lo = min(lo, d)
print('K_W ~ sup(log+|X| - W) = %.6f at X = %s ; inf = %.6f' % (best, arg, lo))
for X in (1.0, 1j, cmath.exp(1j*math.pi/4), 2.0, 0.5, 10.0, 100.0):
    print('  X=%s  W=%.6f  log+|X|-W=%.6f' % (X, W(X), math.log(max(1, abs(X))) - W(X)))
