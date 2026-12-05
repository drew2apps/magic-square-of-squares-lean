// Written by an AI model (the conductor), not read by a person.
// (13899,1180): genus-2 piece y^2 = F0*FL*F4 ~ (t^2+1)(1392400t^2+193182201)(194574601t^2-65603280t+194574601) (the long-running session's f).
P<t> := PolynomialRing(Rationals());
f := (t^2+1)*(1392400*t^2+193182201)*(194574601*t^2-65603280*t+194574601);
C := HyperellipticCurve(f); J := Jacobian(C);
t0 := Cputime(); lo, hi := RankBounds(J); print "13899 1180 genus-2 RankBounds", lo, hi, "time", Cputime(t0);

quit;
