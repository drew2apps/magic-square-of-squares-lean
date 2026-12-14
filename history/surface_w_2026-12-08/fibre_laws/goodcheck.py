# Written with Claude (an AI model). Cross-check: pair image at good primes from F_p points (goodimg.py) against the
# projection of the disc-method local image (fibre_selmer.local_image), for random tau and good p = 1 mod 4 < PMAX.
import sys, random
from math import gcd
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
import fibre_selmer as F, pairs as P
from goodimg import good_pair_image, is_good
rng = random.Random(int(sys.argv[1])); NT = int(sys.argv[2]); PMAX = int(sys.argv[3])
n = bad = 0
for _ in range(NT):
    while True:
        r = rng.randint(3, 200); s = rng.randint(1, r - 1)
        if gcd(r, s) == 1 and (r - s) % 2: break
    s1, s2, fs = F.forms(r, s); e0 = abs((s1 + s2) * (s1 - s2))
    for p in range(5, PMAX, 4):
        if any(p % k == 0 for k in range(2, int(p**.5) + 1)) or not is_good(r, s, p): continue
        img, u, nd = F.local_image(fs, p)
        if u: continue
        disc = {(P.mul(e, P.gc(e0, p), p)[1], f[1]) for (e, f) in P.pair_image(img, p)}
        fast = good_pair_image(r, s, p)
        n += 1
        if disc != fast: bad += 1; print('DIFF', (r, s), p, sorted(disc), sorted(fast))
print('good (tau, p) compared:', n, 'differences:', bad)
