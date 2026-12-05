\\ Written by an AI model (Claude); not read by a person. One program.
K=nfinit(y^2+1); ii=Mod(y,y^2+1);
R=[ii,-ii,13899*ii/1180,-13899*ii/1180,(32801640+191789801*ii)/194574601,(32801640-191789801*ii)/194574601];
nm=["t1","t1b","t2","t2b","t3","t3b"];
{forstep(t0=1,-1,-2,forsubset([6,4],v,my(w=Vec(v));
  if(w==[1,2,3,4]||w==[1,2,5,6]||w==[3,4,5,6],next);
  my(S=vector(4,k,R[w[k]]),del=prod(k=1,4,t0-S[k]));
  my(P=prod(j=1,3,S[4]-S[j]));my(E=vector(3,j,-del*P/(S[4]-S[j])));
  my(e=ellinit([0,-(E[1]+E[2]+E[3]),0,E[1]*E[2]+E[1]*E[3]+E[2]*E[3],-E[1]*E[2]*E[3]],K));
  my(X=del*P/(t0-S[4]));my(pt=[X,0]); my(r=ellordinate(e,X)); 
  print("t0 ",t0," ",vector(4,k,nm[w[k]]),"  tors ",elltors(e)[2],"  pt on curve: ",#r>0, "  rootno ",ellrootno(e))))}
quit
