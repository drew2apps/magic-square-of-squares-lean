// Written by an AI model (ms), not read by a person.
// Round 10, item 4 precondition: rank of E_0L at (11165,7548) (PARI: [3,5]); minimal model, torsion (Z/2)^2.
E := EllipticCurve([0,-1,0,-1971634419972414358529709730797441,-1622692303153554227238329636302591139687810028159]);
t0:=Cputime(); print "11165 7548 E_0L TwoPowerIsogenyDescentRankBound:", TwoPowerIsogenyDescentRankBound(E), "time", Cputime(t0);
t0:=Cputime(); print "11165 7548 E_0L MordellWeilShaInformation:"; MordellWeilShaInformation(E); print "time", Cputime(t0);
quit;
