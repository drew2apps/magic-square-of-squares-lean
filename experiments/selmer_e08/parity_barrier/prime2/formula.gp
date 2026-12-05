\\ Written by an AI model (Claude); not read by a person. One program.
\\ Closed formulas (found from data; odd multiplicative primes argued by hand in PARITY_NOTE.md, 2-adic and additive factors from data only)
\\ generic-rank-0 Lemma F classes E08, ELU, E', E'' at the ratio m:n (gcd 1, m - n odd).
oddprimes(x)={my(f=factor(abs(x))[,1]);select(p->p>2,f~)};
w2E08(m,n)=if(valuation(m*n,2)==1,1,-1);
w2Epp(m,n)={my(e=valuation(m*n,2),o=m*n/2^e);if(e%2,-1,-kronecker(2,o))};
bprod(m,n,tw)={my(b=m^2+n^2,s=1);foreach(oddprimes(b),p,my(v=valuation(b,p));if(v%2==0,s*=-kronecker(tw*b/p^v,p)));s};
wE08(m,n)={my(s=-w2E08(m,n));
  foreach(oddprimes(m*n),p,s*=-1); foreach(oddprimes(m^2+n^2),p,s*=-1);
  foreach(oddprimes(m^2-n^2),p,s*=-kronecker(-1,p)); s};
wELU(m,n)={my(s=1);
  foreach(oddprimes(m^2-n^2),p,s*=-1); foreach(oddprimes(m^2+n^2),p,s*=-1);
  foreach(oddprimes(m*n),p,s*=-kronecker(-1,p)); s};
wEp(m,n)={my(s=-1);
  foreach(oddprimes(m*n),p,s*=-kronecker(2,p)); foreach(oddprimes(m^2-n^2),p,if(valuation(m^2-n^2,p)%2,s*=kronecker(-1,p)));
  s*bprod(m,n,1)};
wEpp(m,n)={my(s=-w2Epp(m,n));
  foreach(oddprimes(m^2-n^2),p,s*=-kronecker(2,p)); foreach(oddprimes(m*n),p,if(valuation(m*n,p)%2,s*=kronecker(-1,p)));
  s*bprod(m,n,2)};
