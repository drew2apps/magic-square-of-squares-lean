# Written with Claude (an AI model). Tier D. Certified enclosure of g_oo^(c) at t = 0 and t = oo (boxes of half-side
# 3e-20 containing p = 0 in charts T and S), compared with the sampled formula 2 log((s1+s2)/|s1-s2|) for c = i.
# Gives a certified LOWER bound for the sup, to set against the certified upper bound of the batch.
import sys, math, json
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
from cert import Fib
taus = [tuple(map(int, a.split(','))) for a in open('../heights/taus.txt').read().split()]
which = sys.argv[1:] or ['2,1', '12,5']
out = {}
for a in which:
    r, s = map(int, a.split(','))
    F = Fib(r, s)
    s1, s2 = F.s1, F.s2
    pred = 2*math.log((s1 + s2)/abs(s1 - s2))
    row = {}
    for base in ('T', 'S'):
        v = F.eval_cf((base, None), complex(2e-20, 1e-20), 3e-20)
        row[base] = {c: (float(x.mid()), float(x.rad())) for c, x in v.items()}
    out[f'{r}+{s}i'] = dict(pred_i=pred, vals=row)
    print(f'{r}+{s}i: g at t=0: c=1 {row["T"]["1"][0]:+.10f}, c=i {row["T"]["i"][0]:+.10f} (+- {row["T"]["i"][1]:.1e}); '
          f'at t=oo: c=1 {row["S"]["1"][0]:+.10f}, c=i {row["S"]["i"][0]:+.10f}; 2log((s1+s2)/|s1-s2|) = {pred:.10f}', flush=True)
json.dump(out, open('t0_check.json', 'w'), indent=1)
