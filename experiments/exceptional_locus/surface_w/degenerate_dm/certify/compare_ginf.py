# Written with Claude (an AI model). Tier D. Consistency check: certified evaluator (cert.py) vs the heights
# helper's PARI evaluator (heights/ginf.py) at sample points: |g| must agree (sheets may differ by the deck group).
import sys, random
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
from cert import Fib as CF, acb
sys.path.insert(0, '../heights')
import ginf
for (r, s) in [(2, 1), (12, 5), (5, 4)]:
    A = CF(r, s); G = ginf.Fib(r, s)
    rnd = random.Random(5)
    worst = 0
    for k in range(12):
        t = complex(rnd.uniform(-1.2, 1.2), rnd.uniform(-1.2, 1.2))
        base = 'T' if abs(t) <= 1 else 'S'
        p = t if base == 'T' else 1/t
        ours = A.eval_box((base, None), p, 1e-40)
        tp = ginf.P(repr(t.real)) + ginf.I*ginf.P(repr(t.imag))
        for c in ['1', 'i']:
            vals = [G.g(tp, e1, e2, c, 1) for e1 in [1, -1] for e2 in [1, -1]]
            mine = float(ours[c].mid())
            d = min(abs(abs(mine) - abs(v)) for v in vals)
            worst = max(worst, d)
    print(f'{r}+{s}i: max | |g_cert| - |g_ginf| | over 12 points x 2 c = {worst:.2e}', flush=True)
