\\ Written by an AI model (Claude); not read by a person. One program (PARI/GP), exact identities in Q(m,n).
\\ Jacobian of y^2 = quartic(X) via the classical invariants I, J: y^2 = x^3 - 27 I x - 27 J.
jacq(q)={my(e=polcoef(q,0,X),d=polcoef(q,1,X),c=polcoef(q,2,X),b=polcoef(q,3,X),a=polcoef(q,4,X),I=12*a*e-3*b*d+c^2,J=72*a*c*e+9*b*c*d-27*a*d^2-27*e*b^2-2*c^3);[-27*I,-27*J]};
cub(c)={my(e=polcoef(c,0,X),d=polcoef(c,1,X),cc=polcoef(c,2,X),a=polcoef(c,3,X));[a,cc,d,e]};
\\ invariants c4,c6 of y^2=x^3+Ax+B: c4=-48A, c6=-864B ; of y^2=x^3+a2x^2+a4x+a6: b2=4a2,b4=2a4,b6=4a6, c4=b2^2-24b4, c6=-b2^3+36b2b4-216b6
c46w(A,B)=[-48*A,-864*B];
c46g(a2,a4,a6)={my(b2=4*a2,b4=2*a4,b6=4*a6);[b2^2-24*b4,-b2^3+36*b2*b4-216*b6]};
c46roots(r)=c46g(-(r[1]+r[2]+r[3]),r[1]*r[2]+r[1]*r[3]+r[2]*r[3],-r[1]*r[2]*r[3]);
twc(c,d)=[d^2*c[1],d^3*c[2]];
jj(c)=c[1]^3/(c[1]^3-c[2]^2)*1728;
sq(f)=issquare(f);  \\ for rational functions in m,n
a=m^2-n^2; b=m^2+n^2; M=m+n; N=m-n; c=m*n;
ff0=m^2+n^2*X^2; ff8=n^2+m^2*X^2;
ffL=(m+n)^2*(X-1)^2+(m-n)^2*(X+1)^2; ffU=(m-n)^2*(X-1)^2+(m+n)^2*(X+1)^2;
\\ E08, ELU: Jacobians of the quartics y^2=ff0*ff8, ffL*ffU (as in models.gp, t replaced by X)
w=jacq(ff0*ff8); cE08=c46w(w[1],w[2]);
w=jacq(ffL*ffU); cELU=c46w(w[1],w[2]);
cL=c46roots([0,a^2,b^2]);
print("E08 vs L: j equal ",jj(cE08)==jj(cL),"  c6 ratio square ",sq(cE08[2]/cL[2]));
cLm=twc(cL,-1);
print("ELU vs L^(-1): j equal ",jj(cELU)==jj(cLm),"  c6 ratio square ",sq(cELU[2]/cLm[2]));
\\ Ep, Epp: cubics in X=t^2 (models.gp: y^2 = ev(ff0*ff8*ff4) etc.), ff4=2b(X+1)
cubP=(m^2+n^2*X)*(n^2+m^2*X)*2*b*(X+1);
\\ make monic: y^2 = A3 X^3 + A2 X^2 + A1 X + A0 -> scale: x = A3 X, y' = A3 y gives x^3 + A2 x^2 + A1 A3 x + A0 A3^2
mon(q)={my(v=cub(q));c46g(v[2],v[3]*v[1],v[4]*v[1]^2)};
cEp=mon(cubP);
cD=twc(c46roots([0,-m^2,n^2]),2*a*b);
print("Ep vs D^(2ab): j equal ",jj(cEp)==jj(cD),"  c6 ratio square ",sq(cEp[2]/cD[2]));
PL=(m+n)^2; RL=(m-n)^2;
cubPP=(PL*(X-1)^2+RL*(X+1)^2)*(RL*(X-1)^2+PL*(X+1)^2);
\\ ffL*ffU is even in t; as a polynomial in X=t^2:
cubPP=2*PL*RL*(X^2+6*X+1)+(PL^2+RL^2)*(X-1)^2;
cEpp=mon(cubPP*2*b*(X+1));
cK=twc(c46g(-4*c,b^2,0),2*b*c);
print("Epp vs K^(2bc), K: y^2=x(x^2-4mn x+b^2): j equal ",jj(cEpp)==jj(cK),"  c6 ratio square ",sq(cEpp[2]/cK[2]));
quit
