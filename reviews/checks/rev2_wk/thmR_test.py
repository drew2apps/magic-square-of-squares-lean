# Independent end-to-end test of Theorem R (and of its extension to the one-diagonal fibre C3, C4, C5 only):
# sample local points of the tau-fibre at each relevant prime, record the local f-classes [Z3 Z4], then for every
# squarefree f built from the relevant primes that lies in all local images at 2, at l | s1^2+s2^2 and at q | f,
# check prod_{p|k} (f/p)_4 = +1.  REV2_WK (an AI model).
import sys; sys.path.insert(0,"<workspace>/conductor/next/rev2_wk")
import random, math, json, time, itertools
from fractions import Fraction as F
from sympy import factorint, sqrt_mod, primerange
from cas import is_sq_Qp, sqf, vp
seed=int(sys.argv[1]); random.seed(seed); klist=[int(x) for x in sys.argv[2].split(',')]
NF=int(sys.argv[3]); MODE=sys.argv[4]  # 'full' (C1..C5) or 'v34' (C3,C4,C5)
TL=float(sys.argv[5]) if len(sys.argv)>5 else 250
def gauss_prime(p):
    for a in range(1,int(p**0.5)+1):
        b2=p-a*a; b=int(round(b2**0.5))
        if b*b==b2: return (a,b) if a%2 else (b,a)
def gmul(x,y): return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])
SQ16=set()
for a in range(16):
    for b in range(16):
        if (a+b)%2==1: SQ16.add(((a*a-b*b)%16,(2*a*b)%16))
def is_sq_K2(X,Y):
    if X==0 and Y==0: return True
    v=0
    while (X-Y)%2==0:
        X,Y=(X+Y)//2,(Y-X)//2; v+=1
    if v%2: return False
    return (X%16,Y%16) in SQ16
def forms(s1,s2,k,t1,t2):
    n=s1*s1+s2*s2; w=t1*t1+t2*t2
    C1=n*w+2*s1*s2*(t1*t1-t2*t2); C2=n*w-2*s1*s2*(t1*t1-t2*t2)
    C3=n*w+2*t1*t2*(s1*s1-s2*s2); C4=n*w-2*t1*t2*(s1*s1-s2*s2); C5=k*w
    return [C1,C2,C3,C4,C5] if MODE=='full' else [C3,C4,C5]
def Z34(s1,s2,t1,t2):
    Z3=(s1*(t1+t2), s2*(t1-t2)); Z4=(s1*(t1-t2), s2*(t1+t2)); return gmul(Z3,Z4)
def fclass(X,Y,l,iota=None,M=40):
    if l==2:
        for f in (1,3,2,6):
            if is_sq_K2(X*f,Y*f): return f
        return None
    if l%4==3:
        return vp(X*X+Y*Y,l)//2%2
    z=(X+iota*Y)%(l**M)
    if z==0: return None
    v=0
    while z%l==0: z//=l; v+=1
    return (v%2, pow(z%l,(l-1)//2,l))
def q4(a,p):
    t=pow(a%p,(p-1)//4,p); return 1 if t==1 else (-1 if t==p-1 else None)
def rand_t(l):
    if l>150 and random.random()<0.7:
        r=random.randrange(l); a=1+l*random.randint(-l**3,l**3); b=r+l*random.randint(-l**3,l**3)
        if random.random()<0.5: a,b=b,a
        return a,b
    j=random.choice([0,0,0,1,2,3]); a=random.randint(-l**4,l**4); b=random.randint(-l**4,l**4)*l**j
    if random.random()<0.5: a,b=b,a
    return a,b
NT=[0]; LEM=[]; t0=time.time(); done=0; viol=0; npass=0; stats=[]
while done<NF and time.time()-t0<TL:
    k=random.choice(klist); ps=list(factorint(k).keys()); pi=(1,0)
    for p in ps: pi=gmul(pi,gauss_prime(p))
    tau=(random.randint(-12,12),random.randint(1,12))
    if math.gcd(*tau)!=1: continue
    T=gmul(pi,gmul(tau,tau)); g=math.gcd(*T); s1,s2=T[0]//g,T[1]//g
    if s1*s2==0: continue
    Nn=s1*s1+s2*s2
    Lp=sorted(set(factorint(Nn).keys()))
    Qp=sorted(set(q for q in factorint(abs(s1*s2)).keys() if q!=2))
    Op=[q for q in primerange(3,40) if q not in Lp and q not in Qp][:6]   # other primes (f may not use them, test it)
    Op+= [q for q in factorint(abs(s1*s1-s2*s2)).keys() if q<3000 and q not in Op and q not in Lp and q not in Qp and q!=2]
    rel=[2]+Lp+Qp+Op
    img={}
    for l in rel:
        iota=int(sqrt_mod(-1,l**40)) if (l%4==1) else None
        S=set(); tries=0; hits=0
        while tries<(30000 if l>150 else 6000) and hits<400:
            tries+=1; t1,t2=rand_t(l)
            if t1==0 and t2==0: continue
            if all(is_sq_Qp(c,l) for c in forms(s1,s2,k,t1,t2)):
                X,Y=Z34(s1,s2,t1,t2); c=fclass(X,Y,l,iota)
                if c is not None: S.add(c); hits+=1
        img[l]=(S,iota,hits)
    Op=[l for l in Op if img[l][2]>0]
    if any(img[l][2]==0 for l in [2]+Lp+Qp):
        print('no local point found at', [l for l in rel if img[l][2]==0], 'k',k,'tau',tau,flush=True); done+=1; continue
    # odd primes allowed in f: those q in rel whose image contains an odd-valuation class
    def odd_ok(q):
        S=img[q][0]
        return any((c==1) if q%4==3 else (c[0]==1) for c in S)
    allowed=[q for q in Qp+Op+Lp if odd_ok(q)]
    nf=0
    for r in range(len(allowed)+1):
        for sub in itertools.combinations(allowed,r):
            for sgn in (1,-1):
                f=sgn*math.prod(sub)
                ok=True
                for l in [2]+Lp+list(sub):
                    S,iota,_=img[l]
                    if l==2: cl=sqf(f) if False else None
                    # class of rational f at l
                    if l==2:
                        fo=f
                        cand=[c for c in (1,3,2,6) if is_sq_K2(fo*c,0)]
                        if not (set(cand)&S): ok=False;break
                    elif l%4==3:
                        if (vp(f,l)%2) not in S: ok=False;break
                    else:
                        if fclass(f,0,l,iota) not in S: ok=False;break
                if not ok: continue
                nf+=1; npass+=1; NT[0]+= (abs(f)>1)
                Q=math.prod(q4(f,p) for p in ps)
                if Q!=1:
                    viol+=1; print('VIOLATION',json.dumps(dict(k=k,tau=tau,s=(s1,s2),f=f,Q=Q)),flush=True)
    LEM.append(dict(img2=sorted(img[2][0]),imgL=sorted({c for l in Lp for c in img[l][0]}),oddq=[(q,q%8) for q in Qp if odd_ok(q) and s1%q==0]))
    stats.append(dict(k=k,tau=tau,allowed=allowed,npass=nf,outside=[q for q in allowed if q in Op]))
    done+=1
print(json.dumps(dict(mode=MODE,fibres=done,f_passing=npass,nontrivial_f=NT[0],violations=viol)))
print('fibres where an odd prime outside s1s2 and s1^2+s2^2 was allowed in f:',sum(1 for s in stats if s['outside']))
print('sample:',stats[:5])

print('lemma (a): 2-adic f-images seen:', sorted({str(x['img2']) for x in LEM}))
print('lemma (b,c): images at l | s1^2+s2^2 seen:', sorted({str(x['imgL']) for x in LEM}))
print('lemma (d): (q, q mod 8) for odd q | s1 with odd v_q(f) admissible:', sorted({t for x in LEM for t in x['oddq']}))
