\\ Written by an AI model (Claude); not read by a person. One program (PARI/GP).
\\ (1) PARI's local root number at 2 vs the hand-proved values (E08, ELU, E'), and the conjectured E'' value.
\\ (2) E'' over Q_2 depends only on r = m/n; table of w_2(E''(r,1)) by v2(r) and the odd part of r mod 16.
read("models.gp"); read("formula.gp");
Lt(r,d)=ellinit([0,-d*(r[1]+r[2]+r[3]),0,d^2*(r[1]*r[2]+r[1]*r[3]+r[2]*r[3]),-d^3*r[1]*r[2]*r[3]]);
Kc(m,n)={my(b=m^2+n^2,c=m*n,d=2*b*c);ellinit([0,-4*c*d,0,b^2*d^2,0])};
h08(m,n)=if(valuation(m*n,2)==1,1,-1);
hLU(m,n)=-1;
hP(m,n)=1;
hPP(m,n)=w2Epp(m,n);
bad=vector(4);cnt=0;cnt4=0;
{for(m=2,150,for(n=1,m-1,if(gcd(m,n)==1&&(m-n)%2,cnt++;
 my(a=m^2-n^2,b=m^2+n^2);
 if(ellrootno(Lt([0,a^2,b^2],1),2)!=h08(m,n),bad[1]++);
 if(ellrootno(Lt([0,a^2,b^2],-1),2)!=hLU(m,n),bad[2]++);
 if((m*n)%4==0,cnt4++;if(ellrootno(Lt([0,-m^2,n^2],2*a*b),2)!=hP(m,n),bad[3]++));
 if(ellrootno(Kc(m,n),2)!=hPP(m,n),bad[4]++))));}
print("ratios ",cnt," (4|mn: ",cnt4,")  local w2 mismatches [E08 all, ELU all, Ep 4|mn, Epp all]: ",bad);
\\ also E' at v2(mn)=1:
b1=0;c1=0;{for(m=2,150,for(n=1,m-1,if(gcd(m,n)==1&&(m-n)%2&&valuation(m*n,2)==1,c1++;my(a=m^2-n^2,b=m^2+n^2);if(ellrootno(Lt([0,-m^2,n^2],2*a*b),2)!=1,b1++))));}
print("E' with v2(mn)=1: ",c1," ratios, mismatches vs +1: ",b1);
\\ (2) r-table for E'': r = 2^e * u, u odd; check that w_2 depends only on (e mod 2, u mod 8)
setrand(7);tb=Map();clash=0;tot=0;
{for(e=1,24,forstep(u=1,2^10-1,2,for(rep=1,3,my(uu=u+2^10*random(2^20),r=2^e*uu,w=ellrootno(Kc(r,1),2),key=[e%2,uu%8]);tot++;
  if(mapisdefined(tb,key),if(mapget(tb,key)!=w,clash++),mapput(tb,key,w)))));}
print("E'' table points ",tot," ; clashes with a function of (v2(r) mod 2, odd part mod 8): ",clash);
print(Mat(tb));
quit
