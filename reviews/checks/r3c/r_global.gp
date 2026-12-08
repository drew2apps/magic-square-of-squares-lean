\\ Written with Claude (an AI model). Informative global test of R3c at a non-degenerate algebraic point of Y:
\\ z = (t, w) a quadratic point of H (residual of w - p(t)), lifted to y = (R1, R2) over a degree-8 field L.
\\ Computes 8 Psi_c(y) = sum chi(tau) hhat(Q_tau) with PARI's global heights over L (divided by [L:Q]).
\\ Qt = c2 x^2 + c1 x + c0 with Gaussian-integer coefficients (variable a for i); pt = p(t) giving w.
gtest(r, s, Qt, pt) = {
  my(s1=r^2-s^2, s2=2*r*s, ab=s1^2-s2^2, M=s1*s2, n=ab*M, ch=s1^2+s2^2);
  my(F=fib(r,s), dq=poldegree(Qt,x), c2=polcoef(Qt,dq,x));
  my(nf1=nfinit(a^2+1), QX = sum(k=0,dq, polcoef(Qt,k,x)*c2^(dq-1-k)*x^k));   \\ X = c_d t (c2 := leading coeff)
  my(R1q=rnfequation(nf1, QX, 1), pol2=R1q[1], k1=R1q[3]);
  my(aK = Mod(lift(R1q[2]), pol2), XK = Mod(x, pol2) - k1*aK);
  my(c2K = subst(lift(c2), a, aK), tK = XK/c2K);
  if(ev(Qt,aK,tK)!=0, error("t"));
  my(ZK = ab*(s1^2*c2K^4 - s2^2*XK^4));                     \\ Z = Y1*ab*c2^2, Z^2 = ZK
  my(nf2y=nfinit(subst(pol2,x,y)), rel = x^2 - subst(lift(ZK), x, y));
  my(R2q=rnfequation(nf2y, rel, 1), pol3=R2q[1], k2=R2q[3]);
  my(thK = Mod(lift(R2q[2]), pol3));
  my(Z = Mod(x,pol3) - k2*thK);
  my(tL = subst(lift(tK), x, thK), aL = subst(lift(aK), x, thK), c2L = subst(lift(c2), a, aL));
  my(Y1 = Z/(ab*c2L^2));
  if(Y1^2 - (s1^2 - s2^2*tL^4)/ab != 0, error("Y1"));
  my(wL = ev(pt, aL, tL));
  if(wL^2 - (-M^2*tL^8+(s1^4+s2^4)*tL^4-M^2) != 0, error("w"));
  my(Y2 = wL/(ab*Y1*tL^2));
  if(Y2^2 - (s1^2 - s2^2/tL^4)/ab != 0, error("Y2"));
  my(R1 = dmapL(F, tL, Y1), R2 = dmapL(F, 1/tL, Y2));
  my(nf3 = nfinit(pol3), E3 = ellinit([0,0,0,4*n^2,0], nf3));
  if(!ellisoncurve(E3,R1) || !ellisoncurve(E3,R2), error("curve"));
  my(kap=[4*M^2, 4*M^2*ch]);
  my(A=[R1,R1,ellsub(E3,kap,R1),ellsub(E3,kap,R1)], B=[R2,ellsub(E3,kap,R2),R2,ellsub(E3,kap,R2)], chi=[1,-1,-1,1]);
  my(d=poldegree(pol3), res=vector(2), Q, hh);
  for(cc=1,2, my(tot=0);
     for(k=1,4, Q = if(cc==1, elladd(E3,A[k],B[k]), elladd(E3,A[k],[-B[k][1], aL*B[k][2]]));
        hh = ellheight(E3, Q)/d; tot += chi[k]*hh);
     res[cc] = tot);
  [res, pol3, d, [tL, Y1, Y2, aL]]
};
ev(P, av, xv) = sum(k=0, poldegree(P,x), subst(polcoef(P,k,x), a, av)*xv^k);
dmapL(F, xx, Y1) = {
  my(s1=F[1],s2=F[2],ab=F[3],A=F[7],q=F[8],a1=F[9],a2=F[10],a3=F[11],d=4*A,c=6*A);
  my(u=xx-1, v=ab*Y1, X, Yw);
  X=(2*q*(v+q)+d*u)/u^2; Yw=(4*q^2*(v+q)+2*q*(d*u+c*u^2)-d^2*u^2/(2*q))/u^3;
  [X-2*ab*s2^2, Yw+(a1*X+a3)/2]
};
