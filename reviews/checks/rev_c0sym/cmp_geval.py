# Written with Claude (an AI model). Compare own evaluator with c0sym's geval (run only for comparison).
import sys, random
sys.path.insert(0, '.')
import ev
sys.path.insert(0, '<workspace>/next/c0sym')
import geval
random.seed(1)
worst = 0
for rho in (0.75, 0.03, 0.5, 0.95, 8/15):
    R1 = ev.Rho(rho); R2 = geval.Rho(rho)
    for k in range(12):
        t = complex(random.uniform(-3, 3), random.uniform(-3, 3))
        for c in (1, 1j):
            for e1 in (1, -1):
                for e2 in (1, -1):
                    a = float(R1.g(t, c, e1, e2).real.mid())
                    b = R2.g(t, c, e1, e2)
                    worst = max(worst, abs(abs(a) - abs(b)))
                    if abs(a - b) > 1e-8 and abs(a + b) > 1e-8:
                        print('mismatch', rho, t, c, e1, e2, a, b)
print('max ||g_own| - |g_c0sym|| =', worst)
