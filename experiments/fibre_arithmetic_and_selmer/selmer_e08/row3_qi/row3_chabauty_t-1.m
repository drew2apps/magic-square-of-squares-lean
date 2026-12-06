// Written by an AI model (Claude); not read by a person. NOT RUN (no Magma here).
// Row (13899,1180). Cover through t = -1. Elliptic quotient over K = Q(i):
//   y^2 = c (x - i)(x - theta3)(x - conj(theta3)),  c = (-1-i)(-1-theta3)(-1-conj(theta3)),
// written as E: Y^2 = prod (X - c s), X = c x.  My 2-descent (one program) gives rank E(K) <= 1;
// PARI: the point X = -c is non-torsion, E(K)_tors = (Z/2)^2. So rank 1 and elliptic Chabauty applies.
// Wanted output: all P in E(K) with X(P)/c in Q; expect x = -1 (and possibly others to inspect).
K<i> := QuadraticField(-1);
th3 := (32801640 + 191789801*i)/194574601;
th3b := (32801640 - 191789801*i)/194574601;
S := [ i, th3, th3b ];
c := &*[ -1 - s : s in S ];
R<X> := PolynomialRing(K);
E := EllipticCurve(&*[ X - c*s : s in S ]);
P := E![ -c, c^2 ];
print "rank bounds:", RankBounds(E);
G, MWmap := PseudoMordellWeilGroup(E);
print "MW:", G;
P1 := ProjectiveSpace(K, 1);
Ecov := map< E -> P1 | [E.1, c*E.3] >;
V, Rr := Chabauty(MWmap, Ecov);
print "x-values:", [ Ecov(MWmap(v)) : v in V ], " R =", Rr;
