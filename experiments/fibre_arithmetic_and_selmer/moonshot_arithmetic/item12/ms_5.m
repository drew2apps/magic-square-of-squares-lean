// Written by an AI model (ms), not read by a person.
SetClassGroupBounds("GRH");
P<t> := PolynomialRing(Rationals());
m := 12204; n := 9853;
f := 2*(t^2+1)*(m^2+n^2*t^2)*((m+n)^2*(t-1)^2+(m-n)^2*(t+1)^2);
C := HyperellipticCurve(f); C1 := ReducedMinimalWeierstrassModel(C); print C1;
J := Jacobian(C1); t0 := Cputime(); S := TwoSelmerGroup(J); print "#Sel2", #S, "time", Cputime(t0);
print "rational 2-torsion", #TwoTorsionSubgroup(J);
quit;
