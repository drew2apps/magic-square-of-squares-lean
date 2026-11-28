# Written by an AI model (reviewer z26), not read by a person; copied into the repository by the integrator I13 (run 13).
# z26: direct search for rational points t = u/v of C: y^2 = F0 F8 F4 at the four ratios, 0 <= u <= v <= H, gcd 1
# (t -> -t, 1/t are symmetries of C). Condition: N = 2S(u^2+v^2)(m^2v^2+n^2u^2)(n^2v^2+m^2u^2) a square.
import numpy as np, sys
from math import gcd, isqrt
H=int(sys.argv[1]) if len(sys.argv)>1 else 3000
PR=[101,103,107,109,113,127,131,137,139,149]
for (m,n) in [(223,167),(609,200),(809,409),(195,28)]:
    S=m*m+n*n
    u=np.arange(0,H+1,dtype=np.int64)
    found=[]
    for v in range(1,H+1):
        uu=u[:v+1]
        mask=np.ones(len(uu),dtype=bool)
        for p in PR:
            qr=np.zeros(p,dtype=bool); qr[(np.arange(p)**2)%p]=True
            a=(2*S)%p; b=(uu*uu+v*v)%p; c1=((m*m%p)*(v*v%p)+(n*n%p)*(uu*uu%p))%p; c2=((n*n%p)*(v*v%p)+(m*m%p)*(uu*uu%p))%p
            r=(a*b%p)*(c1*c2%p)%p
            mask&=qr[r]
        for x in uu[mask]:
            x=int(x)
            if gcd(x,v)!=1: continue
            N=2*S*(x*x+v*v)*(m*m*v*v+n*n*x*x)*(n*n*v*v+m*m*x*x)
            if isqrt(N)**2==N: found.append((x,v))
    print((m,n),'points of C with t=u/v, 0<=u<=v<=%d:'%H, found, flush=True)
