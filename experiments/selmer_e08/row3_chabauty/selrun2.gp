\\ Written by an AI model (Claude); not read by a person.
default(parisize,"1G");
read("sel.gp");
R=[ii,-ii,13899*ii/1180,-13899*ii/1180,(32801640+191789801*ii)/194574601,(32801640-191789801*ii)/194574601];
nm=["t1","t1b","t2","t2b","t3","t3b"];
quartE(w,t0)=my(S=vector(4,k,R[w[k]]),del=prod(k=1,4,t0-S[k]),P=prod(j=1,3,S[4]-S[j]));vector(3,j,-del*P/(S[4]-S[j]));
{one(w,t0)=my(t=getwalltime(),r=selmer(quartE(w,t0)));
  print("t0 ",t0," ",vector(4,k,nm[w[k]]),"  rank bound ",r[1],"   (#S places ",r[2],", ",(getwalltime()-t)\1000,"s)");}
one([1,3,4,5],-1); one([1,2,3,5],-1); one([1,3,4,6],1); one([2,3,4,6],-1); one([2,3,4,6],1);
quit
