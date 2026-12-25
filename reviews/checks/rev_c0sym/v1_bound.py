# Written with Claude (an AI model). V1: sampled sup |g| over Y(C) versus the reduced bound (R) with true ingredients
# (K_W = 0) and versus c0sym's certified bounds; also the maximum principle for f_r (plane max vs circle max).
import sys, math, cmath, json
sys.path.insert(0, '.')
import ev
from flint import ctx, acb
ctx.prec = 64
f = lambda x: float(x.real.mid())
def gval(R, t, c, e1, e2):
    try: return f(R.g(t, c, e1, e2))
    except Exception: return float('nan')
def Fval(R, t, c, e1, e2):
    try: return f(R.F(t, c, e1, e2))
    except Exception: return float('nan')
def phi(r, t):
    a = abs(t); return 2*math.log(max(r, a)) + 2*math.log(max(1/r, a))
SH = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
rhos = [float(x) for x in sys.argv[1].split(',')]
rs = [1.0, 0.5, 0.25, 0.18, 0.1]
out = []
for rho in rhos:
    R = ev.Rho(rho)
    rec = {'rho': rho}
    for c in (1, 1j):
        cn = '1' if c == 1 else 'i'
        # sampled sup |g| on |t| <= 1 (j-symmetry gives |t| >= 1); dense polar grid incl. small |t|
        best = 0; arg = None
        for m in range(-60, 1):
            a = 10**(m/20)            # |t| from 1e-3 to 1
            for k in range(96):
                t = a*cmath.exp(2j*math.pi*(k + 0.37)/96)
                for e1, e2 in SH:
                    v = abs(gval(R, t, c, e1, e2))
                    if v == v and v > best: best, arg = v, (t, e1, e2)
        # local refinement (coordinate search in log|t|, arg t)
        t, e1, e2 = arg; la, th = math.log(abs(t)), cmath.phase(t); h = 0.05
        while h > 1e-7:
            imp = False
            for dla, dth in ((h, 0), (-h, 0), (0, h), (0, -h)):
                tt = math.exp(min(0.0, la + dla))*cmath.exp(1j*(th + dth))
                v = abs(gval(R, tt, c, e1, e2))
                if v == v and v > best: best, la, th, imp = v, min(0.0, la + dla), th + dth, True
            if not imp: h /= 2
        rec['sup_' + cn] = best
        rec['argmax_' + cn] = [math.exp(la), th]
        # (R) with true ingredients: B(r) = 2 max_{|t|=r} F - sigma(0) + 4 log(1/r)   (K_W := 0, its numerical value)
        s0 = f(R.sigma(1e-14, c))
        for r in rs:
            mx = -1e9
            for k in range(720):
                t = r*cmath.exp(2j*math.pi*(k + 0.5)/720)
                for e1, e2 in ((1, 1), (1, -1)):
                    v = Fval(R, t, c, e1, e2)
                    if v == v: mx = max(mx, v)
            rec[f'B_{cn}_r{r}'] = 2*mx - s0 + 4*math.log(1/r)
            rec[f'circmax_{cn}_r{r}'] = mx
        # maximum principle for f_r, r = 0.25: plane max of F - phi_r (|t| <= 1, all sheets) <= circle max
        r = 0.25; pm = -1e9
        for m in range(-60, 1):
            a = 10**(m/20)
            for k in range(48):
                t = a*cmath.exp(2j*math.pi*(k + 0.11)/48)
                for e1, e2 in SH:
                    v = Fval(R, t, c, e1, e2)
                    if v == v: pm = max(pm, v - phi(r, t))
        rec['planemax_minus_circmax_' + cn] = pm - rec[f'circmax_{cn}_r0.25']
    out.append(rec)
    print(json.dumps({k: (round(v, 4) if isinstance(v, float) else v) for k, v in rec.items() if not k.startswith('circ')}), flush=True)
