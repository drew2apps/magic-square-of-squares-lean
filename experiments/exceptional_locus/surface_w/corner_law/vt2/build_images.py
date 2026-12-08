# Written with Claude (an AI model). Tier D. Level-2 local images (lower bounds, every tuple with an explicit
# point) at 2 and every prime l <= B, l != p, for T = (p,1,1,1): union of the F_l enumeration of smooth integral points
# (fl_img.py; units only, l = 1, 7 mod 8) and the three l-adic samplers (img_l.py; with valuations).
import sys, json
sys.path.insert(0, '.')
from sympy import primerange
from fl_img import unit_image
from img_l import full_image
from lev2 import two_sqrt_pi
p = int(sys.argv[1]); B = int(sys.argv[2]); N = int(sys.argv[3])
XY = two_sqrt_pi(p)
out = {}
for l in [2] + list(primerange(3, B + 1)):
    if l == p: continue
    img = set()
    if l % 8 in (1, 7):
        for k in unit_image(l, p, XY):
            img.add(tuple('1' if c == 1 else 'e' for c in k))
    fi, st = full_image(l, p, N, seed=l)
    img |= set(fi)
    out[l] = sorted(','.join(t) for t in img)
    print(l, l % 8, len(out[l]), ' '.join(out[l]) if len(out[l]) <= 30 else '(%d tuples)' % len(out[l]), flush=True)
json.dump(out, open(f'images_{p}_{B}.json', 'w'))
