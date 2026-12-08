\\ Written with Claude (an AI model). Reviewer's own archimedean local function g_oo on Y(C).
\\ lam(E,P) = 2*(Silverman lambda) + const = Re(z*eta(z)) - 2 log|sigma(z)|  (PARI normalisation, Delta dropped:
\\ constants cancel in the chi-sum since sum chi = 0).
lamz(E, z) = {
  my(w=E.omega, et=elleta(E), M=[real(w[1]),real(w[2]);imag(w[1]),imag(w[2])], ab=matsolve(M,[real(z),imag(z)]~));
  my(etz=ab[1]*et[1]+ab[2]*et[2]);
  real(z*etz) - 2*log(abs(ellsigma(E,z)))
};
lam(E, P) = lamz(E, ellpointtoz(E, P));
\\ point of Y(C): t, sheets e1,e2 -> [R1,R2,w]
ypt(F, t, e1, e2) = {
  my(s1=F[1], s2=F[2], ab=F[3]);
  my(Y1=e1*sqrt((s1^2-s2^2*t^4)/ab), Y2=e2*sqrt((s1^2-s2^2/t^4)/ab));
  [dmap(F,t,Y1), dmap(F,1/t,Y2), ab*Y1*Y2*t^2]
};
\\ g for c in {1, I}; sg = +-1 sign of log|F_c|
gval(F, E, kap, t, e1, e2, c, sg) = {
  my(Y=ypt(F,t,e1,e2), R1=Y[1], R2=Y[2], w=Y[3], s1=F[1], s2=F[2], ab=F[3], M=F[4], ch=F[6]);
  my(A=[R1,R1,ellsub(E,kap,R1),ellsub(E,kap,R1)], B=[R2,ellsub(E,kap,R2),R2,ellsub(E,kap,R2)], chi=[1,-1,-1,1]);
  my(tot=0, Q, Fc);
  for(k=1,4, Q = if(c==1, elladd(E,A[k],B[k]), elladd(E,A[k],mulI(B[k]))); tot += chi[k]*lam(E,Q));
  if(c==1, my(P=(ch^2*t^2-2*M^2*(1+t^4))/ab); Fc=(w-P)/(w+P), Fc=(w-ab*t^2)/(w+ab*t^2));
  tot + sg*log(abs(Fc))
};
