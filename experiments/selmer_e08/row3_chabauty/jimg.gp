\\ Written by an AI model (Claude); not read by a person. One program.
\\ Lower bound for rank J(Q), J = Jac(y^2 = G1 G2 G3), from the x - T map into (K*/K*^2)^3 / Q*.
bnf=bnfinit(y^2+1,1); nf=bnf; ii=Mod(y,y^2+1);
th=[ii,13899*ii/1180,(32801640+191789801*ii)/194574601]; cj(z)=subst(lift(z),y,-y)*Mod(1,y^2+1);
roots=[th[1],cj(th[1]),th[2],cj(th[2]),th[3],cj(th[3])]; lc=1392400*194574601;
PR=List(); GEN=List();
{pidx(P)=for(k=1,#PR,if(PR[k]==P,return(k)));listput(PR,P);
  listput(GEN,Mod(nfbasistoalg(nf,bnfisprincipal(bnf,P,1)[2]).pol,y^2+1)); #PR;}
{sqc(z)=my(F=idealfactor(nf,lift(z)),v=List(),u=Mod(lift(z),y^2+1));
  for(k=1,#F~,my(j=pidx(F[k,1]));u/=GEN[j]^F[k,2];if(F[k,2]%2,listput(v,j)));
  u=lift(u); if(u==1||u==-1,,if(u==y||u==-y,listput(v,0),error(["unit?",u]))); Set(Vec(v));}
img3(V)=vector(3,j,sqc(V[j]));
pt(t)=vector(3,j,t-th[j]);
{tor(k)=my(a=th[k],b=cj(th[k]));vector(3,j,if(j!=k,(a-th[j])*(b-th[j]),
   (b-a)*lc*prod(r=1,6,if(roots[r]==a,1,a-roots[r]))));}
L=List();
listput(L,[img3(pt(0)),"P(0)"]); listput(L,[img3(pt(1)),"P(1)"]); listput(L,[img3(pt(-1)),"P(-1)"]);
for(k=1,3,listput(L,[img3(tor(k)),Str("T",k)]));
\\ diagonal Q*: rational primes dividing anything + 2
ps=Set([2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,59,79,113,373,887,1021,38713,1180,13899,13949,12719,15079]);
qs=Set(concat(apply(n->factor(n)[,1]~,ps)));
D=List(); foreach(qs,p,listput(D,[img3(vector(3,j,p)),Str("diag",p)]));
{tomat(LL)=my(keys=List());foreach(LL,x,for(j=1,3,foreach(x[1][j],e,listput(keys,[j,e]))));keys=Set(Vec(keys));
  my(M=matrix(#keys,#LL));for(c=1,#LL,for(j=1,3,foreach(LL[c][1][j],e,M[setsearch(keys,[j,e]),c]=1)));Mod(M,2);}
all=concat(Vec(D),Vec(L)); dd=matrank(tomat(Vec(D))); da=matrank(tomat(all));
dp=matrank(tomat(concat(Vec(D),Vec(L)[1..3]))); dt=matrank(tomat(concat(Vec(D),Vec(L)[4..6])));
print("dim diag ",dd,"; +points ",dp-dd,"; +torsion ",dt-dd,"; all ",da-dd);
print("=> rank J(Q) >= ",da-dd-2," (minus 1 if the descent map has a kernel of order 2)");
quit
