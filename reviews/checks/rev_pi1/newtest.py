# REV_PI1 Part 2 (c): local class test with the two diagonal classes rho_1, rho_2 added to the fine class.
# Written with Claude (an AI model).  Derivation in rev_pi1.md section 2.3.  All conditions are reductions of integer
# identities, so they hold at every odd prime l; a vanishing argument is treated as "any value" (wildcard).
import numpy as np, sys, itertools
from math import gcd, isqrt
from sympy import factorint, primerange
_tab={}
CHECK=True      # in-code assertions of the sign independences (switch off for speed in large runs)
def tables(l):
    if l not in _tab:
        chi=np.full(l,-1,dtype=np.int64); sq=np.full(l,-1,dtype=np.int64)
        x=np.arange(l,dtype=np.int64); x2=(x*x)%l
        chi[x2]=1; chi[0]=0
        sq[x2[::-1]]=x[::-1]           # smallest root
        sq[0]=0
        _tab[l]=(chi,sq)
    return _tab[l]
def first_nonzero(*arrs):
    out=np.zeros_like(arrs[0])
    for a in arrs: out=np.where(out==0,a,out)
    return out
def local(l,r,s,sig=None,need=(1,2,3,4)):
    """per sigma in P^1(F_l) (or the given list of (u,v)): validity (all F_j squares or 0) and the invariants.
    returns dict of arrays: ok, D1..D4 (0 = wildcard), R1,R2, C1,C2 (combined invariants for l = 3 mod 8)"""
    chi,sq=tables(l); i2=pow(2,-1,l); c2=int(chi[2%l]); cm1=int(chi[l-1])
    if sig is None:
        u=np.concatenate([np.arange(l,dtype=np.int64),[1]]); v=np.concatenate([np.ones(l,dtype=np.int64),[0]])
    else:
        u=np.array([x[0]%l for x in sig],dtype=np.int64); v=np.array([x[1]%l for x in sig],dtype=np.int64)
    r%=l; s%=l
    s1=(r*r-s*s)%l; s2=(2*r*s)%l; a=(s1+s2)%l; b=(s1-s2)%l; N=(r*r+s*s)%l
    t1=(u*u-v*v)%l; t2=(2*u*v)%l; A=(t1+t2)%l; B=(t1-t2)%l
    Z={1:((a*t1)%l,(b*t2)%l),2:((b*t1)%l,(a*t2)%l),3:((A*s1)%l,(B*s2)%l),4:((B*s1)%l,(A*s2)%l)}
    M=(N*((u*u+v*v)%l))%l
    F={j:(Z[j][0]**2+Z[j][1]**2)%l for j in Z}
    ok=np.ones(len(u),dtype=bool); rt={}
    for j in F:
        if j in need: ok&=(chi[F[j]]>=0)
        rt[j]=np.where(chi[F[j]]>=0,sq[F[j]],0)
    out={'ok':ok,'u':u,'v':v}
    def Dval(j,e):   # chi(e r_j + Im Z_j)
        return chi[(e*rt[j]+Z[j][1])%l]
    for j in F:
        out['D%d'%j]=first_nonzero(Dval(j,1),cm1*Dval(j,-1))
    def Rval(j,k,e1,e2):   # chi(M + (e1 r_j - e2 r_k)/2)
        return chi[(M+(e1*rt[j]-e2*rt[k])*i2)%l]
    for nm,(j,k) in (('R1',(1,2)),('R2',(3,4))):
        out[nm]=first_nonzero(Rval(j,k,1,1),Rval(j,k,-1,-1),c2*Rval(j,k,1,-1),c2*Rval(j,k,-1,1))
    for nm,(j,k) in (('C1',(1,2)),('C2',(3,4))):
        prods=[Dval(j,e1)*Dval(k,e2)*Rval(j,k,e1,e2) for e1 in (1,-1) for e2 in (1,-1)]
        out[nm]=first_nonzero(*prods)
    # consistency of the sign-independence claims (self-check of the algebra on every call)
    if CHECK and l%8==1:
        for j in need:
            x,y=Dval(j,1),cm1*Dval(j,-1); assert np.all((x==0)|(y==0)|(x==y)|~ok)
    if CHECK and l%8 in (1,7):
        for (j,k) in [jk for jk in ((1,2),(3,4)) if jk[0] in need]:
            vals=[Rval(j,k,1,1),Rval(j,k,-1,-1),c2*Rval(j,k,1,-1),c2*Rval(j,k,-1,1)]
            for x in vals:
                for y in vals: assert np.all((x==0)|(y==0)|(x==y)|~ok)
    if CHECK and l%8==3:
        for (j,k) in [jk for jk in ((1,2),(3,4)) if jk[0] in need]:
            prods=[Dval(j,e1)*Dval(k,e2)*Rval(j,k,e1,e2) for e1 in (1,-1) for e2 in (1,-1)]
            for x in prods:
                for y in prods: assert np.all((x==0)|(y==0)|(x==y)|~ok)
    return out
def chis(n,l):
    n%=l
    return 0 if n==0 else (1 if pow(n,(l-1)//2,l)==1 else -1)
def predicted(l,d,rho):
    """predicted tuple for the class (d1..d4; rho1,rho2) at the prime l; entries None where the prime carries no condition"""
    d1,d2,d3,d4=d; r1,r2=rho; m=l%8
    P={k:None for k in ('D1','D2','D3','D4','R1','R2','C1','C2')}
    if m in (1,5):
        for j,dj in enumerate(d,1): P['D%d'%j]=chis(dj,l)
    if m in (1,7): P['R1']=chis(r1,l); P['R2']=chis(r2,l)
    if m==3:
        P['C1']=chis(d1*d2*r1,l)*(-1 if (d1-d2)%4 else 1)
        P['C2']=chis(d3*d4*r2,l)*(-1 if (d3-d4)%4 else 1)
    return P
def compatible(loc,idx,P):
    for k,pv in P.items():
        if pv is None or pv==0: continue          # no condition, or l divides the class (skipped, as in J2)
        x=int(loc[k][idx])
        if x!=0 and x!=pv: return False
    return True
KEYS=('D1','D2','D3','D4','R1','R2','C1','C2')
def achieved(loc,l,e1=True):
    """set of tuples (D3,D4,R1,R2,C1,C2) over valid sigma (with D1=D2=1 or wildcard at l = 1 mod 4 if e1); entries
    not meaningful at this residue of l are set to 0"""
    m=l%8; ok=loc['ok'].copy()
    if e1 and m in (1,5): ok&=(loc['D1']>=0)&(loc['D2']>=0)
    use={'D3':m in (1,5),'D4':m in (1,5),'R1':m in (1,7),'R2':m in (1,7),'C1':m==3,'C2':m==3}
    cols=[np.where(ok,loc[k],9) if use[k] else np.zeros_like(loc[k]) for k in ('D3','D4','R1','R2','C1','C2')]
    S=set(zip(*[c[ok].tolist() for c in cols]))
    return S
def cls(n):
    f=factorint(abs(n)); c=1
    for p,e in f.items():
        if e%2: c*=p
    return c
def candidates(r,s):
    s1=r*r-s*s; s2=2*r*s; a=s1+s2; b=s1-s2; N=r*r+s*s
    fN=factorint(N); fa=factorint(abs(a)); fb=factorint(abs(b))
    fr={}
    for x in (r,s,r-s,r+s):
        for p,e in factorint(x).items(): fr[p]=fr.get(p,0)+e
    Pd=sorted(p for p in fr if p%8 in (1,7))                                  # primes allowed in d3, d4 (J1)
    P1=sorted(set([p for p in fN if p%8==1]+[p for p,e in fr.items() if p%4==1 and e>=2]))       # rho_1
    P2=sorted(set([p for p in fN]+[p for f in (fa,fb) for p,e in f.items() if p%8==1 and e>=2])) # rho_2
    return Pd,P1,P2,fN
def assign3(primes):
    for t in itertools.product((0,1,2),repeat=len(primes)):
        x=y=1
        for p,c in zip(primes,t):
            if c==1: x*=p
            elif c==2: y*=p
        yield x,y
def rho_cands(P1,P2):
    allp=sorted(set(P1)|set(P2)); out=[]
    for t in itertools.product((0,1,2),repeat=len(allp)):
        x=y=1; good=True
        for p,c in zip(allp,t):
            if c==1:
                if p not in P1: good=False;break
                x*=p
            elif c==2:
                if p not in P2: good=False;break
                y*=p
        if good: out.append((x,y))
    return out
