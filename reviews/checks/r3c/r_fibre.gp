\\ Written with Claude (an AI model). Reviewer's own fibre setup (GP): map D -> S, degenerate images, G, P_tri,
\\ conj(G), kappa, (1+i)-divisibility by the 2-isogeny criterion (x(P) square in Q(i)), saturation.
fib(r,s) = {
  my(s1=r^2-s^2, s2=2*r*s, ab=s1^2-s2^2, M=s1*s2, n=ab*M, ch=s1^2+s2^2);
  my(A=-ab*s2^2, q=ab, d=4*A, c=6*A, b=4*A);
  my(a1=d/q, a2=c-d^2/(4*q^2), a3=2*q*b);
  [s1,s2,ab,M,n,ch,A,q,a1,a2,a3]
};
dmap(F, x, Y1) = {
  my(s1=F[1],s2=F[2],ab=F[3],A=F[7],q=F[8],a1=F[9],a2=F[10],a3=F[11],d=4*A,c=6*A);
  my(u=x-1, v=ab*Y1, X, Yw);
  if(u==0, if(v==q, return([0]), X=-a2; Yw=a1*a2-a3),
     X=(2*q*(v+q)+d*u)/u^2; Yw=(4*q^2*(v+q)+2*q*(d*u+c*u^2)-d^2*u^2/(2*q))/u^3);
  [X-2*ab*s2^2, Yw+(a1*X+a3)/2]
};
mulI(P) = if(#P==1, P, [-P[1], I*P[2]]);
conjP(P) = if(#P==1, P, [conj(P[1]), conj(P[2])]);
gauss2nf(z) = real(z) + a*imag(z);
check(r,s) = {
  my(F=fib(r,s), n=F[5], ch=F[6], ab=F[3], M=F[4], E=ellinit([0,0,0,4*n^2,0]), nf=nfinit(a^2+1));
  my(T=[[0],[0,0],[2*I*n,0],[-2*I*n,0]], keys=[1,-1,I,-I], G, res=List(), P, al, alg, h, ok);
  G = dmap(F, I, 1);
  my(base=[[0],G,mulI(G),elladd(E,G,mulI(G))], names=["0","1","i","1+i"]);
  for(k=1,4, for(sg=-1,1, if(sg==0,next);
     P=dmap(F, keys[k], sg); if(!ellisoncurve(E,P), error("not on curve"));
     h=""; for(j=1,4, for(m=1,4, if(elladd(E,base[j],T[m])==P, h=Str(h, names[j], "+T", m-1, " "))));
     listput(res, Str("x=", keys[k], (if(sg>0,"+","-")), ": ", h))));
  my(Pt=[ch^2/4, ch*(ab^2-4*M^2)/8]); if(!ellisoncurve(ellinit([0,0,0,-n^2,0]),Pt), error("Pt"));
  my(PtS=[2*I*Pt[1],(2*I-2)*Pt[2]]); if(!ellisoncurve(E,PtS), error("PtS"));
  my(rel=""); my(eps=[G,ellneg(E,G),mulI(G),ellneg(E,mulI(G))], en=["G","-G","iG","-iG"]);
  for(j=1,4, if(ellmul(E,eps[j],2)==PtS, rel=Str(rel,"PtriS=2*",en[j]," ")));
  my(kap=[4*M^2, 4*M^2*ch], kk=""); for(m=1,4, if(elladd(E,base[4],T[m])==kap, kk=Str(kk,"kappa=(1+i)G+T",m-1," ")));
  my(cg=Str("conjG==iG:", conjP(G)==mulI(G), " conjG==-iG:", conjP(G)==ellneg(E,mulI(G))));
  my(dv=""); for(m=1,4, P=elladd(E,G,T[m]); dv=Str(dv, if(#P==1,1, nfissquare(nf, gauss2nf(P[1]))), ","));
  [Str(r,"+",s,"i ab=",ab," n=",n), res, rel, kk, cg, Str("x(G+T) square in Q(i) for T0..T3: ", dv)]
};
