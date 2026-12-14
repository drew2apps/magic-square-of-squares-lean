# Written with Claude (an AI model). Reviewer A. Dense sampling of |g_oo^(c)| with MY evaluator over t in P^1(C) at
# several rho in an interval, plus Nelder-Mead refinement; compare with the certified interval bounds (falsification test).
import sys, math, cmath, json, random
sys.path.insert(0, '.')
from my_ginf import G
lo, hi, nr = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
NR, NA = int(sys.argv[4]) if len(sys.argv) > 4 else 30, int(sys.argv[5]) if len(sys.argv) > 5 else 60
out = {'1': (0, None), 'i': (0, None)}
for k in range(nr):
    rho = lo + (hi - lo)*k/max(nr - 1, 1)
    g = G(rho)
    pts = []
    for i in range(1, NR + 1):
        rad = (i/NR)**1.5
        for j in range(NA):
            a = 2*math.pi*(j + 0.37)/NA
            pts.append(rad*cmath.exp(1j*a))
    vals = []
    for p in pts:
        for t in (p, 1/p):
            if abs(t) < 1e-9: continue
            try: v = g.g(t)
            except Exception: continue
            vals.append((t, v))
    for c in ('1', 'i'):
        best = sorted(vals, key=lambda tv: -abs(tv[1][c]))[:3]
        for t0, v0 in best:
            # local refinement (crude pattern search in t)
            t = t0; f = abs(v0[c]); step = 0.05*max(abs(t), 0.05)
            while step > 1e-6:
                moved = False
                for d in (step, -step, 1j*step, -1j*step):
                    try: fv = abs(g.g(t + d)[c])
                    except Exception: continue
                    if fv > f: f, t, moved = fv, t + d, True; break
                if not moved: step /= 2
            if f > out[c][0]: out[c] = (f, (rho, complex(t)))
    print('rho', rho, 'running max', {c: round(out[c][0], 6) for c in out}, flush=True)
print('FINAL', lo, hi, {c: (out[c][0], str(out[c][1])) for c in out}, ' 2log((1+hi)/(1-hi)) =', 2*math.log((1 + hi)/(1 - hi)))
