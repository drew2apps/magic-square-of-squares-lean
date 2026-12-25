# Own Cassels-pairing evaluator for y^2=(x-e1)(x-e2)(x-e3), written from the definition (Cassels 1998 style):
# <a,b> = prod_v prod_i (H_i(P_v), b_{perm[i]})_v, H_i = tangent form at a rational point of the quadric of C_a omitting z_i.
# C_a: x - e_i = a_i z_i^2.  Local points by search over rational x.  Written by REV2_WK (an AI model).
import random, math
import cypari2
P = cypari2.Pari(); P.allocatemem(2*10**8, silent=True) if hasattr(P,'allocatemem') else None
from sympy import factorint, primerange, isprime
from fractions import Fraction as F

def sqf(n):
    n=int(n); s=-1 if n<0 else 1; r=1
    for p,e in factorint(abs(n)).items():
        if e%2: r*=p
    return s*r
def vp(x,p):
    x=F(x)
    if x==0: return 10**9
    v=0; a,b=x.numerator,x.denominator
    while a%p==0: a//=p; v+=1
    while b%p==0: b//=p; v-=1
    return v
def unitpart(x,p):
    x=F(x); v=vp(x,p); return x/F(p)**v if v>=0 else x*F(p)**(-v)
def is_sq_Qp(x,p):
    x=F(x)
    if x==0: return True
    if p==0: return x>0
    v=vp(x,p)
    if v%2: return False
    u=unitpart(x,p)
    if p==2:
        num,den=u.numerator,u.denominator
        return (num*den)%8==1
    num,den=u.numerator%p,u.denominator%p
    return pow(num*den,(p-1)//2,p)==1
def hilb_rat(x,y,p):
    return int(P.hilbert(P(str(F(x))),P(str(F(y))),p)) if p else (-1 if (x<0 and y<0) else 1)

class Curve:
    def __init__(s,e): s.e=[int(t) for t in e]
    def badprimes(s,extra=()):
        N=1
        for i in range(3):
            for j in range(i+1,3): N*=abs(s.e[i]-s.e[j])
        ps=set(factorint(N).keys())|{2}|set(extra)
        return sorted(ps)

def local_point(e,a,p,tries=4000,rng=random):
    """rational x with x-e_i in a_i*Q_p^2 for all i (p=0: real)."""
    if p==0:
        for x in [F(t) for t in range(-10**6,10**6,997)]+[F(max(e)+1+t) for t in range(5)]:
            if all((x-e[i])*a[i]>0 for i in range(3)): return x
        # search near roots
        for t in range(1,200):
            for x in [F(ei)+F(1,t) for ei in e]+[F(ei)-F(1,t) for ei in e]:
                if all(x!=e[i] and (x-e[i])*a[i]>0 for i in range(3)): return x
        return None
    for it in range(tries):
        v=rng.randint(-8,8); u=rng.randint(1,p**6)
        if u%p==0: continue
        base = F(0) if rng.random()<0.4 else F(e[rng.randrange(3)])
        x=base+F(p)**v*u*(1 if rng.random()<0.5 else -1)
        if any(x==ei for ei in e): continue
        if all(is_sq_Qp((x-e[i])/a[i],p) for i in range(3)): return x
    return None

def conic_point(c0,c1,c2):
    """rational point of c0 X0^2 + c1 X1^2 + c2 X2^2 = 0 via qfsolve; integers."""
    M=P.matrix(3,3,[c0,0,0,0,c1,0,0,0,c2])
    r=P.qfsolve(M)
    if str(P.type(r))!='t_COL': return None
    return [int(r[0]),int(r[1]),int(r[2])]

def tangents(e,a):
    """H_i for i=0,1,2 as coefficient vectors over (z0,z1,z2,z3). Quadric omitting z_i:
       a_j z_j^2 - a_l z_l^2 - (e_l - e_j) z0^2 = 0  (from e_j + a_j z_j^2 = e_l + a_l z_l^2)."""
    H=[]
    for i in range(3):
        j,l=[t for t in range(3) if t!=i]
        pt=conic_point(-(e[l]-e[j]),a[j],-a[l])   # order (z0,zj,zl)
        if pt is None: return None
        R0,Rj,Rl=pt
        h=[0,0,0,0]
        h[0]=-(e[l]-e[j])*R0; h[1+j]=a[j]*Rj; h[1+l]=-a[l]*Rl
        H.append(h)
    return H

def padic(x,p,prec): return P(str(F(x)))+P('O(%d^%d)'%(p,prec))

def local_factor(e,a,b,H,p,perm,x=None,prec=60):
    if x is None: x=local_point(e,a,p)
    if x is None: return None
    if p==0:
        z=[math.sqrt(float((x-e[i])/a[i])) for i in range(3)]
        out=1
        for i in range(3):
            val=H[i][0]+sum(H[i][1+t]*z[t] for t in range(3))
            if b[perm[i]]<0 and val<0: out=-out
        return out
    z=[P.sqrt(padic((x-e[i])/a[i],p,prec)) for i in range(3)]
    # random sign choices
    z=[zz*random.choice([1,-1]) for zz in z]
    out=1
    for i in range(3):
        val=H[i][0]+sum(H[i][1+t]*z[t] for t in range(3))
        if P.valuation(val,p)>prec-20: return None
        out*=int(P.hilbert(val,b[perm[i]],p))
    return out

def pairing(e,a,b,perm=(0,1,2),extra=(),reps=2,smallq=60):
    H=tangents(e,a)
    if H is None: return None,'noconic'
    ps=set(Curve(e).badprimes())|set(extra)
    for t in list(a)+list(b)+[c for h in H for c in h if c]:
        ps|=set(factorint(abs(int(t))).keys()) if abs(int(t))>1 else set()
    ps|=set(primerange(3,smallq))
    tot=1; info={}
    for p in sorted(int(q) for q in ps)+[0]:
        vals=set()
        for r in range(reps):
            f=local_factor(e,a,b,H,p,perm)
            if f is None: return None,('nolocal',p)
            vals.add(f)
        if len(vals)>1: return None,('nonconst',p)
        f=vals.pop(); info[p]=f; tot*=f
    return tot,info

def kummer(e,pt):
    x,y=F(pt[0]),F(pt[1])
    c=[x-e[i] for i in range(3)]
    for i in range(3):
        if c[i]==0:
            j,l=[t for t in range(3) if t!=i]; c[i]=c[j]*c[l]
    return tuple(sqf(int((ci.numerator*ci.denominator))) for ci in c)
