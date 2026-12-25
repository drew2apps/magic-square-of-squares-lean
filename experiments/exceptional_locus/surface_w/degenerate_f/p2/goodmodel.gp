\\ Good-reduction model at 2 of E: W^2 = U^3 - 4U over K = Q(E[3]-point). Written with Claude (an AI model). Tier D.
f = polredbest(3*x^4 - 24*x^2 - 16);
\\ field of x3: Q(x3); then y3
K1 = nfinit(f);
x3 = nfroots(K1, 3*y^4 - 24*y^2 - 16)[1];
g = rnfequation(K1, z^2 - lift(x3^3 - 4*x3));
P = polredbest(g);
print("deg ", poldegree(P), " P = ", P);
K = nfinit([P, [2,3]]);
E = ellinit([0,0,0,-4,0], K);
dec = idealprimedec(K, 2);
print("primes above 2: ", #dec, " e,f: ", vector(#dec,j,[dec[j].e, dec[j].f]));
for(j=1,#dec, lr = elllocalred(E, dec[j]); print("kod ", lr[2], " cond exp ", lr[1], " urst ", lr[3]));
