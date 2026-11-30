// Written by an AI model (m3v), not read by a person.
// Magma check 2 (Groebner bases; independent of the PARI resultant computations):
// (a) points where the quartic form of omega_4 vanishes identically (chart E=1);
// (b) discriminant of the quartic form; the non-linear factor: absolutely irreducible? genus?
// (c) all lines c0 E + c1 al + c2 be = 0 on which omega_4 restricts to 0 (Nt(x; c) divisible by c.x);
// (d) singular members of the pencil C(u^2 w - w^3) = p^3 - p u^2; (e) first integral identity.
Q := Rationals();
P2<a,b> := PolynomialRing(Q, 2);
Pp<p> := PolynomialRing(P2);
F := (a*p-b)^4 - a^2*p^4 - b^2 - 3*(a^2+b^2)*p^2 + 4*a*b*p*(1+p^2) + 3*p^2;
I := ideal< P2 | Coefficients(F) >;
print "(a) vanishing locus: dimension", Dimension(I), "; radical components:";
for J in RadicalDecomposition(I) do print Basis(J); end for;
D := Discriminant(F);
fa := Factorization(D);
print "(b) discriminant factors (factor, multiplicity):";
for f in fa do print f[1], f[2]; end for;
q4 := [ f[1] : f in fa | TotalDegree(f[1]) eq 4 ];
if #q4 gt 0 then
  A2 := AffineSpace(P2);
  Cq := Curve(A2, q4[1]);
  print "    quartic factor absolutely irreducible:", IsAbsolutelyIrreducible(Cq), "; geometric genus:", Genus(ProjectiveClosure(Cq));
end if;
L<l0,l1,l2,c0,c1,c2> := PolynomialRing(Q, 6);
AA := c0^4 + 3*c1^2*c2^2; BB := -(c1^4 + 3*c1^2*c2^2); CC := -(c2^4 + 3*c1^2*c2^2); DD := -4*c1*c2*(c1^2+c2^2);
eqs := [c0*l0 - AA, c1*l1 - BB, c2*l2 - CC, c1*l2 + c2*l1 - DD, c0*l1 + c1*l0, c0*l2 + c2*l0];
J := EliminationIdeal(ideal< L | eqs >, 3);
J := Saturation(J, ideal< L | c0, c1, c2 >);
print "(c) lines with omega_4|line = 0: components of the elimination ideal in (c0,c1,c2):";
comps := RadicalDecomposition(J);
print "    number of components:", #comps;
for K in comps do print "   ", Basis(K); end for;
H<Cc,pp,uu,ww> := PolynomialRing(Q, 4);
G := Cc*(uu^2*ww - ww^3) - pp^3 + pp*uu^2;
S := ideal< H | G, Derivative(G,2), Derivative(G,3), Derivative(G,4) >;
S := Saturation(S, ideal< H | pp, uu, ww >);
print "(d) singular members (C finite):", Basis(EliminationIdeal(S, {Cc}));
Kf<P,U> := FunctionField(Q, 2);
Cfi := P*(P^2-U^2)/(U^2-1);
print "(e) X(C) = 0:", 2*P*U*(P^2-1)*Derivative(Cfi,1) - (U^2-1)*(U^2-3*P^2)*Derivative(Cfi,2) eq 0;
