\\ Written with Claude (an AI model).

gavg(cc) = {
  my(pol3=G0[2], rts=polroots(pol3), tot=0, tz, Y1z, Y2z, az, s1=F[1], s2=F[2], ab=F[3], v);
  for(j=1,#rts, my(z=rts[j]);
    tz=subst(lift(G0[4][1]),x,z); Y1z=subst(lift(G0[4][2]),x,z); Y2z=subst(lift(G0[4][3]),x,z); az=subst(lift(G0[4][4]),x,z);
    if(imag(az)<0, tz=conj(tz); Y1z=conj(Y1z); Y2z=conj(Y2z));
    v = gvalY(tz, Y1z, Y2z, cc); tot += v);
  tot/#rts
};
gvalY(t, Y1, Y2, c) = {
  my(s1=F[1], s2=F[2], ab=F[3], M=F[4], ch=F[6], R1=dmap(F,t,Y1), R2=dmap(F,1/t,Y2), w=ab*Y1*Y2*t^2);
  my(A=[R1,R1,ellsub(E,kap,R1),ellsub(E,kap,R1)], B=[R2,ellsub(E,kap,R2),R2,ellsub(E,kap,R2)], chi=[1,-1,-1,1]);
  my(tot=0, Q, Fc);
  for(k=1,4, Q = if(c==1, elladd(E,A[k],B[k]), elladd(E,A[k],mulI(B[k]))); tot += chi[k]*lam(E,Q));
  if(c==1, my(P=(ch^2*t^2-2*M^2*(1+t^4))/ab); Fc=(w-P)/(w+P), Fc=(w-ab*t^2)/(w+ab*t^2));
  tot + log(abs(Fc))
};
