# Written with Claude (an AI model). Sample of good-prime pair images at larger p (random residues tau mod p).
import sys, random
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
from goodimg import good_pair_image, sqrt_tab
from goodrows import good_mod
rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
FULL = {(0, 0), (0, 1), (1, 0), (1, 1)}
for p in [int(x) for x in sys.argv[1].split(',')]:
    T = sqrt_tab(p); n = res = mA = mB = 0
    while n < 25:
        x = rng.randrange(p)
        if not good_mod(x, 1, p): continue
        n += 1; img = good_pair_image(x, 1, p, T)
        res += img != FULL; mA += (1, 0) not in img; mB += (0, 1) not in img
    print(p, 'sampled', n, 'restricted', res, '(1,0) missing', mA, '(0,1) missing', mB, flush=True)
