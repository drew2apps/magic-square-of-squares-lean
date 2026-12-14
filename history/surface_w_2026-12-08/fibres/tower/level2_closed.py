# Written with Claude (an AI model). Closed-form cross-check of level2.py: at a zero x0 = iota of t1^2+t2^2 mod l
# (iota^2 = -1), d_j = 2*(X_j + iota*Y_j)(x0) mod squares, i.e. up to squares
# (2*iota*s1, 2*iota*s1, (1+iota)(s1-s2), (iota-1)(s1+s2), 2*iota) times 2; the point exists when the other four
# forms are nonzero squares at x0. Compare with the local classes of the two global (degenerate) classes,
# up to a common unit scaling.
import sys
from math import gcd
sys.path.insert(0, '.')
import fibre_selmer as F
def L(a, l): a %= l; return 0 if a and pow(a, (l-1)//2, l) == 1 else (1 if a else None)
def hits(r, s, LMAX):
    s1, s2, fs = F.forms(r, s); bad = F.bad_primes(fs); out = []
    deg = [(2*abs(s1+s2), 2*abs(s1-s2), 2, 2, 2), (abs(s1-s2), abs(s1+s2), 2, 2, 1)]
    for l in range(5, LMAX, 4):
        if any(l % k == 0 for k in range(2, int(l**.5)+1)) or l in bad: continue
        io = next(x for x in range(2, l) if (x*x + 1) % l == 0)
        found = False
        for i in (io, l - io):
            Ns = [(-4*s1*s2), (4*s1*s2), 2*i*(s1*s1 - s2*s2), -2*i*(s1*s1 - s2*s2)]
            if any(L(n, l) != 0 for n in Ns): continue
            loc = [2*(2*i*s1), 2*(2*i*s1), 2*(1+i)*(s1-s2), 2*(i-1)*(s1+s2), 2*(2*i)]
            loc = [L(v, l) for v in loc]
            for g in deg:
                gl = [L(v, l) for v in g]
                if len({a ^ b for a, b in zip(loc, gl)}) == 1: found = True
        if found: out.append(l)
    return out
for (r, s) in [(2,1),(3,2),(4,3),(5,2),(12,5)]:
    print((r, s), hits(r, s, 1500))
