# Written with Claude (an AI model). Tier D. Brute-force joint test over ALL ordered pairs with r, p <= R
# (independent of scratch/joint.py except for the definition of the test). Prints counts and configurations.
import sys, time
sys.path.insert(0, '.')
from fibdata import load
from jtest import jtest, prod
R = int(sys.argv[1]); t0 = time.time()
D = load(R); keys = sorted(D)
n = half = both = 0; cfg = {}; surv = []
for kt in keys:
    T = D[kt]
    for ks in keys:
        S = D[ks]; n += 1
        c1, c2, g, h, g2, h2 = jtest(T, S)
        if c1 or c2: half += 1
        if c1 and c2:
            both += 1
            c = ('g=1' if not g else 'g!=1') + ',' + ("g'=1" if not g2 else "g'!=1")
            cfg[c] = cfg.get(c, 0) + 1
            surv.append((kt, ks, prod(g), prod(h), prod(g2), prod(h2), T.Tp, S.Tp))
print('R', R, 'fibres', len(keys), "T'", sum(D[k].Tp for k in keys), 'pairs', n, 'pass one side', half, 'pass both', both, cfg, '%.0fs' % (time.time() - t0))
bad = [x for x in surv if not ((x[2] == 1 and x[6]) or (x[4] == 1 and x[7]))]
print('J violations:', len(bad), bad[:5])
if len(sys.argv) > 2:
    with open(sys.argv[2], 'w') as f:
        f.write('# Written with Claude (an AI model). Tier D. brute.py %d: survivors (tau, sigma, g, h, g\', h\', tau in T\', sigma in T\')\n' % R)
        for x in surv: f.write(repr(x) + '\n')
