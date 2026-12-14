# Written with Claude (an AI model). Tier D. For primes l = 7 mod 8 (all points of V(Q_l) integral, units only), the
# unit level-2 image on V^(T) from smooth F_l-points (fl_img.unit_image; lower bound), and the F_2-linear relations
# among (u_a, u_b, u_d, u_e) that every found tuple satisfies.
import sys
sys.path.insert(0, '.')
from fl_img import unit_image
from lev2 import two_sqrt_pi
from sympy import primerange, legendre_symbol as Lg
p = int(sys.argv[1]); lo = int(sys.argv[2]); hi = int(sys.argv[3]); res = sys.argv[4] if len(sys.argv) > 4 else '7'
XY = two_sqrt_pi(p)
names = ['a', 'b', 'd', 'e']
for l in primerange(lo, hi + 1):
    if l == p: continue
    if res == '7' and l % 8 != 7: continue
    if res == '1' and l % 8 != 1: continue
    img = unit_image(l, p, XY)
    tups = [tuple(0 if c == 1 else 1 for c in k) for k in img]
    rels = []
    for m in range(1, 16):
        vals = set(sum(t[i] for i in range(4) if m >> i & 1) % 2 for t in tups)
        if len(vals) == 1:
            rels.append('u_' + 'u_'.join(names[i] for i in range(4) if m >> i & 1) + ('=e' if vals.pop() else '=1'))
    print(f'l={l} l%16={l%16} (p/l)={Lg(p % l, l)} (2+sqrt2 square: {l % 16 in (1, 15)}) tuples={len(tups)} relations: {rels}', flush=True)
