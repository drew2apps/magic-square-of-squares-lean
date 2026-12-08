# Written with Claude (an AI model). Tier D. Exploratory: level-3 classes at p on the level-2 twist U = (1,1,1,1)
# (global u_k all squares) of V_T, T = (p,1,1,1), for p = 1 mod 16 with (2/p)_8 = +1 (so U is allowed at p by L2').
# With c_k = 2 + x + y (or c(eta') for a), u_k = 2 + sqrt(c_k), and u_k a square: v_k = 2 + sqrt(u_k) = c(nu_k),
# nu_k^2 = mu_k. Records (v_a, v_b, v_d, v_e) in Q_p*/squares over split-model points (eight line sums checked),
# including every sign variant of each pair and both signs of sqrt(c_k) (u_k -> 2 - w also a point of the twist).
import sys, random
sys.path.insert(0, '.'); sys.path.insert(0, '../corner')
import cypari2
from odd_point import build
from lev2 import magic_ok, two_sqrt_pi, cls
pari = cypari2.Pari()
def mul(x, y):
    v = (('p' in x) + ('p' in y)) % 2; e = (('e' in x) + ('e' in y)) % 2
    return ('p' if v else '') + ('e' if e else '') or '1'
for p in [int(x) for x in sys.argv[1].split(',')]:
    X, Y = two_sqrt_pi(p); random.seed(p)
    img = {}; npts = 0
    for _ in range(int(sys.argv[2])):
        va = random.choice([-1, 1, 3, -3]); vb = random.choice([-8, -4, 4, 8])
        if abs(vb) <= abs(va): continue
        O = pari(f"O({p}^80)")
        a1 = pari(p)**va * (random.randint(1, p**8) + O)**2 * random.choice([1, int(pari.znprimroot(p).lift())])
        b1 = pari(p)**vb * (random.randint(1, p**8) + O)**4 * random.choice([1, int(pari.znprimroot(p).lift())**2])
        z = build(p, a1, b1)
        if z is None or not magic_ok(z, p, 80): continue
        z1, z2, z3, z4, z5, z6, z7, z8, z9 = z
        per = []
        for k, (x, y) in enumerate([(z2, z8), (z4, z6), (z9, z1), (z7, z3)]):
            opts = set()
            for xx, yy in ((x, y), (-x, y)):
                c = 2 + xx + yy
                if c == 0 or not pari.issquare(c / (p if k == 0 else 1)): continue
                if k == 0:
                    Re, Im = (xx + yy)/2, (yy - xx)/2
                    c = 2 + 2*(Re*(X*X - Y*Y) + 2*Im*X*Y)/p
                w = pari.sqrt(c)
                for ww in (w, -w):
                    u = 2 + ww
                    if u == 0 or not pari.issquare(u): continue
                    s = pari.sqrt(u)
                    v = 2 + s
                    if v == 0 or int(pari.valuation(v, p)) > 60: v = 2 - s
                    opts.add(cls(v, p))
            if not opts: break
            per.append(sorted(opts))
        if len(per) < 4: continue
        npts += 1
        for a in per[0]:
            for b in per[1]:
                for d in per[2]:
                    for e in per[3]: img[(a, b, d, e)] = img.get((a, b, d, e), 0) + 1
    o16 = 1 if pow(2, (p-1)//16, p) == 1 else -1
    print(f'p={p} p%32={p%32} (2/p)_8={1 if pow(2,(p-1)//8,p)==1 else -1} (2/p)_16={o16}: points on the level-2 twist U=(1,1,1,1): {npts}; level-3 tuples {len(img)};'
          f' v_d v_b: {sorted(set(mul(t[2], t[1]) for t in img))} v_e v_b: {sorted(set(mul(t[3], t[1]) for t in img))} v_d v_e: {sorted(set(mul(t[2], t[3]) for t in img))}', flush=True)
