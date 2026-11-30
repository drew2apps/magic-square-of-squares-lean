// Written by an AI model (m3v), not read by a person.
// Magma check 1: regularity of omega_4 on the resolution of V (independent of the PARI scripts).
// Triple points: pull back to C^2_xi through z1=q1, z2=q2, z3=q3 (q1^2+q2^2=2q3^2, the cone is C^2/+-1),
// require the coefficients of dxi1^(4-k) dxi2^k to be regular at 0 of order nu >= 4 (then regular on the blow-up).
// Lines: general point, f = u^2; double points: (u^2, v^2).
Q := Rationals();
Nt := func< x, w | x[1]^2*w[1]^4 - x[2]^2*w[2]^4 - x[3]^2*w[3]^4 - 3*(x[2]^2+x[3]^2)*w[2]^2*w[3]^2
                    - 4*x[2]*x[3]*w[2]*w[3]*(w[2]^2+w[3]^2) + 3*x[1]^2*w[2]^2*w[3]^2 >;
Den := func< x | x[1]^2 * &*[ x[1]+i*x[2]+j*x[3] : i in [-1..1], j in [-1..1] | not (i eq 0 and j eq 0) ] >;
Cr := func< x, y | [x[2]*y[3]-x[3]*y[2], x[3]*y[1]-x[1]*y[3], x[1]*y[2]-x[2]*y[1]] >;
R<u,v,T> := PolynomialRing(Q, 3);
ordv := function(f, i)
  if f eq 0 then return 10^6; end if;
  return Min([ Exponents(m)[i] : m in Monomials(f) ]);
end function;
mindeg := function(f)
  if f eq 0 then return 10^6; end if;
  return Min([ Exponents(m)[1]+Exponents(m)[2] : m in Monomials(f) ]);
end function;
Frame := function(c1, c2)
  for c0 in [[1,0,0],[0,1,0],[0,0,1],[1,2,3]] do
    M := Matrix(Q, 3, 3, c0 cat c1 cat c2);
    if Determinant(M) ne 0 then return M^-1; end if;
  end for;
end function;
Pull := function(Mi, Aexp, Bexp)
  x := [ Mi[i,1] + Mi[i,2]*Aexp + Mi[i,3]*Bexp : i in [1..3] ];
  dx := [ Derivative(x[i], 1) + T*Derivative(x[i], 2) : i in [1..3] ];
  N := Nt(x, Cr(x, dx)); D := Den(x);
  return [ Coefficient(N, 3, k) : k in [0..4] ], D, x;
end function;
// chart identity with the brief's formula, E=1
S<a,b,da,db> := PolynomialRing(Q, 4);
xc := [S!1, a, b]; dxc := [S!0, da, db];
Nchart := (a*db-b*da)^4 - a^2*db^4 - b^2*da^4 - 3*(a^2+b^2)*da^2*db^2 + 4*a*b*da*db*(da^2+db^2) + 3*da^2*db^2;
Dchart := (1-a^2)*(1-b^2)*(1-(a-b)^2)*(1-(a+b)^2);
print "chart identity:", Nt(xc, Cr(xc, dxc))*Dchart eq Nchart*Den(xc);
trip := [ [[-1,j],[0,j],[1,j]] : j in [-1..1] ] cat [ [[i,-1],[i,0],[i,1]] : i in [-1..1] ]
        cat [ [[-1,-1],[0,0],[1,1]], [[-1,1],[0,0],[1,-1]] ];
q1 := u^2 + 2*u*v - v^2; q2 := -u^2 + 2*u*v + v^2; q3 := u^2 + v^2;
print "q1^2+q2^2 = 2 q3^2:", q1^2 + q2^2 eq 2*q3^2;
print "TRIPLE POINTS (xi-cover): [mid = q3^2, other lines units at 0, nu = min order, orders k=0..4]";
for t in trip do
  c1 := [1, t[1][1], t[1][2]]; c2 := [1, t[3][1], t[3][2]]; cm := [1, t[2][1], t[2][2]];
  Mi := Frame(c1, c2);
  cfs, D, x := Pull(Mi, q1^2, q2^2);
  mid := &+[ cm[i]*x[i] : i in [1..3] ];
  ok := true; ords := [];
  for c in cfs do
    if c eq 0 then Append(~ords, 10^6); continue; end if;
    g := GCD(c, D); n := c div g; d := D div g;
    if Evaluate(d, [0,0,0]) eq 0 then ok := false; end if;
    Append(~ords, mindeg(n) - mindeg(d));
  end for;
  print t, mid eq q3^2, ok, Min(ords), ords;
end for;
print "LINES (general point, cell = u^2): ord_u of coefficients k=0..4";
cells := [ [i,j] : i in [-1..1], j in [-1..1] ];
for c in cells do
  M := Matrix(Q, 3, 3, [3,5,-7] cat [1,c[1],c[2]] cat [2,-11,13]); Mi := M^-1;
  cfs, D := Pull(Mi, u^2, v);
  print c, [ (cf eq 0) select 999 else ordv(cf,1) - ordv(D,1) : cf in cfs ];
end for;
print "NEGATIVE CONTROL omega_4*E/(E+al) on line (1,0):";
M := Matrix(Q, 3, 3, [3,5,-7] cat [1,1,0] cat [2,-11,13]); Mi := M^-1;
cfs, D, x := Pull(Mi, u^2, v);
print [ (cf eq 0) select 999 else ordv(cf*x[1],1) - ordv(D*(x[1]+x[2]),1) : cf in cfs ];
pairs := [ [cells[i], cells[j]] : i in [1..9], j in [1..9] | i lt j ];
dbl := [ p : p in pairs | #[ t : t in trip | p[1] in t and p[2] in t ] eq 0 ];
print "DOUBLE POINTS:", #dbl;
allok := true;
for p in dbl do
  Mi := Frame([1,p[1][1],p[1][2]], [1,p[2][1],p[2][2]]);
  cfs, D := Pull(Mi, u^2, v^2);
  for cf in cfs do
    if cf ne 0 then g := GCD(cf, D); d := D div g; if Evaluate(d,[0,0,0]) eq 0 then allok := false; end if; end if;
  end for;
end for;
print "all double points regular:", allok;
