# Written by an AI model (reviewer z26), not read by a person; copied into the repository by the integrator I13 (run 13).
# z26: look for (m,n) with a non-degenerate rational point on C: y^2 = F0 F8 F4 and rank E_a = 1 (a control in a
# genuine rank-1 setting, which B2 did not find). Finder only.
from math import gcd, isqrt
import cypari2; P=cypari2.Pari(); P.allocatemem(2*10**9, silent=True)
M=90; UV=90
hits=[]
for m in range(2,M):
    for n in range(1,m):
        if gcd(m,n)!=1: continue
        S=m*m+n*n
        for v in range(2,UV):
            for u in range(1,v):
                if gcd(u,v)!=1: continue
                N=2*S*(u*u+v*v)*(m*m*v*v+n*n*u*u)*(n*n*v*v+m*m*u*u)
                r=isqrt(N)
                if r*r==N: hits.append((m,n,u,v))
print('hits',len(hits))
for (m,n,u,v) in hits:
    S=m*m+n*n; c=2*S*m*m*n*n
    e=[c,2*S*m**4,2*S*n**4]
    E=P.ellinit([0,sum(e),0,e[0]*e[1]+e[0]*e[2]+e[1]*e[2],e[0]*e[1]*e[2]])
    r=P.ellrank(E)
    print(m,n,'t=%d/%d'%(u,v),'ellrank',r[0],r[1], flush=True)
