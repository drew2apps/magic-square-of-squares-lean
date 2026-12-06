\\ Written by an AI model (Claude); not read by a person. One program (PARI/GP ellrank upper bounds).
KK=5; SS=120;
\\ Random admissible ratios with m near 10^K: share closed by 2-descent on at least one of the four quotients.
read("formula.gp");
Lt(r,d)=ellinit([0,-d*(r[1]+r[2]+r[3]),0,d^2*(r[1]*r[2]+r[1]*r[3]+r[2]*r[3]),-d^3*r[1]*r[2]*r[3]]);
Kc(m,n)={my(b=m^2+n^2,c=m*n,d=2*b*c);ellinit([0,-4*c*d,0,b^2*d^2,0])};
edge(m,n)={my(b=m^2+n^2);foreach(oddprimes(b),p,if(p%8==5&&valuation(b,p)%2,return(0)));1};
curves(m,n)={my(a=m^2-n^2,b=m^2+n^2);[Lt([0,a^2,b^2],1),Lt([0,a^2,b^2],-1),Lt([0,-m^2,n^2],2*a*b),Kc(m,n)]};
ub(e)={my(E=ellminimalmodel(e),r=iferr(ellrank(E),err,[0,99]));r[2]};
setrand(KK);
{my(cnt=0);while(cnt<SS,my(m=10^KK+random(10^KK),n=random(m-1)+1);
  if(gcd(m,n)==1&&(m-n)%2&&(m*n)%4==0&&edge(m,n),cnt++;
    my(C=curves(m,n),u=vector(4,i,ub(C[i])));print(m," ",n," ",u)));}
quit
