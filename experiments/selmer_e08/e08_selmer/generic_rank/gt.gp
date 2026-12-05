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

\\ Gusic-Tadic (arXiv:1409.7189) Thm 1.1 / 1.3, checked conservatively: every h = sign * (squarefree divisor of the
\\ integer content) * (nonempty product of distinct nonconstant irreducible factors) of each polynomial P in Ps.
issq(q) = issquare(q);
gtok(Ps, r0) = {
  for(k=1,#Ps, my(P=Ps[k], ct=content(P), f=factor(P/ct)[,1], nc=List(), cs);
    for(j=1,#f, if(poldegree(f[j],r)>0, listput(nc,f[j])));
    cs = divisors(core(numerator(ct))*core(denominator(ct))); \\ squarefree constant parts
    forsubset(#nc, S, if(#S==0, next);
      my(v=prod(j=1,#S, subst(nc[S[j]],r,r0)));
      foreach(cs, c, foreach([1,-1], e, if(issq(e*c*v), return(0))))));
  1};

R0 = List(); for(m=2,30, for(n=1,m-1, if(gcd(m,n)==1, listput(R0, m/n))));
{for(k=1,#reps, my(i=idx(reps[k]), v=IJ(Q[i],X), f=w^3-27*v[1]*w-27*v[2], fa=factor(f)[,1], roots=List(), Ps, kind, cnt=0, best=[99,0], Rs=List());
  for(j=1,#fa, if(poldegree(fa[j],w)==1, listput(roots, -polcoef(fa[j],0,w)/polcoef(fa[j],1,w))));
  if(#roots==3, my(e1=roots[1],e2=roots[2],e3=roots[3]); kind="Thm1.1";
      Ps=[(e1-e2)*(e1-e3),(e2-e1)*(e2-e3),(e3-e1)*(e3-e2)],
    my(e=roots[1], A=3*e, B=3*e^2-27*v[1]); kind="Thm1.3";
      Ps=[B, A^2-4*B]);
  Ps = apply(P -> P*denominator(content(P))^2, Ps);
  for(j=1,#R0, my(r0=R0[j]);
    if(!gtok(Ps, r0), next); cnt++;
    my(E=ellinit([0,0,0,subst(-27*v[1],r,r0),subst(-27*v[2],r,r0)]), rk=iferr(ellrank(E,2),err,[-1,99]));
    listput(Rs, [r0, rk[1], rk[2]]);
    if(rk[2]<best[1], best=[rk[2], r0]);
    if(cnt>=12 || best[1]==0, break));
  printf("%-20s %s  min upper bound R=%d at r=%s  ([r0,lower,upper] tried: %s)\n", reps[k], kind, best[1], best[2], Vec(Rs)))};
