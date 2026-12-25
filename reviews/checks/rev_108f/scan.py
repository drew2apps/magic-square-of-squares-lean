# rev_108f: scan small m for the predicted classes (no heights). Written with Claude (an AI model).
import sys, json, itertools
sys.argv = sys.argv
from mypts import build, predict
r, s, d = int(sys.argv[1]), int(sys.argv[2]), (None if sys.argv[3] == 'None' else int(sys.argv[3]))
seen = {}
rng = range(-3, 4)
for p, q in itertools.product(rng, rng):
  for den in (1, 2, 4):
    for m1 in ([(0, 0)] if d is None else [(1, 0), (0, 1), (1, 1)]):
        m0 = (p/den if False else f'{p}/{den}', f'{q}/{den}')
        try:
            B = build(r, s, d, m0, m1)
            pr = predict(B, r, s)
        except Exception as ex:
            continue
        key = json.dumps([(pl['absval'], pl['pred']) for pl in pr['places']])
        if key not in seen:
            seen[key] = (m0, m1, pr['pred_coeff_log2_c1'], [(pl['v2Xm3p2i'], pl['v2Xb2'], pl['v2sm1'], pl['v2sp1']) for pl in pr['places']])
for k, v in seen.items(): print(k, v)
