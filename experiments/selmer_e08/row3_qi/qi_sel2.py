# Written by an AI model (Claude); not read by a person. One program; not independently checked.
# Full 2-descent over K = Q(i) for E: Y^2 = (X-e1)(X-e2)(X-e3), e_j in K.  Prints dim Sel^2(E/K) and rank bound.
import sys, random
from fractions import Fraction as F
from math import gcd
from sympy import factorint
N=40
# ---- Gaussian rationals as (Fraction re, Fraction im)
def gm(x,y): return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])
def gs(x,y): return (x[0]-y[0], x[1]-y[1])
def ginv(x):
    n=x[0]**2+x[1]**2; return (x[0]/n, -x[1]/n)
def conj(x): return (x[0],-x[1])
def to_abD(z):
    D=1
    for q in (z[0],z[1]): D=D*q.denominator//gcd(D,q.denominator)
    return int(z[0]*D), int(z[1]*D), D
def vp(n,p):
    if n==0: return 10**9
    v=0
    while n%p==0: n//=p; v+=1
    return v
# ---- local square classes (as XOR-able ints)
def cls_p(n,p):
    v=vp(n,p); u=(n//p**v)%p
    return ((v&1)<<1) | (0 if pow(u,(p-1)//2,p)==1 else 1)
def cls_inert(a,b,q):
    v=min(vp(a,q),vp(b,q)); r=(a//q**v)%q; m=(b//q**v)%q; n=(r*r+m*m)%q
    return ((v&1)<<1) | (0 if pow(n,(q-1)//2,q)==1 else 1)
def canon(a,b):
    b2=b%4; return ((a-(b-b2))%8, b2)
def gmi(x,y): return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])
UNITS=sorted(set(canon(a,b) for a in range(8) for b in range(4) if (a+b)%2))
SQ=sorted(set(canon(*gmi(u,u)) for u in UNITS))
ck=lambda u: min(canon(*gmi(canon(*u),s)) for s in SQ)
coord={ck((1,0)):0}; nb=0
for g in UNITS:
    if ck(g) in coord: continue
    new={}
    for kk,c in list(coord.items()):
        rep=next(u for u in UNITS if ck(u)==kk); new[ck(gmi(rep,g))]=c|(1<<nb)
    coord.update(new); nb+=1
assert len(coord)==8
def vpi(re,im):
    v=0
    while (re+im)%2==0:
        re,im=(re+im)//2,(im-re)//2; v+=1
    return v,(re,im)
def cls_2(a,b):
    v,u=vpi(a,b); return ((v&1)<<3)|coord[ck(u)]
def sqrtm1(p):
    PN=p**N
    if p<10**6: r=next(x for x in range(2,p) if pow(x,2,p)==p-1)
    else:
        while True:
            g=random.randrange(2,p); r=pow(g,(p-1)//4,p)
            if r*r%p==p-1: break
    for _ in range(8): r=(r-(r*r+1)*pow(2*r,-1,PN))%PN
    return r
def gauss_gen(p):
    # pi=a+bi with a^2+b^2=p via Euclid on (p, sqrt(-1) mod p)
    r=sqrtm1(p)%p; a,b=p,r
    import math
    while b*b>p: a,b=b,a%b
    c=math.isqrt(p-b*b); assert b*b+c*c==p; return (b,c)
class Place:
    def __init__(s,kind,p,iota=None): s.kind,s.p,s.iota=kind,p,iota
    def dim(s): return 4 if s.kind=='2' else 2
    def cls(s,z):
        a,b,D=to_abD(z)
        if s.kind=='s':
            val=(a+b*s.iota)%s.p**N; assert val!=0
            return cls_p(val,s.p)^cls_p(D,s.p)
        if s.kind=='i': return cls_inert(a,b,s.p)^((vp(D,s.p)&1)<<1)
        return cls_2(a,b)^cls_2(D,0)
    def rnd(s,e=None):
        p=s.p; mode=random.random()
        def u():
            if s.kind=='s': return (F(random.randrange(1,p**6)),F(0))
            return (F(random.randrange(p**6)),F(random.randrange(p**6)))
        if mode<0.5 and e is not None:
            k=random.randrange(0,14); ej=random.choice(e); uu=u()
            k=random.randrange(-20,30); sc=F(p)**k
            return (ej[0]+uu[0]*sc, ej[1]+uu[1]*sc)
        k=random.randrange(0,14); uu=u()
        return (uu[0]/p**k, uu[1]/p**k)
def F2rank(rows):
    rows=[r for r in rows if r]; piv={}
    for r in rows:
        while r:
            h=r.bit_length()-1
            if h in piv: r^=piv[h]
            else: piv[h]=r; break
    return len(piv), piv
def reduce(r,piv):
    while r:
        h=r.bit_length()-1
        if h in piv: r^=piv[h]
        else: break
    return r
def selmer_dim(e, extra_primes=()):
    e=[(F(x[0]),F(x[1])) for x in e]
    S={2}|set(extra_primes)
    stuff=[gs(e[i],e[j]) for i in range(3) for j in range(3) if i!=j]+list(e)
    for z in stuff:
        a,b,D=to_abD(z)
        if a==0 and b==0: continue
        for q in list(factorint(a*a+b*b))+list(factorint(D)): S.add(q)
    S.discard(1); S.discard(0)
    places=[]; gens=[(F(0),F(1)),(F(1),F(1))]
    for p in sorted(S):
        if p==2: places.append(Place('2',2))
        elif p%4==3: places.append(Place('i',p)); gens.append((F(p),F(0)))
        else:
            io=sqrtm1(p); places+= [Place('s',p,io),Place('s',p,(-io)%p**N)]
            a,b=gauss_gen(p); gens+= [(F(a),F(b)),(F(a),F(-b))]
    n=len(gens)
    # global map: bit layout: x = (alpha exps n bits, beta exps n bits)
    cons=[]
    for v in places:
        d=v.dim()
        gc=[v.cls(g) for g in gens]
        # local image W_v
        def dvec(x):
            c=[v.cls(gs(x,ej)) for ej in e]
            if c[0]^c[1]^c[2]: return None
            return c[0] | (c[1]<<d)
        W=[]
        T=[(gm(gs(e[0],e[1]),gs(e[0],e[2])), gs(e[0],e[1])), (gs(e[1],e[0]), gm(gs(e[1],e[0]),gs(e[1],e[2])))]
        for t1,t2 in T: W.append(v.cls(t1)|(v.cls(t2)<<d))
        rk,piv=F2rank(W); tries=0
        while rk<d and tries<60000:
            x=v.rnd(e); tries+=1
            if any(x==ej for ej in e): continue
            w=dvec(x)
            if w is not None: W.append(w); rk,piv=F2rank(W)
        if rk!=d: print("WARNING image dim",rk,"target",d,"at",v.kind,v.p); 
        # condition: projection of M x into complement of W is zero -> build linear functionals
        # basis of local space 2d bits; functionals = annihilator of W
        ann=[]
        for f in range(1,1<<(2*d)):
            if all(bin(f&w).count('1')%2==0 for w in W): ann.append(f)
        rka,pa=F2rank(ann)
        for f in pa.values():
            row=0
            for k in range(n):
                if bin(f & gc[k]).count('1')%2: row|=1<<k          # alpha part: first d bits
                if bin(f & (gc[k]<<d)).count('1')%2: row|=1<<(n+k)  # beta part
            cons.append(row)
    rk,_=F2rank(cons)
    return 2*n-rk, len(places), n
if __name__=="__main__":
    pass
