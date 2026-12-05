\\ Written by an AI model (Claude); not read by a person. One program.
\\ Joint distribution of the four root numbers (closed forms in formula.gp) on ratios with gcd 1, opposite parity,
\\ 4 | mn and the edge-norm law (every prime = 5 mod 8 divides m^2+n^2 to an even power), m <= MM.
MM=1500;
read("formula.gp");
edge(m,n)={my(b=m^2+n^2);foreach(oddprimes(b),p,if(p%8==5&&valuation(b,p)%2,return(0)));1};
ok(m,n)=gcd(m,n)==1&&(m-n)%2==1&&(m*n)%4==0&&edge(m,n);
signs(m,n)=[wE08(m,n),wELU(m,n),wEp(m,n),wEpp(m,n)];
cnt=vector(16); tot=0; pc=vector(15);
addone(w)={my(k=1);for(i=1,4,if(w[i]==-1,k+=1<<(i-1)));cnt[k]++;for(S=1,15,my(pr=1);for(i=1,4,if(bittest(S,i-1),pr*=w[i]));pc[S]+=pr)};
for(m=2,MM,for(n=1,m-1,if(ok(m,n),tot++;addone(signs(m,n)))));
print("admissible ratios m<=",MM,": ",tot);
for(k=1,16,print("minus-sign bits (E08,ELU,Ep,Epp) ",binary(k-1),": ",cnt[k],"  share ",round(cnt[k]*10000./tot)/10000.));
print("mean of the product over each subset S (S as bit mask 1..15): ",vector(15,S,round(pc[S]*1000./tot)/1000.));
quit
