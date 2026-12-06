// Written by an AI model (ms), not read by a person.
// Round 11, item 2: rank of E_tau1 at (12204,9853) (PARI ellrank [1,3] over the isogeny class); minimal model.
E := EllipticCurve([0,-1,0,-86753333016712673790059436059407475720840059034305,-3978647120759912663046198465625130039355274066092469254836088590418933674303]);
P := E![17663519051799692641130399,0];
t0:=Cputime(); print "12204 9853 E_tau1 TwoPowerIsogenyDescentRankBound(E,P):", TwoPowerIsogenyDescentRankBound(E, P), "time", Cputime(t0);
t0:=Cputime(); print "12204 9853 E_tau1 MordellWeilShaInformation:"; MordellWeilShaInformation(E); print "time", Cputime(t0);
quit;
