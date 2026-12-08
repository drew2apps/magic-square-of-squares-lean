# Written with Claude (an AI model). Tier D. Distribution of unit level-2 tuples on smooth F_l-points of V^(T)
# (random (s_d, s_e)), for primes l = +-1 mod 8 in a range: how many of the 16 unit tuples occur, and their counts.
import sys, random
sys.path.insert(0, '.')
from lev2 import two_sqrt_pi
from sympy import primerange, legendre_symbol as Lg
p = int(sys.argv[1]); lo = int(sys.argv[2]); hi = int(sys.argv[3]); NS = int(sys.argv[4]); res16 = [int(x) for x in sys.argv[5].split(',')]
X, Y = two_sqrt_pi(p)
for l in primerange(lo, hi + 1):
    if l % 16 not in res16 or l == p: continue
    sq = {}
    for x in range(1, l): sq.setdefault(x*x % l, x)
    pinv = pow(p, l-2, l); inv2 = pow(2, l-2, l); tpinv = pow(p % l, l-2, l)
    def chi(a): a %= l; return 0 if a == 0 else (1 if a in sq else -1)
    rnd = random.Random(l); cnt = {}; npts = 0
    for _ in range(NS):
        sd = rnd.randrange(l); se = rnd.randrange(l)
        sa, sb = (sd + se) % l, (sd - se) % l
        vals = [(1+sd) % l, (1-sd) % l, (1+se) % l, (1-se) % l, (1+sa) % l, (1-sa) % l, (1+sb) % l, (1-sb) % l]
        if any(v == 0 or v not in sq for v in vals): continue
        z1, z9, z3, z7, z8, z2, z6, z4 = [sq[v] for v in vals]
        per = []
        for k, (x, y) in enumerate([(z2, z8), (z4, z6), (z9, z1), (z7, z3)]):
            o = set()
            for (xx, yy) in ((x, y), (l - x, y)):
                c = (2 + xx + yy) % l
                if c == 0 or chi(c * (tpinv if k == 0 else 1)) != 1: continue
                if k == 0:
                    Re = (xx + yy) * inv2 % l; Im = (yy - xx) * inv2 % l
                    cp = (2 + 2 * (Re * (X*X - Y*Y) + 2 * Im * X * Y) * pinv) % l
                    if cp == 0 or cp not in sq: continue
                    w = sq[cp]
                else: w = sq[c]
                uu = (2 + w) % l or (2 - w) % l
                if uu: o.add(chi(uu))
            if not o: break
            per.append(o)
        if len(per) < 4: continue
        npts += 1
        for a in per[0]:
            for b in per[1]:
                for d in per[2]:
                    for e in per[3]:
                        k = ''.join('1' if c == 1 else 'e' for c in (a, b, d, e)); cnt[k] = cnt.get(k, 0) + 1
    print(f'l={l} l%16={l%16} (p/l)={Lg(p % l, l)} points={npts} tuples={len(cnt)} ' + ' '.join(f'{k}:{cnt[k]}' for k in sorted(cnt)), flush=True)
