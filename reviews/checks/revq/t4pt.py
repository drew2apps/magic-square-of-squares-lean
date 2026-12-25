# Written with Claude (an AI model) for this project. REVQ task 4: inv_2 Gamma1 at sampled 2-adic points (exact rationals).
import random, math
from fractions import Fraction as Fr
P=80; MOD=2**P
def v2(x):
    if x==0: return 10**9
    x=Fr(x); n,d=x.numerator,x.denominator; v=0
    while n%2==0: n//=2; v+=1
    while d%2==0: d//=2; v-=1
    return v
def unit_mod(x,prec=P):
    x=Fr(x); v=v2(x); y=x/Fr(2)**v
    return (y.numerator*pow(y.denominator,-1,2**prec))%2**prec
def sqrt2(x):
    # x in Q_2 square; return 2-adic sqrt as (v, unit mod 2^(P-3))
    v=v2(x); assert v%2==0; u=unit_mod(x); assert u%8==1
    r=1
    for _ in range(100):
        # Newton on r^2=u mod 2^P, keep r odd
        r=(r+u*pow(r,-1,MOD))*pow(2,-1,MOD) if False else r
        break
    # bit-by-bit
    r=1
    for j in range(3,P-1):
        if (r*r-u)%(2**(j+1)): r+=2**(j-1)
    assert (r*r-u)%(2**(P-2))==0
    return (v//2, r%(2**(P-3)))
def issq(x):
    v=v2(x)
    if v%2: return False
    return unit_mod(x)%8==1
def hil(a,b):  # a,b given as (v,u) with u odd int; return 0/1
    (al,u),(be,w)=a,b
    eps=lambda t:((t-1)//2)%2
    om=lambda t:((t*t-1)//8)%2
    u%=8; w%=8
    return (eps(u)*eps(w)+al*om(w)+be*om(u))%2
def vu(x): return (v2(x), unit_mod(x)%8)
def mulvu(a,b): return (a[0]+b[0],(a[1]*b[1])%8)
def gm(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def flag(pi): return ((1 if pi[0]%8 in (3,5) else 0)+(1 if pi[1]%8==4 else 0))%2
def inv_gamma1(pi,tau,sg,sign):
    T=gm(pi,gm(tau,tau)); S=gm(pi,gm(sg,sg))
    s1,s2=T; t1,t2=S
    A,B=t1+t2,t1-t2
    X3,Y3=A*s1,B*s2; X4,Y4=B*s1,A*s2
    Z1=(s1*t1+s2*t1, s1*t2-s2*t2); Z2=(s1*t1-s2*t1, s1*t2+s2*t2)
    F=[X3*X3+Y3*Y3, X4*X4+Y4*Y4, Z1[0]**2+Z1[1]**2, Z2[0]**2+Z2[1]**2]
    if not all(issq(f) for f in F) or s1*s2==0: return None
    vy,uy=sqrt2(F[0]); y3=Fr(sign)*Fr(2)**vy*uy  # approximation of y3 with relative precision P-3
    yp=y3+Y3
    if yp==0 or v2(yp)>vy+P-10: 
        # use X3^2/(y3-Y3)
        yp=Fr(X3*X3)/(y3-Y3)
    if v2(yp)>vy+P-20: return 'prec'
    a=vu(y3); b=mulvu(vu(y3),vu(yp))
    two=(1,1)
    inv=(hil(two,a)+hil(vu(s1*s2),b)+hil(two,vu(s1)))%2
    return inv
if __name__=='__main__':
    random.seed(11)
    pis=[]
    for a0 in range(-15,16,2):
        for b0 in range(-16,17,4):
            k=a0*a0+b0*b0
            if b0==0: continue
            from sympy import factorint
            fk=factorint(k)
            if all(p%8==1 and e==1 for p,e in fk.items()) and k>1: pis.append((a0,b0))
    print('pis',len(pis), sorted(set(((a%8),(b%8)) for a,b in pis)))
    tot=0;bad=0;prec=0;byflag={}
    for pi in pis[:24]:
        fl=flag(pi); vals=set()
        n=0
        for _ in range(4000):
            # random 2-adic points: tau=(r,s), sigma=(u,w) rational integers with random 2-power structure
            def rnd():
                e=random.randint(0,12)
                return random.randint(-2**16,2**16)*2**random.choice([0,0,0,1,2,3,5,e])
            tau=(rnd(),rnd()); sg=(rnd(),rnd())
            if tau==(0,0) or sg==(0,0): continue
            for sign in (1,-1):
                r=inv_gamma1(pi,tau,sg,sign)
                if r is None: continue
                if r=='prec': prec+=1; continue
                n+=1; vals.add(r)
                if r!=fl: bad+=1
        tot+=n; byflag[pi]=(fl,vals,n)
    for pi,v in byflag.items(): print(pi,v)
    print('points',tot,'mismatch with flag',bad,'precision-skipped',prec)
