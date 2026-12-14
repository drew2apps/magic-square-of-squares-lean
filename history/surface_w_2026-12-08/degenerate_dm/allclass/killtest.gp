\\ Written with Claude (an AI model). push4_allclass step 2 (kill test of H-a). Tier D.
\\ Own code (the H-point recipe of review_r3c, finding 3a, is re-implemented here, not imported).
\\ Y_d = {(P1,P2) in D_d x D_d : x(P1) x(P2) = 1}, D_d: d y^2 = s1^2 U^4 - s2^2 V^4, x = V/U.
\\ H: w^2 = (s1^2 - s2^2 t^4)(s1^2 t^4 - s2^2), the quotient of Y_d by (y1,y2) -> (-y1,-y2); w = d y1 y2 t^2.
\\ Base-point-free formula (proved in the report): Psi_c^(d)(y) = (1/2) <phi_d(P1), [c] phi_d(P2)> on E_{dm},
\\ phi_d(U:V:y) = (d s1^2 U^2/V^2, d^2 s1^2 y U/V^3), [i](X,Y) = (-X, i Y).  So
\\   8 Psi_c = 2 ( h(Q1 + [c]Q2) - h(Q1) - h(Q2) ),  h = absolute canonical height, PARI normalisation
\\ (ellheight over nfinit(L) divided by [L:Q]).

\\ cubic (or quadratic) points of H over Q(i): w - p(t), deg p <= 4, through 5 of the 6 Q(i)-points
\\ (one over each t in {0, 1, -1, i, -i, oo}); residual factor of degree 3 irreducible over Q(i).
hpoints(r, s) = {
  my(s1=r^2-s^2, s2=2*r*s, ab=s1^2-s2^2, M=s1*s2, F8=-M^2*x^8+(s1^4+s2^4)*x^4-M^2, nf=nfinit(a^2+1));
  my(tv=[0,1,-1,a,-a], w0=[a*M, ab, ab, ab, ab], out=List(), seen=Map());
  for(drop=1,6, forvec(sg=vector(6,k,[0,1]),
    my(sgn=vector(6,k,(-1)^sg[k]));
    if(sgn[drop]==-1, next);
    my(A=matrix(5,5), B=vector(5)~, row=0);
    for(j=1,5, if(j==drop, next); row++;
      for(k=0,4, A[row,5-k] = tv[j]^k); B[row] = sgn[j]*w0[j]);
    if(drop!=6, row++; A[row,1]=1; B[row]=sgn[6]*a*M);
    my(Am=Mod(A,a^2+1), Bm=Mod(B,a^2+1), sol);
    iferr(sol=lift(matsolve(Am,Bm)), E, next);
    my(p=sum(k=1,5, sol[k]*x^(5-k)), R=lift(Mod(p^2-F8, a^2+1)), fa=nffactor(nf,R));
    for(k=1,#fa~, if(poldegree(fa[k,1])==3,
       my(q=lift(fa[k,1]));
       if(!mapisdefined(seen, q), mapput(seen, q, 1); listput(out, [q, p, drop, sgn])))) ));
  Vec(out)
};

\\ evaluate a polynomial in x with coefficients in Q[a] at (a, x) = (av, xv), coefficientwise (no subst on polmods)
ev(P, av, xv) = sum(k=0, poldegree(P,x), subst(lift(polcoef(P,k,x)), a, av)*xv^k);

\\ Psi^(d) at the lift to Y_d of the H-point (t, w = p(t)), Qt(t) = 0 (monic in x, coefficients in Q[a]).
psid(r, s, d, Qt, p) = {
  my(s1=r^2-s^2, s2=2*r*s, m=s1*s2, dq=poldegree(Qt,x));
  my(D=lcm(vector(dq+1,k,denominator(content(polcoef(lift(Qt),k-1,x))))), QX=lift(D^dq*subst(Qt,x,x/D)));   \\ X = D t, QX monic integral
  my(R1=rnfequation(a^2+1, QX, 1), pol2=R1[1], k1=R1[3]);
  my(aK=Mod(lift(R1[2]),pol2), XK=Mod(x,pol2)-k1*aK, tK=XK/D);
  my(Zint=d*(s1^2*D^4 - s2^2*XK^4));                                         \\ = d D^4 (s1^2 - s2^2 t^4)
  my(rel=x^2 - subst(lift(Zint),x,y), R2);
  iferr(R2=rnfequation(subst(pol2,x,y), rel, 1), ER, return([0,0,"split"]));
  my(pol3=R2[1], k2=R2[3]);
  my(th=Mod(lift(R2[2]),pol3), Zr=Mod(x,pol3)-k2*th);
  my(pr=polredbest(pol3,1), pol4=pr[1], ch=pr[2]);                          \\ ch: root of pol3 in terms of new var
  my(sub(z)=Mod(subst(lift(z),x,lift(ch)),pol4));
  my(tL=sub(subst(lift(tK),x,th)), aL=sub(subst(lift(aK),x,th)), ZL=sub(Zr));
  my(y1=ZL/(d*D^2), w=ev(p,aL,tL));
  if(d*y1^2-(s1^2-s2^2*tL^4)!=0, error("y1"));
  if(w^2-(s1^2-s2^2*tL^4)*(s1^2*tL^4-s2^2)!=0, error("w"));
  my(y2=w/(d*y1*tL^2));
  if(d*y2^2-(s1^2-s2^2/tL^4)!=0, error("y2"));
  my(nf=nfinit(pol4), E=ellinit([0,0,0,-(d*m)^2,0],nf), deg=poldegree(pol4));
  my(Q1=[d*s1^2/tL^2, d^2*s1^2*y1/tL^3], Q2=[d*s1^2*tL^2, d^2*s1^2*y2*tL^3]);
  if(!ellisoncurve(E,Q1)||!ellisoncurve(E,Q2), error("curve"));
  my(h(P)=ellheight(E,P)/deg, h1=h(Q1), h2=h(Q2));
  my(iQ2=[-Q2[1], aL*Q2[2]]);
  [2*(h(elladd(E,Q1,Q2))-h1-h2), 2*(h(elladd(E,Q1,iQ2))-h1-h2), deg, h1, h2]
};

\\ quadratic points of H: w - p(t), deg p <= 4, through all 6 Q(i)-points (one over each t in {0,1,-1,i,-i,oo});
\\ residual factor of degree 2 irreducible over Q(i). (Galois may force Psi_1 = 0 there: review_r3c finding 3a.)
hpoints2(r, s) = {
  my(s1=r^2-s^2, s2=2*r*s, ab=s1^2-s2^2, M=s1*s2, F8=-M^2*x^8+(s1^4+s2^4)*x^4-M^2, nf=nfinit(a^2+1));
  my(tv=[0,1,-1,a,-a], w0=[a*M, ab, ab, ab, ab], out=List(), seen=Map());
  forvec(sg=vector(6,k,[0,1]),
    my(sgn=vector(6,k,(-1)^sg[k]), A=matrix(5,5), B=vector(5)~);
    for(j=1,5, for(k=0,3, A[j,4-k] = tv[j]^k); A[j,5]=0; B[j] = sgn[j]*w0[j] - sgn[6]*a*M*tv[j]^4);
    my(Am=Mod(A[1..4,1..4],a^2+1), Bm=Mod(B[1..4],a^2+1), sol);
    iferr(sol=lift(matsolve(Am,Bm)), ER, next);
    my(p=sgn[6]*a*M*x^4 + sum(k=1,4, sol[k]*x^(4-k)));
    if(lift(Mod(subst(p,x,tv[5]) - sgn[5]*w0[5], a^2+1))!=0, next);
    my(R=lift(Mod(p^2-F8, a^2+1)), fa=nffactor(nf,R));
    for(k=1,#fa~, if(poldegree(fa[k,1])==2,
       my(q=lift(fa[k,1]));
       if(!mapisdefined(seen, q), mapput(seen, q, 1); listput(out, [q, p, 0, sgn])))) );
  Vec(out)
};

\\ more quadratic points of H: p(t) = c4 t^4 + lam t^3 + c2 t^2 + c1 t + c0 through the Q(i)-points over t = 0, 1, -1
\\ and oo (c4 = sgn*i*M), lam a free Gaussian integer; residual quartic; keep quadratic factors over Q(i) when the
\\ quartic splits 2+2. Returns [q, p, lam, signs] like hpoints.
hpoints4(r, s, L) = {
  my(s1=r^2-s^2, s2=2*r*s, ab=s1^2-s2^2, M=s1*s2, F8=-M^2*x^8+(s1^4+s2^4)*x^4-M^2, nf=nfinit(a^2+1));
  my(out=List(), seen=Map());
  forvec(sg=vector(4,k,[0,1]), my(e=vector(4,k,(-1)^sg[k]));
    for(u=-L,L, for(v=-L,L, my(lam=u+v*a, c4=e[4]*a*M, c0=e[1]*a*M);
      \\ p(1) = e2*ab, p(-1) = e3*ab: c4 + lam + c2 + c1 + c0 = e2 ab, c4 - lam + c2 - c1 + c0 = e3 ab
      my(c2=(e[2]*ab + e[3]*ab)/2 - c4 - c0, c1=(e[2]*ab - e[3]*ab)/2 - lam);
      my(p=c4*x^4 + lam*x^3 + c2*x^2 + c1*x + c0, R=lift(Mod(p^2-F8, a^2+1)));
      if(R==0, next);
      my(fa=nffactor(nf,R));
      for(k=1,#fa~, if(poldegree(fa[k,1])==2,
         my(q=lift(fa[k,1]));
         if(!mapisdefined(seen, q), mapput(seen, q, 1); listput(out, [q, p, lam, e])))) )));
  Vec(out)
};
