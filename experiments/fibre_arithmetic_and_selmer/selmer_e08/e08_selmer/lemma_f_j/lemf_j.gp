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
\\ report
{for(i = 1, #res, my(j = res[i][2], nu = numerator(j), de = denominator(j));
  printf("%-20s const=%d  deg_num=%d deg_den=%d\n", res[i][1], poldegree(nu,r)==0 && poldegree(de,r)==0, poldegree(nu,r), poldegree(de,r)))};
print("\nj-classes (equal j(r) identically):");
cls = List(); for(i = 1, #res, my(f = 0); for(k = 1, #cls, if(res[cls[k][1]][2] == res[i][2], listput(cls[k], i); f = 1; break)); if(!f, listput(cls, List([i]))));
for(k = 1, #cls, print(k, ": ", apply(i -> res[i][1], Vec(cls[k]))));
\\ independent check: j from PARI's ellfromeqn at two rational r
print("\ncheck against ellj(ellfromeqn) at r = 7/3 and r = 12201/7360:");
{for(i = 1, #res, my(ok = 1); foreach([7/3, 12201/7360], rv,
   my(q = subst(subst(Q[i], r, rv), X, 'x), e = ellfromeqn('y^2 - q));
   if(ellinit(e).j != subst(res[i][2], r, rv), ok = 0));
   printf("%-20s %s\n", res[i][1], if(ok, "agree", "DIFFER")))};
write("lemf_j_full.out", res);
