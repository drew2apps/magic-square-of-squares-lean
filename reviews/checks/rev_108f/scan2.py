# rev_108f: scan m for predicted classes (no heights). Written with Claude (an AI model).
import sys, json, itertools
sys.path.insert(0, '.')
from mypts import build, predict
r, s, d = int(sys.argv[1]), int(sys.argv[2]), (None if sys.argv[3] == 'None' else int(sys.argv[3]))
R = int(sys.argv[4]) if len(sys.argv) > 4 else 6
seen = {}
for p, q in itertools.product(range(-R, R+1), range(0, R+1)):
  for den in (1, 2, 4, 8, 3):
    for m1 in ([(0, 0)] if d is None else [(1, 0), (0, 1), (1, 1), ('1/2', 0)]):
        m0 = (f'{p}/{den}', f'{q}/{den}')
        try:
            B = build(r, s, d, m0, m1); pr = predict(B, r, s)
        except Exception as ex:
            continue
        key = json.dumps([(pl['absval'], pl['pred']) for pl in pr['places']])
        h = abs(p) + abs(q) + den
        if key not in seen or h < seen[key][0]:
            seen[key] = (h, m0, m1, pr['pred_coeff_log2_c1'], [(pl['v2Xm3p2i'], pl['v2Xb2'], pl['v2Xp1'], pl['v2sm1'], pl['v2sp1']) for pl in pr['places']])
for k, v in sorted(seen.items()): print(k, v[1:])
