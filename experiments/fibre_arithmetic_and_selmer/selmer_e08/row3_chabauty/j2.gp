\\ Written by an AI model (Claude); not read by a person.
th1=I; th2=13899*I/1180; th3=(32801640+191789801*I)/194574601;
R=[th1,conj(th1),th2,conj(th2),th3,conj(th3)]; nm=["t1","t1b","t2","t2b","t3","t3b"];
jq(S)=my(e=vector(3,k,-1/(S[4]-S[k])));my(E=ellinit([0,-(e[1]+e[2]+e[3]),0,e[1]*e[2]+e[1]*e[3]+e[2]*e[3],-e[1]*e[2]*e[3]]));E.j;
{forsubset([6,4],v, my(S=vector(4,k,R[v[k]]));my(j=jq(S));
  print(vector(4,k,nm[v[k]]),"  realj? ",imag(j)==0,"  j=",if(imag(j)==0,factor(j),"(complex)")))}
