# Written with Claude (an AI model). Print the pair image (e,f) per prime with its type, normalised relative to the
# degenerate pair (e0,f0) = (sqf|ab|, 1): shows the set {cls(e/e0), cls(f)} at each prime.
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
import pairs as P, fibre_selmer as F
r, s = int(sys.argv[1]), int(sys.argv[2])
A = P.analyse(r, s, goodbound=int(sys.argv[3]) if len(sys.argv) > 3 else 120)
for p in sorted(A['imgs']):
    e0 = P.gc(A['tA'], p)
    rel = sorted((P.mul(e, e0, p), f) for (e, f) in A['imgs'][p])
    print(p, p % 8, P.ptype(p, r, s), 'size', len(rel), rel)
