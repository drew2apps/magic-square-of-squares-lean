\ Written by an AI model (Claude); not read by a person.
ok=1;forstep(m=2,60,1,for(n=1,m-1,if(gcd(m,n)==1&&(m-n)%2==1, E1=ellinit(ellfromeqn(y^2-(m^2+n^2*x^2)*(n^2+m^2*x^2))); a=m^2-n^2;b=m^2+n^2;E2=ellinit([0,-(a^2+b^2),0,a^2*b^2,0]); forprime(p=3,200,if((m*n*a*b)%p!=0, if(ellap(E1,p)!=ellap(E2,p),ok=0;print("differ ",m," ",n," at ",p);break))))));print("same a_p for all m<=60: ",ok);
