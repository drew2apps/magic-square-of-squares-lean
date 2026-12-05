\\ Written by an AI model (Claude); not read by a person. One program.
\\ Exact lower bounds for rank E_S(K), K=Q(i), for the quartic quotients of the two covers through t0=+-1,
\\ via the injective 2-descent map E(K)/2E(K) -> (K*/K*^2)^2 on points found by search.
default(parisize,"512M");
bnf=bnfinit(y^2+1,1); nf=bnf; ii=Mod(y,y^2+1);
R=[ii,-ii,13899*ii/1180,-13899*ii/1180,(32801640+191789801*ii)/194574601,(32801640-191789801*ii)/194574601];
nm=["t1","t1b","t2","t2b","t3","t3b"];
PR=List(); GEN=List();
{pidx(P)=for(k=1,#PR,if(PR[k]==P,return(k)));listput(PR,P);
  listput(GEN,Mod(nfbasistoalg(nf,bnfisprincipal(bnf,P,1)[2]).pol,y^2+1)); #PR;}
{sqc(z)=my(F=idealfactor(nf,lift(z)),v=List(),u=Mod(lift(z),y^2+1));
  for(k=1,#F~,my(j=pidx(F[k,1]));u/=GEN[j]^F[k,2];if(F[k,2]%2,listput(v,j)));
  u=lift(u); if(u==1||u==-1,,if(u==y||u==-y,listput(v,0),error(["unit?",u]))); Set(Vec(v));}
{f2rank(L)=my(keys=List());
  for(k=1,#L,foreach(L[k][1],e,listput(keys,[1,e]));foreach(L[k][2],e,listput(keys,[2,e])));
  keys=Set(Vec(keys));if(#keys==0,return(0));
  my(M=matrix(#keys,#L));
  for(k=1,#L,foreach(L[k][1],e,M[setsearch(keys,[1,e]),k]=1);foreach(L[k][2],e,M[setsearch(keys,[2,e]),k]=1));
  matrank(Mod(M,2));}
issqK(z)=#sqc(z)==0;
{tryt(t,S,del,P,E,~img)=my(q=prod(k=1,4,t-S[k]));
  if(q==0||!issqK(q/del),return(0));
  my(X=del*P/(t-S[4]));
  if(X==E[1]||X==E[2]||X==E[3],return(0));
  listput(img,[sqc(X-E[1]),sqc(X-E[2])]); 1;}
{doS(v,t0,B)=my(S=vector(4,k,R[v[k]]));my(del=prod(k=1,4,t0-S[k]));
  my(P=prod(j=1,3,S[4]-S[j]),ep=vector(3,j,-1/(S[4]-S[j])));my(E=vector(3,j,del*P*ep[j]));
  my(img=List(),npts=0);
  listput(img,[sqc((E[1]-E[2])*(E[1]-E[3])),sqc(E[1]-E[2])]);
  listput(img,[sqc(E[2]-E[1]),sqc((E[2]-E[1])*(E[2]-E[3]))]);
  for(b=1,B,for(a=-B,B,if(gcd(a,b)==1,npts+=tryt(a/b,S,del,P,E,~img))));
  for(b=1,B\4,for(a=-B\4,B\4,for(c=1,B\4,npts+=tryt((a+c*ii)/b,S,del,P,E,~img))));
  [f2rank(img)-2,npts];}
{forstep(t0=1,-1,-2,forsubset([6,4],v,my(w=Vec(v));
  if(w==[1,2,3,4]||w==[1,2,5,6]||w==[3,4,5,6],next);
  my(r=doS(w,t0,40));print("t0 ",t0," ",vector(4,k,nm[w[k]]),"  rank >= ",r[1],"  (points found: ",r[2],")")))}
quit
