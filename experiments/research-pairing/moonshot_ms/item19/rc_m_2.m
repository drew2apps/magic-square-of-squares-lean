// Written by an AI model (Claude); not read by a person. NOT RUN (no Magma here).
// Row (13899,1180), correct genus-2 curve y^2 = G1*G2*G3 (no factor 2), class (2,1,2).
// Elliptic Chabauty over K = Q(i) on one 2-cover. Set t0 (1 or -1) and k (0..7) before running;
// one (t0,k) per 60-second job. Success = some k with rank E(K) <= 1 and Chabauty returning only t0.
t0 := -1; k := 2;
K<i> := QuadraticField(-1);
th := [ i, 13899*i/1180, (32801640 + 191789801*i)/194574601 ];
conj := func< z | Eltseq(z)[1] - Eltseq(z)[2]*i >;
S := [ ((k div 2^(j-1)) mod 2 eq 0) select th[j] else conj(th[j]) : j in [1..3] ];
c := &*[ t0 - s : s in S ];                 // class of the cover containing t = t0
R<X> := PolynomialRing(K);
E := EllipticCurve(&*[ X - c*s : s in S ]); // y^2 = prod (X - c s), with t = X/c
print "t0 =", t0, " k =", k;
print "RankBounds:", RankBounds(E);
G, MWmap := PseudoMordellWeilGroup(E);
print "MW group (pseudo):", G;
if TorsionFreeRank(G) le 1 then
  P1 := ProjectiveSpace(K, 1);
  Ecov := map< E -> P1 | [E.1, c*E.3] >;
  V, R := Chabauty(MWmap, Ecov);
  print "Chabauty points:", [ Ecov(MWmap(v)) : v in V ], " index info:", R;
end if;

quit;
