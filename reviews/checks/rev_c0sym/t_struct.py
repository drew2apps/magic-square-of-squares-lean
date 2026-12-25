# Written with Claude (an AI model). Structural tests of Lemmas N, R_r(d,e), S0, T with the reviewer's evaluator.
import sys, math, cmath, random
sys.path.insert(0, '.')
import ev
from flint import acb, arb
f = lambda x: float(x.real.mid()) if isinstance(x, acb) else float(x.mid())
L2 = math.log(2)
V = ev.VARPI
lz = lambda u: f(ev.lam(u)) + 2*L2          # c0sym normalisation (z = -u/2)
print('lambda_z(T0), (T+), (T-) =', lz(V), lz((1+1j)*V/2), lz((1-1j)*V/2), ' log2, 1.5log2 =', L2, 1.5*L2)
# min of lambda_z on a grid of the fundamental domain
W1 = complex(ev.W1.real.mid()) + 1j*complex(ev.W1.imag.mid())
mn = 1e9; arg = None
for i in range(41):
    for j in range(41):
        a, b = i/40, j/40
        if (a, b) in ((0, 0),): continue
        u = (a + 1j*b)*W1
        if abs(u) < 1e-9 or abs(u - W1) < 1e-9: continue
        try: val = lz(u)
        except Exception: continue
        if val < mn: mn, arg = val, (a, b)
print('min lambda_z on 41x41 grid:', mn, 'at', arg)
# W via the lambda formula (derived independently): W(X(P)) = (1/2)[lam_u(P-T+) + lam_u(P-T-)] - (1/2) lam_u(T0)
def Wfun(X):
    X = acb(X)
    u, _ = ev.u0(X)
    return 0.5*(f(ev.lam(u - (1+1j)*ev.VARPI/2)) + f(ev.lam(u - (1-1j)*ev.VARPI/2))) - 0.5*f(ev.lam(ev.VARPI))
print('W(0) =', Wfun(1e-30), '  W(1/X) - W(X) + log|X| at X=0.3+0.4i:', Wfun(1/(0.3+0.4j)) - Wfun(0.3+0.4j) + math.log(0.5))
# sup (log+|X| - W(X)) on a grid
K = -1e9
for rr in [0.01*k for k in range(1, 101)]:
    for th in [2*math.pi*k/64 for k in range(64)]:
        X = rr*cmath.exp(1j*th)
        K = max(K, -Wfun(X))
print('K_W (grid on |X|<=1) =', K)
random.seed(7)
worstS = 0; worstJ = 0; worstD = 0
for rho in (0.02, 0.3, 0.75, 0.97):
    R = ev.Rho(rho)
    s0 = {c: f(R.sigma(1e-12, c)) for c in (1, 1j)}
    for k in range(6):
        t = complex(random.uniform(-2.5, 2.5), random.uniform(-2.5, 2.5))
        for c in (1, 1j):
            sg = [f(R.sigma(t, c, e1, e2)) for e1 in (1, -1) for e2 in (1, -1)]
            pred = s0[c] + 4*(Wfun(math.sqrt(rho)*t) + Wfun(t/math.sqrt(rho)) - 2*max(0, math.log(abs(t))))
            worstS = max(worstS, max(abs(x - pred) for x in sg))
            # j-symmetry: f(t;e1,e2) - 4log|t| ... f_1 := F - 4 log+|t|; f_1(1/conj t; e2, e1) = f_1(t; e1, e2)
            for e1 in (1, -1):
                for e2 in (1, -1):
                    a = f(R.F(t, c, e1, e2)) - 4*max(0, math.log(abs(t)))
                    tj = 1/t.conjugate()
                    b = f(R.F(tj, c, e2, e1)) - 4*max(0, math.log(abs(tj)))
                    worstJ = max(worstJ, abs(a - b))
                    # g = f - f o tau1  (tau1 = flip e2)
                    g = f(R.g(t, c, e1, e2))
                    d = (f(R.F(t, c, e1, e2)) - f(R.F(t, c, e1, -e2)))
                    worstD = max(worstD, abs(g - d))
print('Lemma S0 formula: max dev', worstS, '; j-symmetry: max dev', worstJ, '; g = f - f o tau1: max dev', worstD)
# Lemma N: boundedness of f near supp Q1*(O) + Qtau3*(O), and N_c's zeros
for rho in (0.3, 0.9):
    R = ev.Rho(rho)
    for c, ts in ((1, (1, -1)), (1j, (1, -1, 1j, -1j))):
        mx = 0
        for t0 in ts:
            for eps in (1e-4, 1e-7, 1e-10):
                for e1 in (1, -1):
                    for e2 in (1, -1):
                        t = t0*(1 + eps*(0.6 + 0.8j))
                        mx = max(mx, abs(f(R.F(t, c, e1, e2))))
        print(f'rho={rho} c={c}: max |F| near the points over the support (eps down to 1e-10) = {mx:.4f}')
