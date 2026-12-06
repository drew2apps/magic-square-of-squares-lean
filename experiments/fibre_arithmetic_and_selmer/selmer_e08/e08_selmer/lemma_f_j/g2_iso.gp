\\ Written by an AI model (Claude), 4 Dec 2026. Are the four genus-2 classes of Lemma F isotrivial?
\\ Numeric test (one program, 200 digits): Igusa-Clebsch ratios A^5/D and A^3*B/D from the six branch points,
\\ compared at r = 7/3 and r = 11/4 (and 12201/7360). Different values => moduli vary => not isotrivial.
\p 200
r = varhigher("r"); s = varlower("s"); X = varlower("X"); t = varlower("t");
F = Map(); mapput(F,"0",r^2+t^2); mapput(F,"8",1+r^2*t^2);
mapput(F,"L",(r+1)^2*(t-1)^2+(r-1)^2*(t+1)^2); mapput(F,"U",(r-1)^2*(t-1)^2+(r+1)^2*(t+1)^2);
mapput(F,"4",2*(r^2+1)*(t^2+1));
prodT(T) = {my(p = 1); for(i = 1, #T, p *= mapget(F, T[i])); p};
ev(f, w) = {my(d = poldegree(f, w), g = 0); for(k = 0, d, my(c = polcoef(f, k, w)); if(k % 2, if(c != 0, error("not even")), g += c*X^(k/2))); g};
\\ six roots of a quintic or sextic in X (move a root at infinity away first)
six(q) = {my(h = q); if(poldegree(h, X) == 5 || polcoef(h,0,X)==0, h = numerator(subst(h, X, (2*X+3)/(X+5))*(X+5)^6)); my(v = polroots(h)); if(#v != 6, error("deg")); [v, pollead(h)]};
ic(q) = {my(w = six(q), v = w[1], a = w[2], d(i,j) = v[i]-v[j], A = 0, B = 0, D);
  forperm(6, p, A += (d(p[1],p[2])*d(p[3],p[4])*d(p[5],p[6]))^2;
                B += (d(p[1],p[2])*d(p[2],p[3])*d(p[3],p[1])*d(p[4],p[5])*d(p[5],p[6])*d(p[6],p[4]))^2);
  A *= a^2; B *= a^4; D = a^10*prod(i=1,6,prod(j=i+1,6,d(i,j)^2));
  [A^5/D, A^3*B/D]};
P = List();
listput(P, ["A2(0L4)", subst(prodT(["0","L","4"]), t, X)]);
g = ev(prodT(["L","U","0","4"]), t); listput(P, ["B(LU04)", X*g]);
h = numerator(subst(prodT(["0","8","L","4"]), t, (1+s)/(1-s))*(1-s)^8); G = ev(h, s); listput(P, ["B(08L4)", X*G]);
g = ev(prodT(["0","8","L","U","4"]), t); listput(P, ["B(all)/sig", g]); listput(P, ["B(all)/sig.iota", X*g]);
{for(i = 1, #P, my(v = vector(3, k, ic(subst(P[i][2], r, [7/3, 11/4, 12201/7360][k]))));
  printf("%-16s r=7/3: %.12g %.12g | r=11/4: %.12g %.12g | r=12201/7360: %.12g %.12g\n", P[i][1],
    real(v[1][1]), real(v[1][2]), real(v[2][1]), real(v[2][2]), real(v[3][1]), real(v[3][2])))};
