# Written by an AI model (ms), not read by a person. Generates Magma requests: rank bound for the Jacobian of the
# genus-2 piece y^2 = F0 * F_L * F4 (orbit of four Q-isomorphic pieces) at given on-locus ratios.
import sys
rows = [tuple(map(int, a.split(','))) for a in sys.argv[2:]]
out = ["// Written by an AI model (ms), not read by a person.", 'SetClassGroupBounds("GRH");', "P<t> := PolynomialRing(Rationals());"]
for (m, n) in rows:
    S = m*m + n*n
    from math import isqrt
    k = isqrt(S); sq = (k*k == S)
    c = 2 if sq else 1      # F4 = 2S(t^2+1): S = k^2 -> 2 k^2 (t^2+1) ~ 2(t^2+1); S = 2k^2 -> 4k^2(t^2+1) ~ (t^2+1)
    out.append("m := %d; n := %d;" % (m, n))
    out.append("f := %d*(t^2+1)*(m^2+n^2*t^2)*((m+n)^2*(t-1)^2+(m-n)^2*(t+1)^2);" % c)
    out.append("C := HyperellipticCurve(f); J := Jacobian(C);")
    out.append('t0 := Cputime(); r, ex := RankBound(J); print "row", m, n, "piece 0L4: RankBound", r, "exact", ex, "time", Cputime(t0);')
    out.append('pts := Points(C : Bound := 300); print "  points (bound 300):", pts;')
out.append("quit;")
open(sys.argv[1], "w").write("\n".join(out) + "\n")
