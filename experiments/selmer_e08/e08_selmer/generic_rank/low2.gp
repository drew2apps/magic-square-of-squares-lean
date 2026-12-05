\\ Written by an AI model (Claude), 4 Dec 2026; not read by a person.
\\ Written by an AI model (Claude), 4 Dec 2026. j(r) of every elliptic atom of Lemma F (r = m/n, n = 1).
default(parisize, 400000000);
r = varhigher("r"); s = varlower("s"); X = varlower("X"); t = varlower("t");
F = Map();
mapput(F, "0", r^2 + t^2);
mapput(F, "8", 1 + r^2*t^2);
mapput(F, "L", (r+1)^2*(t-1)^2 + (r-1)^2*(t+1)^2);
mapput(F, "U", (r-1)^2*(t-1)^2 + (r+1)^2*(t+1)^2);
mapput(F, "4", 2*(r^2+1)*(t^2+1));
prodT(T) = {my(p = 1); for(i = 1, #T, p *= mapget(F, T[i])); p};
\\ j of y^2 = q(v), q of degree 3 or 4 in v (formal degree 4)
jq(q, v) = {my(a = polcoef(q,4,v), b = polcoef(q,3,v), c = polcoef(q,2,v), d = polcoef(q,1,v), e = polcoef(q,0,v), I, J);
  I = 12*a*e - 3*b*d + c^2; J = 72*a*c*e + 9*b*c*d - 27*a*d^2 - 27*e*b^2 - 2*c^3;
  if(4*I^3 - J^2 == 0, error("singular"));
  6912*I^3/(4*I^3 - J^2)};
\\ even polynomial in w -> polynomial in X = w^2
ev(f, w) = {my(d = poldegree(f, w), g = 0); for(k = 0, d, my(c = polcoef(f, k, w)); if(k % 2, if(c != 0, error("not even")), g += c*X^(k/2))); g};
\\ sigma quotients of a sigma-fixed piece: y^2 = g(X), y^2 = X g(X)
sigq(f) = my(g = ev(f, t)); [g, X*g];
\\ tau quotients: palindromic f of formal degree d; t = (1+s)/(1-s)
tauq(f, d) = {my(h = numerator(subst(f, t, (1+s)/(1-s)) * (1-s)^d)); h = simplify(h); my(g = ev(h, s)); [g, X*g]};
pal(f, d) = simplify(subst(f, t, 1/t)*t^d - f);
res = List(); Q = List();
add(name, q) = {my(j = jq(q, X)); listput(res, [name, j]); listput(Q, q); j};
\\ genus-1 pair pieces (for completeness, one atom per class)
{foreach(["08","LU","0L","04","L4"], T, add(Str("E_", T), subst(prodT(Vec(T)), t, X)))};
\\ |T| = 3
g = sigq(prodT(["0","8","4"])); add("Ep(084)/sig", g[1]); add("Ep(084)/sig.iota", g[2]);
g = sigq(prodT(["L","U","4"])); add("Epp(LU4)/sig", g[1]); add("Epp(LU4)/sig.iota", g[2]);
g = sigq(prodT(["L","U","0"])); add("E1(LU0)/sig", g[1]); add("E2(LU0)/sig.iota", g[2]);
g = sigq(prodT(["L","U","8"])); add("E2(LU8)/sig", g[1]); add("E1(LU8)/sig.iota", g[2]);
print("pal 08L: ", pal(prodT(["0","8","L"]), 6), "  pal 08U: ", pal(prodT(["0","8","U"]), 6));
g = tauq(prodT(["0","8","L"]), 6); add("Et1(08L)/tau", g[1]); add("Et2(08L)/tau.iota", g[2]);
g = tauq(prodT(["0","8","U"]), 6); add("Et2(08U)/tau", g[1]); add("Et1(08U)/tau.iota", g[2]);
\\ |T| = 4
g = sigq(prodT(["0","8","L","U"])); add("E(08LU)/sig", g[1]);
hh = g[2]; \\ quintic in X; x -> 1/x symmetric as sextic
print("pal X*g(X) as sextic: ", simplify(subst(hh, X, 1/X)*X^6 - hh));
h2 = simplify(numerator(subst(hh, X, (1+s)/(1-s))*(1-s)^6)); G = ev(h2, s);
add("Ea(08LU)", G); add("Eb(08LU)", X*G);
g = sigq(prodT(["L","U","0","4"])); add("E(LU04)/sig", g[1]);
g = sigq(prodT(["L","U","8","4"])); add("E(LU84)/sig", g[1]);
g = tauq(prodT(["0","8","L","4"]), 8); add("E(08L4)/tau", g[1]);
g = tauq(prodT(["0","8","U","4"]), 8); add("E(08U4)/tau", g[1]);
\\ one representative per class
reps = ["E_08","E_LU","E_0L","E_04","E_L4","Ep(084)/sig","Epp(LU4)/sig","E1(LU0)/sig","E2(LU0)/sig.iota","Et1(08L)/tau","Et2(08L)/tau.iota","E(08LU)/sig","Ea(08LU)","Eb(08LU)","E(LU04)/sig","E(08L4)/tau"];
idx(nm) = {for(i=1,#res, if(res[i][1]==nm, return(i))); error(nm)};


w = varhigher("w");
IJ(q, v) = {my(a = polcoef(q,4,v), b = polcoef(q,3,v), c = polcoef(q,2,v), d = polcoef(q,1,v), e = polcoef(q,0,v));
  [12*a*e - 3*b*d + c^2, 72*a*c*e + 9*b*c*d - 27*a*d^2 - 27*e*b^2 - 2*c^3]};

\\ points found over Q(r) (pts.gp); "inf" = both points at infinity of a quartic with square leading coefficient
P = Map();
mapput(P,"E_08",["inf",0,1,-1]); mapput(P,"E_LU",["inf",0,1,-1]); mapput(P,"E_0L",[r,(r+1)/(r-1),(1-r)/(r+1)]);
mapput(P,"E_04",[1,-1,r,-r]); mapput(P,"E_L4",["inf",0,r,1/r]); mapput(P,"Ep(084)/sig",[]); mapput(P,"Epp(LU4)/sig",[]);
mapput(P,"E1(LU0)/sig",[0]); mapput(P,"E2(LU0)/sig.iota",[r*(r^2+1)/(r^3+2*r^2+r-2), r*(r^2+1)/(r^3-2*r^2+r+2)]); mapput(P,"Et1(08L)/tau",[0]); mapput(P,"Et2(08L)/tau.iota",[(r-1)*(r^2+1)/((r-1)*(r^2+1)+4*r*(r+1)), (r-1)*(r^2+1)/((r-1)*(r^2+1)-4*r*(r+1))]);
mapput(P,"E(08LU)/sig",["inf",0,1]); mapput(P,"Ea(08LU)",[0]); mapput(P,"Eb(08LU)",[4*r^2/(r^2+1)^2, -((r^2-1)/(2*r))^2]); mapput(P,"E(LU04)/sig",[1,-r^2]); mapput(P,"E(08L4)/tau",[1,-((r-1)/(r+1))^2]);
sq(x) = {my(s); if(!issquare(x,&s), error("not square ", x)); s};
\\ at r = r0: return [E, list of points] on a Weierstrass model, for the given X list (both signs of y)
tow(q, L) = {my(d=poldegree(q,X), out=List(), E);
  if(d==3, my(a3=polcoef(q,3,X), c2=polcoef(q,2,X), c1=polcoef(q,1,X), c0=polcoef(q,0,X));
     E = ellinit([0,c2,0,c1*a3,c0*a3^2]);
     foreach(L, x0, my(yv=sq(subst(q,X,x0))); listput(out,[a3*x0,a3*yv]); listput(out,[a3*x0,-a3*yv]));
     return([E,Vec(out)]));
  \\ degree 4: choose base point
  my(base=L[1], qq, s, b,c,dd,e,M, mk, pts=List());
  if(base==="inf", my(a=polcoef(q,4,X)); s=sq(a); qq=q/a; mk=(x0,yv)->[x0, yv/s],
     my(y0=sq(subst(q,X,base))); qq = substpol(numerator(subst(q,X,base+1/X)*X^4),X,X)/y0^2; \\ in variable X = u
       qq = subst(q,X,base+1/X)*X^4/y0^2; qq = simplify(qq);
       mk=(x0,yv)->my(u=1/(x0-base)); [u, yv*u^2/y0]);
  b=polcoef(qq,3,X); c=polcoef(qq,2,X); dd=polcoef(qq,1,X); e=polcoef(qq,0,X); M=c-b^2/4;
  E = ellinit([0,(b^2+4*M)/4,0,-(8*e-2*b*dd)/2,dd^2-4*M*e]);
  foreach(L, x0, if(x0==="inf" || x0==base, next);
     my(yv=sq(subst(q,X,x0))); foreach([yv,-yv], yy, my(uw=mk(x0,yy), u=uw[1], W=uw[2], la=W-u^2-b/2*u, mu=2*(2*la-M)*u+(b*la-dd));
        listput(out,[-2*la,mu])));
  if(base==="inf", , \\ also the other point at infinity is not used
  );
  [E,Vec(out)]};
{foreach([7/3, 11/5], r0, print("r0 = ", r0);
 for(k=1,#reps, if(!setsearch(Set(["E2(LU0)/sig.iota","Et2(08L)/tau.iota","Eb(08LU)","E(LU04)/sig","E(08L4)/tau"]),reps[k]),next); my(i=idx(reps[k]), L=mapget(P,reps[k]), q, res, E, pts, ok, nt, H);
  if(#L==0, printf("  %-20s no section found\n", reps[k]); next);
  q = subst(Q[i], r, r0); L = apply(x->if(x==="inf",x,subst(x,r,r0)), L);
  res = tow(q, L); E=res[1]; pts=res[2];
  ok = vector(#pts,j,ellisoncurve(E,pts[j]));
  nt = select(p->ellorder(E,p)==0, pts);
  H = if(#nt, ellheightmatrix(E,nt), [;]);
  printf("  %-20s on curve %s; non-torsion %d of %d; rank of height matrix %d; R(ellrank) %s\n", reps[k], ok, #nt, #pts,
     if(#nt, #nt - #select(x->abs(x)<1e-20, mateigen(H,1)[1]), 0), ellrank(E,2)[1..2])))};
