\\ Written by an AI model (Claude); not read by a person.
K=bnfinit(t^2+1,1); w=Mod(t,t^2+1);
th=[w, 11165*w/7548, (2*11165*7548+(11165^2-7548^2)*w)/13477^2];
cj(z)=Mod(subst(lift(z),t,-t),t^2+1);
gen(pr)=nfbasistoalg(K,bnfisprincipal(K,pr)[2]);
mk(j)={
  my(L=List([2]), ids=List(), G=List([w]), fa, pr, h);
  for(k=1,3, if(k!=j, listput(L, th[j]-th[k])); listput(L, th[j]-cj(th[k])));
  foreach(L,z,
    fa=idealfactor(K,lift(z));
    for(r=1,#fa[,1], pr=fa[r,1]; h=idealhnf(K,pr);
      if(!setsearch(Set(Vec(ids)),h), listput(ids,h); listput(G,gen(pr)))));
  Vec(G);
}
gens=vector(3,j,mk(j));
for(j=1,3,print("j=",j," #gens ",#gens[j]," norms ",apply(z->norm(z),gens[j])));
for(j=1,3, for(k=1,#gens[j], my(z=lift(gens[j][k])); print("G ",j," ",polcoef(z,0)," ",polcoef(z,1))));
quit
