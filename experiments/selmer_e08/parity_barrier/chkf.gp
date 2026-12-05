\\ Written by an AI model (Claude); not read by a person. One program.
MMAX=300;
read("models.gp"); read("formula.gp");
cls=[E08,ELU,Ep,Epp]; fw=[wE08,wELU,wEp,wEpp];
bad=vector(4); tot=0;
{for(m=2,MMAX,for(n=1,m-1,if(gcd(m,n)==1&&(m-n)%2==1,tot++;
  for(c=1,4,if(fw[c](m,n)!=ellrootno(ellminimalmodel(cls[c](m,n))),bad[c]++;if(bad[c]<4,print("miss c=",c," ",[m,n])))))));}
print("ratios ",tot,"  mismatches per class [E08,ELU,Ep,Epp] ",bad);
quit
