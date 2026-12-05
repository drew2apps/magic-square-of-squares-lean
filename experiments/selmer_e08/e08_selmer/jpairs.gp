\\ Written by an AI model (Claude); not read by a person.
F=vector(5);N=["F0","F8","FL","FU","F4"];
F[1]=r^2+x^2; F[2]=1+r^2*x^2; F[3]=(r+1)^2*(x-1)^2+(r-1)^2*(x+1)^2; F[4]=(r-1)^2*(x-1)^2+(r+1)^2*(x+1)^2; F[5]=2*(r^2+1)*(x^2+1);
J=List();
for(i=1,5,for(j=i+1,5, e=ellfromeqn(y^2-F[i]*F[j]); E=ellinit(e); jj=factor(numerator(E.j))[,1]; d=poldegree(numerator(E.j),r); dd=poldegree(denominator(E.j),r); print(N[i],"*",N[j],": deg_r num ",d," den ",dd, "  const? ",d==0&&dd==0); listput(J,E.j)));
\\ coincidences among the 10 j's
for(a=1,10,for(b=a+1,10,if(J[a]==J[b],print("equal j: ",a," ",b))));
