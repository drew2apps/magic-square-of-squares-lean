\\ Written by an AI model (Claude); not read by a person. One program (second, independent implementation;
\\ qi_sel2.py is the first). Full 2-descent over K = Q(i) for Y^2 = (X-e1)(X-e2)(X-e3), e_j in K.
setrand(12345);
bnf=bnfinit(y^2+1,1); nf=bnf; ii=Mod(y,y^2+1);
toK(z)=Mod(lift(z),y^2+1);
\\ local data for prime P: [P, pi, bid, is2]
{locinit(P)=my(pi=toK(nfbasistoalg(nf,bnfisprincipal(bnf,P,1)[2])));
  my(is2=(P.p==2));my(bid=idealstar(nf,idealpow(nf,P,if(is2,5,1)),2));[P,pi,bid,is2];}
{lcls(L,z)=my(P=L[1],v=nfeltval(nf,lift(z),P));my(u=toK(z)/L[2]^v);
  my(lg=ideallog(nf,lift(u),L[3]),cyc=L[3].cyc,w=[v%2]);
  for(k=1,#cyc,if(cyc[k]%2==0,w=concat(w,lg[k]%2)));w;}
dimloc(L)=1+#select(c->c%2==0,L[3].cyc);
isloc2(L,z)=lcls(L,z)==vector(dimloc(L),k,0);
{locimg(L,e,target)=my(d=dimloc(L),W=List());
  my(T=[[(e[1]-e[2])*(e[1]-e[3]),e[1]-e[2]],[e[2]-e[1],(e[2]-e[1])*(e[2]-e[3])]]);
  foreach(T,t,listput(W,concat(lcls(L,t[1]),lcls(L,t[2]))));
  my(rk=matrank(Mod(matconcat(Vec(W)~)~,2)),tries=0);
  while(rk<target&&tries<400000,tries++;
    my(r=(random(10^6)+random(10^6)*ii));if(r==0,next);
    my(k=random(34)-12,x);
    if(random(2),x=e[random(3)+1]+L[2]^k*r,x=r*L[2]^(random(30)-16));
    if(x==e[1]||x==e[2]||x==e[3],next);
    my(f=(x-e[1])*(x-e[2])*(x-e[3]));
    if(isloc2(L,f),listput(W,concat(lcls(L,x-e[1]),lcls(L,x-e[2])));rk=matrank(Mod(matconcat(Vec(W)~)~,2))));
  if(rk!=target,print("  WARNING local image ",rk," of ",target," at ",L[1].p));
  my(M=Mod(matconcat(Vec(W)~)~,2)); M;}
{selmer(e0)=my(den=lcm(vector(3,j,denominator(content(lift(toK(e0[j])))))));
  my(e=vector(3,j,toK(e0[j])*den^2));
  my(Sp=Set(concat([2],concat(vector(3,j,factor(norm(e[j%3+1]-e[(j+1)%3+1]))[,1]~)))));
  my(PS=List());foreach(Sp,p,foreach(idealprimedec(nf,p),P,listput(PS,P)));
  my(gens=List([ii]));foreach(PS,P,listput(gens,toK(nfbasistoalg(nf,bnfisprincipal(bnf,P,1)[2]))));
  my(n=#gens,C=List());
  foreach(PS,P,my(L=locinit(P),d=dimloc(L));my(target=if(L[4],4,2));
    my(W=locimg(L,e,target));
    my(G=Mod(matconcat(vector(n,k,lcls(L,gens[k])~)),2));  \\ d x n
    my(Z=matrix(d,n,a,b,Mod(0,2)));
    my(Big=matconcat([G,Z;Z,G]));  \\ 2d x 2n : maps (x1,x2) -> local pair
    my(Ann=matker(W~)); \\ columns c with c.W=0  (W is 2d x m)
    for(k=1,#Ann,listput(C,Ann[,k]~*Big)));
  my(CM=matconcat(Vec(C)~));
  [2*n-matrank(CM)-2,#PS,n];}
