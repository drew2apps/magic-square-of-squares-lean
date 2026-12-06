// Written by an AI model (ms), not read by a person.
E := EllipticCurve([1, 0, 0, -19961431226762039310129726532910, -31806697912680145184511970342946488097881269900]);
t0:=Cputime(); r, s := MordellWeilShaInformation(E); print "11165 7548 E_08 MordellWeilShaInformation", r, s, "time", Cputime(t0);
print "torsion", #TorsionSubgroup(E);
quit;
