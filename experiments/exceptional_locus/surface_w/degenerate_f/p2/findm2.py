# slopes m = -2ab (X0 + 2)/X0 put X(m) 2-adically near X0. Written with Claude (an AI model). Tier D.
import sys
sys.path.insert(0, ".")
from fractions import Fraction as Fr
import probe_qi as P
for (r, s) in [(2,1),(4,1),(3,2),(8,1)]:
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2
    for X0 in [P.GI(3,2), P.GI(-1,2), P.GI(1,2), P.GI(-1,4), P.GI(3,-2), P.GI(7,2), P.GI(0,1), P.GI(-5,4), P.GI(3,4), P.GI(-1, 8)]:
        m = P.GI(-2*a*b)*(X0 + 2)/X0
        X, w = P.point(r, s, m)
        pr = P.predict(r, s, X)
        print((r, s), 'X0', X0, 'm', m, 'v2(X - X0)', P.v2gi(X - X0), pr)
