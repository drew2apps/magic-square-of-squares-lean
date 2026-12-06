\\ Written by an AI model (Claude); not read by a person. One program (PARI/GP ellrank, 2-descent upper bounds).
MM=120;
\\ For admissible ratios (gcd 1, m-n odd, 4 | mn, edge-norm law), the 2-descent rank upper bound of each of the
\\ four generic-rank-0 quotients. A ratio is "2-descent closed on X" when X's upper bound is 0.
read("formula.gp");
Lt(r,d)=ellinit([0,-d*(r[1]+r[2]+r[3]),0,d^2*(r[1]*r[2]+r[1]*r[3]+r[2]*r[3]),-d^3*r[1]*r[2]*r[3]]);
Kc(m,n)={my(b=m^2+n^2,c=m*n,d=2*b*c);ellinit([0,-4*c*d,0,b^2*d^2,0])};
edge(m,n)={my(b=m^2+n^2);foreach(oddprimes(b),p,if(p%8==5&&valuation(b,p)%2,return(0)));1};
curves(m,n)={my(a=m^2-n^2,b=m^2+n^2);[Lt([0,a^2,b^2],1),Lt([0,a^2,b^2],-1),Lt([0,-m^2,n^2],2*a*b),Kc(m,n)]};
ub(e)={my(E=ellminimalmodel(e),r=ellrank(E));r[2]};
{for(m=2,MM,for(n=1,m-1,if(gcd(m,n)==1&&(m-n)%2&&(m*n)%4==0&&edge(m,n),
  my(C=curves(m,n),u=vector(4,i,ub(C[i])));print(m," ",n," ",u))));}
quit
