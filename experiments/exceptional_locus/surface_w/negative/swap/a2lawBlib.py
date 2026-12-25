# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
import sys, math
sys.dont_write_bytecode = True; sys.path.insert(0, ".")
from a2lib import *
def kernels(r, s):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; N = r*r + s*s
    W = s1**8 + 14*s1**4*s2**4 + s2**8
    F = pari.factor(W, 10**6); PW = []
    for q in F[0]:
        q = int(q)
        if q < 10**12 or pari.ispseudoprime(q): PW.append(q)
    Ps1 = pr(r - s) + pr(r + s); Ps2 = [q for q in pr(r) + pr(s) if q > 2]; Pab = sorted(set(pr(a) + pr(b))); PN = pr(N)
    uB = sorted({q for q in Ps1 + Ps2 if q % 8 in (1, 7)})
    B = kbasis(uB, sorted({p for p in PN + PW + Pab if p % 4 == 1}))
    A = kbasis(Pab, sorted({p for p in Ps1 + Ps2 + PN + PW if p % 4 == 1}))
    return A, B
def span(basis):
    out = []
    for m in range(2**len(basis)):
        g = 1
        for j, x in enumerate(basis):
            if (m >> j) & 1: g *= x
        out.append(g)
    return out
