\\ Written by an AI model (Claude); not read by a person. One program.
G1=t^2+1; G2=1392400*t^2+193182201; G3=194574601*t^2-65603280*t+194574601;
qe(Q,t0)=my(E=ellinit(ellfromeqn(y^2-Q)));E;
{for(k=1,3,my(Q=[2*G1*G2,G1*G3,2*G2*G3][k]);
 my(L=ellfromeqn(y^2-subst(Q,t,x)));my(E=ellinit(L));E=ellinit(ellminimalmodel(E));
 print(k," cond? tors ",elltors(E)[2]," rank ",ellrank(E)[1..3]))}
