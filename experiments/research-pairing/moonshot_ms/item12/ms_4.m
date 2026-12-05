// Written by an AI model (ms), not read by a person.
SetClassGroupBounds("GRH");
P<t> := PolynomialRing(Rationals());
m := 12204; n := 9853;
f := 2*(t^2+1)*(m^2+n^2*t^2)*((m+n)^2*(t-1)^2+(m-n)^2*(t+1)^2);
C := HyperellipticCurve(f); J := Jacobian(C);
t0 := Cputime(); r, ex := RankBound(J); print "row", m, n, "piece 0L4: RankBound", r, "exact", ex, "time", Cputime(t0);
pts := Points(C : Bound := 300); print "  points (bound 300):", pts;
m := 13899; n := 1180;
f := 2*(t^2+1)*(m^2+n^2*t^2)*((m+n)^2*(t-1)^2+(m-n)^2*(t+1)^2);
C := HyperellipticCurve(f); J := Jacobian(C);
t0 := Cputime(); r, ex := RankBound(J); print "row", m, n, "piece 0L4: RankBound", r, "exact", ex, "time", Cputime(t0);
pts := Points(C : Bound := 300); print "  points (bound 300):", pts;
quit;
