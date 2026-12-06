// Written by an AI model (ms), not read by a person.
E := EllipticCurve([0,-8696976402693666349180776,0,-582323876588038275889770300450967419543380322662208,300184951834770972629568943829115598904450683294790814678008829196002972672512]); G := E![66957049165693760616816008,722764503001784541801308912720833116736];
t0:=Cputime(); b := TwoPowerIsogenyDescentRankBound(E); print "12201 7360 2-power isogeny rank bound", b, "torsion", #TorsionSubgroup(E), "time", Cputime(t0);
t0:=Cputime(); S := Saturation([G], 2000); print "12201 7360 saturation at primes <= 2000: index 1 (G unchanged)?", S[1] eq G or S[1] eq -G, "height", Height(G), "time", Cputime(t0);
E := EllipticCurve([0,108140219988614930387685336,0,6178040705843279612326884202423081626454290930724032,186462091029305080938275618982961696819922425874491764055519092500138117001728]); G := E![57129906953154964729437512,1038665472331621762952298146619139007168];
t0:=Cputime(); b := TwoPowerIsogenyDescentRankBound(E); print "13348 3795 2-power isogeny rank bound", b, "torsion", #TorsionSubgroup(E), "time", Cputime(t0);
t0:=Cputime(); S := Saturation([G], 2000); print "13348 3795 saturation at primes <= 2000: index 1 (G unchanged)?", S[1] eq G or S[1] eq -G, "height", Height(G), "time", Cputime(t0);
quit;
