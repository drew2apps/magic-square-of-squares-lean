# rev_108f: targeted scan over Q(i, sqrt2) near m = 2ab (fractional 2-adic valuations). Written with Claude (an AI model).
import sys, json, itertools
sys.path.insert(0, '.')
from mypts import build, predict
r, s = int(sys.argv[1]), int(sys.argv[2]); a = (r*r - s*s) + 2*r*s; b = (r*r - s*s) - 2*r*s
seen = {}
for p0, q0 in itertools.product(range(2*a*b - 3, 2*a*b + 4), range(-2, 3)):
    for m1 in [('1/2', '1/2'), ('1/2', '-1/2'), ('1/2', '3/2'), ('3/2', '1/2'), ('1/4', '1/4'), (1, 0), (0, 1)]:
        try:
            B = build(r, s, 2, (str(p0), str(q0)), m1); pr = predict(B, r, s)
        except Exception: continue
        key = json.dumps([(pl['absval'], pl['pred']) for pl in pr['places']])
        if key not in seen: seen[key] = ((p0, q0), m1, pr['pred_coeff_log2_c1'], [(pl['v2Xm3p2i'], pl['v2Xb2'], pl['v2Xp1'], pl['v2sm1'], pl['v2sp1']) for pl in pr['places']])
for k, v in sorted(seen.items()): print(k, v)
