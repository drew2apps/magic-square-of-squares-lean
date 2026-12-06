\\ Written by an AI model (Claude); not read by a person. One program.
f=(x^2+1)*(1392400*x^2+193182201)*(194574601*x^2-65603280*x+194574601);
bad=factor(poldisc(f)*2)[,1];
{forprime(p=3,400,if(setsearch(Set(bad),p),next);my(P=hyperellcharpoly(Mod(f,p)));
  my(a=-polcoeff(P,3),b=polcoeff(P,2),d=a^2-4*b+8*p);
  print1(p,":",if(d==0,"0",core(d))," "))}
print();
quit
