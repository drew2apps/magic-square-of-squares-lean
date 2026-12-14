# Written with Claude (an AI model). Targeted probe of g_oo near the special points of Y(C): the 16 branch points
# (t^4 = s1^2/s2^2 and t^4 = s2^2/s1^2), the degenerate t^4 = 1, t -> 0 and t -> oo, plus 400 random starts of
# Nelder-Mead over all four sheets; reports the largest |g_oo| found vs the claimed sups.
import sys, math, random, cmath
sys.argv = sys.argv[:1] + sys.argv[1:]
exec(open('r_ginf.py').read().split("if __name__ == '__main__':")[0])
r, s = int(sys.argv[1]), int(sys.argv[2]); NS = int(sys.argv[3]) if len(sys.argv) > 3 else 200
info = setup(r, s); random.seed(7*r + s)
s1, s2 = info['s1'], info['s2']
special = []
for k in range(4):
    z = cmath.exp(1j*math.pi*k/2)
    special += [z*math.sqrt(s1/s2), z*math.sqrt(s2/s1), z]
for c in (1, 'I'):
    claim = abs(4*info['hG'] - 2*math.log(info['ch'])) if c == 1 else 2*math.log((s1+s2)/abs(s1-s2))
    best = (0, None)
    for z0 in special:
        for d in (1e-2, 1e-4, 1e-7):
            for k in range(6):
                t = z0*(1 + d*cmath.exp(2j*math.pi*k/6))
                for e1 in (1,-1):
                    for e2 in (1,-1):
                        try: v = abs(g(t, e1, e2, c, 1))
                        except Exception: continue
                        if v > best[0]: best = (v, (t, e1, e2))
    for lr in (-6, -4, 4, 6):
        for k in range(8):
            t = 10**lr*cmath.exp(2j*math.pi*(k+0.3)/8)
            for e1 in (1,-1):
                for e2 in (1,-1):
                    v = abs(g(t, e1, e2, c, 1))
                    if v > best[0]: best = (v, (t, e1, e2))
    # random multistart
    for j in range(NS):
        e1, e2 = random.choice((1,-1)), random.choice((1,-1))
        x0 = (random.uniform(-2.5, 2.5), random.uniform(0, 2*math.pi))
        def f(p, e1=e1, e2=e2):
            t = 10**p[0]*complex(math.cos(p[1]), math.sin(p[1]))
            try: return abs(g(t, e1, e2, c, 1))
            except Exception: return -1
        p, val = nm_max(f, x0, steps=60, scale=0.2)
        if val > best[0]: best = (val, (10**p[0]*complex(math.cos(p[1]), math.sin(p[1])), e1, e2))
    print(f'{r}+{s}i c={c}: largest |g_oo| found {best[0]:.6f} at t={best[1][0]:.4g} sheets {best[1][1:]} ; claimed sup {claim:.6f} ; excess {best[0]-claim:.2e}', flush=True)
