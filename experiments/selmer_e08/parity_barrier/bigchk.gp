\\ Written by an AI model (Claude); not read by a person. One program.
\\ Formula vs ellrootno on random coprime opposite-parity ratios with m up to 10^7.
read("models.gp"); read("formula.gp");
cls=[E08,ELU,Ep,Epp]; fw=[wE08,wELU,wEp,wEpp];
setrand(20261204); bad=vector(4); tot=0;
{while(tot<1500, my(m=random(10^7)+2,n=random(m-1)+1);
  if(gcd(m,n)==1&&(m-n)%2==1, tot++;
    for(c=1,4,if(fw[c](m,n)!=ellrootno(ellminimalmodel(cls[c](m,n))),bad[c]++;print("miss ",c," ",[m,n])))));}
print("random ratios m<=10^7: ",tot,"  mismatches [E08,ELU,Ep,Epp] ",bad);
quit
