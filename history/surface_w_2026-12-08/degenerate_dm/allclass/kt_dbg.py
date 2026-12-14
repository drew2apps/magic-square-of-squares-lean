# Written with Claude (an AI model). Debug helper.
import cypari2
pari = cypari2.Pari(); pari.allocatemem(1500*10**6)
pari('read("killtest.gp")')
pari('P=hpoints(2,1); Qt=P[1][1]; r=2;s=1;d=-7; s1=r^2-s^2; s2=2*r*s; dq=poldegree(Qt,x)')
print(pari('D=lcm(vector(dq+1,k,denominator(content(polcoef(lift(Qt),k-1,x)))))'), pari('QX=lift(D^dq*subst(Qt,x,x/D))'))
print(pari('R1=rnfequation(a^2+1, QX, 1)'))
print(pari('pol2=R1[1]; k1=R1[3]; aK=Mod(lift(R1[2]),pol2); XK=Mod(x,pol2)-k1*aK; Zint=d*(s1^2*D^4 - s2^2*XK^4)'))
print(pari('rel=x^2 - subst(lift(Zint),x,y)'))
print(pari('R2=rnfequation(subst(pol2,x,y), rel, 1)'))
