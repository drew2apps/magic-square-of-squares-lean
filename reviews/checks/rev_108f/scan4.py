# rev_108f: m = 2ab + 2^j (zeta8^k - 1) u over Q(i, sqrt2). Written with Claude (an AI model).
import sys, json, itertools
sys.path.insert(0, '.')
from mypts import build, predict
from fractions import Fraction as Fr
r, s = int(sys.argv[1]), int(sys.argv[2]); a = (r*r - s*s) + 2*r*s; b = (r*r - s*s) - 2*r*s
seen = {}
# zeta8 = (1+i)/2 sqrt2 ; zeta8^3 = (-1+i)/2 sqrt2 ; zeta8^2 = i
for j in range(-2, 6):
    for (z0, z1) in [((-1, 0), ('1/2', '1/2')), ((-1, 0), ('-1/2', '1/2')), ((-1, 1), ('1/2', '1/2')), ((1, 0), ('1/2', '1/2')), ((0, 1), ('1/2', '-1/2'))]:
        for u in (1, 3, -1):
            sc = Fr(2)**j*u
            m0 = (str(2*a*b + sc*z0[0]), str(sc*z0[1])); m1 = (str(sc*Fr(z1[0])), str(sc*Fr(z1[1])))
            try:
                B = build(r, s, 2, m0, m1); pr = predict(B, r, s)
            except Exception as ex: continue
            key = json.dumps([(pl['absval'], pl['pred']) for pl in pr['places']])
            if key not in seen: seen[key] = (m0, m1, pr['pred_coeff_log2_c1'], [(pl['v2Xm3p2i'], pl['v2Xb2'], pl['v2Xp1'], pl['v2sm1'], pl['v2sp1']) for pl in pr['places']])
for k, v in sorted(seen.items()): print(k, v)
