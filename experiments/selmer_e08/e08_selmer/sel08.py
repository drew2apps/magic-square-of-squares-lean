# Written by an AI model (Claude); not read by a person.
# 2-Selmer group of E_08: y^2 = x(x-A)(x-B), A=(m^2-n^2)^2, B=(m^2+n^2)^2, over Q.
# Local images by p-adic sampling; one program.
import random, sys
from math import gcd
from sympy import factorint
def vp(x,p):
    v=0
    while x%p==0: x//=p; v+=1
    return v
def leg(u,p): return pow(u%p,(p-1)//2,p)==1
def cls(num,den,p):
    # class of num/den in Qp*/Qp*^2 as tuple of bits
    v=vp(num,p)-vp(den,p)
    u=num//p**vp(num,p)*den//p**vp(den,p) if False else None
    nu=num//p**vp(num,p); de=den//p**vp(den,p)
    if p==2:
        u=(nu*de)%8
        return (v%2, 1 if u%4==3 else 0, 1 if u in (3,5) else 0)
    return (v%2, 0 if leg(nu*de,p) else 1)
def issq(num,den,p):
    if num==0: return False
    c=cls(num,den,p); return all(x==0 for x in c)
def rank2(vs):
    rows=[int(''.join(map(str,v)),2) for v in vs]; r=0; piv=[]
    basis=[]
    for x in rows:
        for b in basis: x=min(x,x^b)
        if x: basis.append(x)
    return len(basis), basis
def local_image(A,B,p,target,rng):
    pts=[]
    # torsion-ish exact points: use x in Q via p-adic sampling
    tries=0
    vA,vB=vp(A,p),vp(B,p); K=max(vA,vB,vp(B-A,p))+4
    while True:
        tries+=1
        if tries>200000: raise Exception('local image short at %d'%p)
        k=rng.randint(-6,K+4)
        u=rng.randrange(1,p**(K+8))
        if u%p==0: continue
        # also sample near roots
        r=rng.random()
        if r<0.3: num,den=(u*p**k,1) if k>=0 else (u,p**(-k))
        elif r<0.6:
            e=(A if r<0.45 else B); num,den=(e+u*p**k,1) if k>=0 else (e*p**(-k)+u,p**(-k))
        else:
            num,den=(u*p**k,1) if k>=0 else (u,p**(-k))
        f=num*(num-A*den)*(num-B*den)*den  # f(x)*den^4
        if f==0: continue
        if not issq(f,1,p): continue
        c=cls(num,den,p)+cls(num-A*den,den,p)
        pts.append(c)
        d,_=rank2(pts)
        if d>=target: return [tuple(x) for x in pts]
def selmer(m,n,seed=1):
    rng=random.Random(seed)
    a=m*m-n*n; b=m*m+n*n; c=2*m*n
    A,B=a*a,b*b
    S=sorted(set([2])|set(factorint(abs(a*b*c)).keys()))
    gens=[-1]+S
    N=len(gens); dim=2*N
    cons=[]  # list of linear functionals (as int bitmasks over 2N vars)
    # real place: d1>0 -> exponent of -1 in d1 is 0
    cons.append(1<<(dim-1))
    for p in S:
        t=3 if p==2 else 2
        W=local_image(A,B,p,t,rng)
        L=len(cls(1,1,p))
        # local coords of each generator
        gc=[cls(g if g>0 else g,1,p) if g>0 else cls(-1,1,p) for g in gens]
        # vector space F2^(2L); W basis
        d,Wb=rank2(W)
        # annihilator: functionals f on F2^(2L) with f(w)=0
        ann=[]
        for f in range(1,1<<(2*L)):
            if all(bin(f&w).count('1')%2==0 for w in Wb): ann.append(f)
        da,_=rank2([[int(x) for x in format(f,'0%db'%(2*L))] for f in ann])
        assert da==2*L-d
        for f in ann:
            # pull back: var j in d1 (j<N) contributes local vec (gc[j],0); var N+j -> (0,gc[j])
            mask=0
            for j in range(N):
                v1=int(''.join(map(str,gc[j]+tuple([0]*L))),2)
                v2=int(''.join(map(str,tuple([0]*L)+gc[j])),2)
                if bin(f&v1).count('1')%2: mask|=1<<(dim-1-j)
                if bin(f&v2).count('1')%2: mask|=1<<(dim-1-(N+j))
            cons.append(mask)
    r,_=rank2([[int(x) for x in format(cc,'0%db'%dim)] for cc in cons])
    return dim-r, S
if __name__=='__main__':
    m,n=int(sys.argv[1]),int(sys.argv[2])
    print(selmer(m,n))
