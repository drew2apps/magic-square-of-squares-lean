// Written by an AI model (the conductor), not read by a person.
// (11165,7548): E_08 (model of ms_8), 2-power isogeny descent (Fisher) from each 2-torsion point. Suggested by PRIOR.
E := EllipticCurve([1, 0, 0, -19961431226762039310129726532910, -31806697912680145184511970342946488097881269900]);
T, m := TorsionSubgroup(E); print "11165 7548 E_08 torsion", Invariants(T);
for a in T do P := m(a); if Order(P) eq 2 then t0:=Cputime(); r := TwoPowerIsogenyDescentRankBound(E, P); print "2-torsion", P, "TwoPowerIsogenyDescentRankBound", r, "time", Cputime(t0); end if; end for;
quit;
