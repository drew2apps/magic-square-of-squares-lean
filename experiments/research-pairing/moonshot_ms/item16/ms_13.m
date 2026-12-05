// Written by an AI model (ms), not read by a person.
// Round 10, item 4 precondition, second try: 2-power isogeny descent on E_0L at (11165,7548), one call per rational 2-torsion point.
E := EllipticCurve([0,-1,0,-1971634419972414358529709730797441,-1622692303153554227238329636302591139687810028159]);
t0:=Cputime(); P := E![-43985714406349121,0]; print "11165 7548 E_0L TwoPowerIsogenyDescentRankBound at x =", -43985714406349121, ":", TwoPowerIsogenyDescentRankBound(E, P), "time", Cputime(t0);
t0:=Cputime(); P := E![-823301897224719,0]; print "11165 7548 E_0L TwoPowerIsogenyDescentRankBound at x =", -823301897224719, ":", TwoPowerIsogenyDescentRankBound(E, P), "time", Cputime(t0);
t0:=Cputime(); P := E![44809016303573841,0]; print "11165 7548 E_0L TwoPowerIsogenyDescentRankBound at x =", 44809016303573841, ":", TwoPowerIsogenyDescentRankBound(E, P), "time", Cputime(t0);
quit;
