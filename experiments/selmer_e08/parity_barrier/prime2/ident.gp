\\ Written by an AI model (Claude); not read by a person. One program.
\\ Test Q-isomorphism (equal reduced minimal models) of the four classes with explicit full-2-torsion models.
\\ Lt(r,d) is the quadratic twist by d of y^2=(x-r1)(x-r2)(x-r3).
read("models.gp");
Lt(r,d)=ellinit([0,-d*(r[1]+r[2]+r[3]),0,d^2*(r[1]*r[2]+r[1]*r[3]+r[2]*r[3]),-d^3*r[1]*r[2]*r[3]]);
mm(e)=ellminimalmodel(e)[1..5];
bad=vector(3);cnt=0;
{for(m=2,80,for(n=1,m-1,if(gcd(m,n)==1&&(m-n)%2,cnt++;
 my(a=m^2-n^2,b=m^2+n^2,M=m+n,N=m-n, R=[0,a^2,b^2], DR=[0,-m^2,n^2]);
 if(mm(E08(m,n))!=mm(Lt(R,1)),bad[1]++);
 if(mm(ELU(m,n))!=mm(Lt(R,-1)),bad[2]++);
 if(mm(Ep(m,n))!=mm(Lt(DR,2*a*b)),bad[3]++))));}
print("pairs ",cnt," failures [E08=L, ELU=L^(-1), Ep=D^(2ab)]: ",bad);
quit
