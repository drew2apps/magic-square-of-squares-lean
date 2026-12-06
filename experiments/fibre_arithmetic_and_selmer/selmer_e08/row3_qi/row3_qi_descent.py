# Written by an AI model (Claude); not read by a person. Computed by this one program; not independently checked.
# Written by an AI model (Claude); not read by a person. Computed by this one program; not independently checked.
# Refined (Q(i)) descent for y^2 = 2*G1*G2*G3, class d given on argv. Uses local conditions at split primes only.
import sys, itertools
from fractions import Fraction
N=40
THETA=[(0,1,1),(0,13899,1180),(32801640,191789801,194574601)]   # (A,B,D): (A+B i)/D
gens={1:[],2:[],3:[]}
for l in open('row3_qi_gens.txt'):
    if not l.startswith('G'): continue
    _,j,a,b=l.split(); gens[int(j)].append((int(a),int(b)))
def vp(n,p):
    if n==0: return 10**9
    v=0
    while n%p==0: n//=p; v+=1
    return v
def cls(n,p,prec=None):
    # square class (vbit, ubit) of an integer n known exactly or mod p^prec
    v=vp(n,p)
    if prec is not None and v>=prec: return None
    u=(n//p**v)%p
    return (v&1, 0 if pow(u,(p-1)//2,p)==1 else 1)
def sqrtm1(p,N):
    PN=p**N; r=next(x for x in range(2,p) if pow(x,2,p)==p-1)
    for _ in range(7): r=(r - (r*r+1)*pow(2*r,-1,PN))%PN
    assert (r*r+1)%PN==0; return r
def emb(a,b,iota,p): return (a+b*iota)%p**N
def addc(c1,c2): return (c1[0]^c2[0],c1[1]^c2[1])
def local_image(p,depth=8):
    iota=sqrtm1(p,N); PN=p**N
    lin=[]   # six roots as (num mod p^N , D)
    for (A,B,D) in THETA:
        for s in (1,-1): lin.append(((A+s*B*iota)%PN, D))
    img=set()
    def rec_aff(x0,k,d):
        cs=[]; und=[]
        for idx,(num,D) in enumerate(lin):
            vD=vp(D,p); val=(D*x0-num)%PN; prec=k+vD
            c=cls(val,p,prec) if vp(val,p)<=prec-1 else None
            if c is None: und.append(idx); cs.append(None)
            else: cs.append(addc(c,cls(D,p)))
        if not und or d==0:
            opts=[[c] if c is not None else [(0,0),(0,1),(1,0),(1,1)] for c in cs]
            for combo in itertools.product(*opts): img.add(tuple(combo))
            return
        for t in range(p): rec_aff(x0+t*p**k,k+1,d-1)
    def rec_inf(u0,k,d):
        cs=[]; und=[]
        for idx,(num,D) in enumerate(lin):
            vn=vp(num,p) if num else N
            val=(D-num*u0)%PN; prec=k+vn
            c=cls(val,p,prec) if vp(val,p)<=prec-1 else None
            if c is None: und.append(idx); cs.append(None)
            else: cs.append(addc(c,cls(D,p)))
        if not und or d==0:
            opts=[[c] if c is not None else [(0,0),(0,1),(1,0),(1,1)] for c in cs]
            for combo in itertools.product(*opts): img.add(tuple(combo))
            return
        for t in range(p): rec_inf(u0+t*p**k,k+1,d-1)
    for t in range(p): rec_aff(t,1,depth)
    for t in range(p): rec_inf(t*p,2,depth)
    # common unit factor (b or a in Z_p^*): add (0,1) to all six
    full=set()
    for v in img:
        full.add(v); full.add(tuple(addc(c,(0,1)) for c in v))
    return full
def gen_cls(g,p,iota):
    a,b=g
    return [cls(emb(a,b,iota,p),p), cls(emb(a,-b,iota,p),p)]

def gcls_inert(re,im,q,prec=None):
    # class of re+im*i in Q_q(i)^*/squares, q inert; re,im integers (exact unless prec)
    v=min(vp(re,q),vp(im,q))
    if prec is not None and v>=prec: return None
    r=(re//q**v)%q; m=(im//q**v)%q
    n=(r*r+m*m)%q
    return (v&1, 0 if pow(n,(q-1)//2,q)==1 else 1)
def local_image_inert(q,depth=6):
    img=set(); Q=q**N
    def rec(x0,k,d,inf):
        cs=[]
        for (A,B,D) in THETA:
            if not inf:
                re=(D*x0-A); im=-B; prec=k+vp(D,q)
                # value known mod q^prec in the real part only; imaginary part exact
                vre=vp(re%q**prec,q) if re%q**prec else prec
                v=min(vre,vp(im,q))
                c=None if v>=prec and vp(im,q)>=prec else None
                if v<prec:
                    rr=re%q**prec
                    c=gcls_inert(rr if v<vp(im,q) or rr%q**prec else 0, im, q) if True else None
                    c=gcls_inert(rr, im, q, prec)
                cs.append(None if c is None else addc(c,(vp(D,q)&1,0)))
            else:
                # 1 - theta*u = (D - (A+Bi)u)/D, u in u0 + q^k Z_q
                re=D-A*x0; im=-B*x0; prec=k+min(vp(A,q) if A else N, vp(B,q) if B else N)
                c=gcls_inert(re%q**prec if re%q**prec else 0, im%q**prec if im%q**prec else 0, q, prec) if (re%q**prec or im%q**prec) else None
                cs.append(None if c is None else addc(c,(vp(D,q)&1,0)))
        if all(c is not None for c in cs) or d==0:
            opts=[[c] if c is not None else [(0,0),(0,1),(1,0),(1,1)] for c in cs]
            for combo in itertools.product(*opts): img.add(tuple(combo))
            return
        for t in range(q): rec(x0+t*q**k,k+1,d-1,inf)
    for t in range(q): rec(t,1,depth,False)
    for t in range(q): rec(t*q,2,depth,True)
    return img
INERT=[3,7,23,59,79,887]

# ---- 2-adic: K_2 = Q_2(i), pi = 1+i ----
def canon(a,b):
    b2=b%4; a2=(a-(b-b2))%8; return (a2,b2)
def gmul(x,y): return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])
UNITS=[(a,b) for a in range(8) for b in range(4) if (a+b)%2==1]
UNITS=sorted(set(canon(*u) for u in UNITS))
SQ=sorted(set(canon(*gmul(u,u)) for u in UNITS))
COS={}
for u in UNITS:
    key=min(canon(*gmul(u,s_)) for s_ in SQ)
    COS.setdefault(key,len(COS)); COS[canon(*u)]=None
COSID={}
for u in UNITS:
    key=min(canon(*gmul(u,s_)) for s_ in SQ); COSID[canon(*u)]=key
KEYS=sorted(set(COSID.values())); KID={k:i for i,k in enumerate(KEYS)}
assert len(KEYS)==8, (len(KEYS),len(SQ))
def vpi(re,im):
    v=0
    while re or im:
        if (re+im)%2: return v,(re,im)
        re,im=(re+im)//2,(im-re)//2   # divide by (1+i)
        v+=1
    return 10**9,(0,0)
def cls2(re,im,prec2=None):
    # class of re+im*i ; if prec2 given, value known only mod 2^prec2 (both parts)
    if re==0 and im==0: return None
    v,u=vpi(re,im)
    if prec2 is not None and v+5>2*prec2: return None
    return (v&1)*8+KID[COSID[canon(*u)]]
# linear coordinates on U/U^2 (dim 3)
ckey=lambda u: COSID[canon(*u)]
one=ckey((1,0)); coord={one:0}; frontier=[(1,0)]
basis_u=[]
for g in UNITS:
    if ckey(g) in coord: continue
    bi=len(basis_u); basis_u.append(g)
    new={}
    for k_,c in list(coord.items()):
        # find a rep with key k_
        rep=next(u for u in UNITS if ckey(u)==k_)
        new[ckey(gmul(rep,g))]=c|(1<<bi)
    coord.update(new)
assert len(coord)==8
def cls2(re,im,prec2=None):
    if re==0 and im==0: return None
    v,u=vpi(re,im)
    if prec2 is not None and v+5>2*prec2: return None
    c=(v&1)*8+coord[ckey(u)]
    return ((c>>3)&1,(c>>2)&1),((c>>1)&1,c&1)
def local_image_2(depth=12):
    img=set()
    def rec(x0,k,dd,inf):
        cs=[]
        for (A,B,D) in THETA:
            if not inf: re=D*x0-A; im=-B; prec=k+vp(D,2)
            else:
                re=D-A*x0; im=-B*x0; prec=k+min(vp(A,2) if A else 99, vp(B,2) if B else 99)
            c=cls2(re,im,prec)
            cs.append(c)
        if all(c is not None for c in cs) or dd==0:
            allc=[((a,b),(c_,e)) for a in (0,1) for b in (0,1) for c_ in (0,1) for e in (0,1)]
            opts=[[c] if c is not None else allc for c in cs]
            for combo in itertools.product(*opts): img.add(tuple(combo))
            return
        for t in range(2): rec(x0+t*2**k,k+1,dd-1,inf)
    for t in range(2): rec(t,1,depth,False)
    for t in range(2): rec(2*t,2,depth,True)
    # common unit b in Z_2^*: classes of 1,3,5,7 (and v-shift none)
    us=[cls2(m,0) for m in (1,3,5,7)]
    full=set()
    for v in img:
        for uc in us:
            full.add(tuple((addc(c[0],uc[0]),addc(c[1],uc[1])) for c in v))
    return full
d=tuple(int(z) for z in sys.argv[1:4])
SPLIT=[5,13,17,29,37,41,113,373,38713]
# per-j candidate exponent vectors satisfying the norm condition N(delta_j) = d_j mod squares
def norm(g): return g[0]**2+g[1]**2
def cands(j):
    G=gens[j]; out=[]
    from sympy import factorint
    for e in itertools.product((0,1),repeat=len(G)): pass
    return None
# linear algebra instead: build norm-condition matrix and enumerate solutions
import numpy as np
from sympy import factorint
def solutions(j,dj):
    G=gens[j]; n=len(G)
    primes=sorted({q for g in G for q,e in factorint(norm(g)).items()} | set(factorint(dj)))
    rows=[]; rhs=[]
    for q in primes:
        rows.append([factorint(norm(g)).get(q,0)&1 for g in G]); rhs.append(vp(dj,q)&1)
    # brute force over n bits is 2^26: too big; do Gaussian elimination
    A=np.array(rows,dtype=np.uint8); b=np.array(rhs,dtype=np.uint8)
    M=np.concatenate([A,b[:,None]],axis=1)%2; piv=[]; r=0
    for c in range(n):
        pr=next((i for i in range(r,len(M)) if M[i,c]),None)
        if pr is None: continue
        M[[r,pr]]=M[[pr,r]]
        for i in range(len(M)):
            if i!=r and M[i,c]: M[i]^=M[r]
        piv.append(c); r+=1
    if any(M[i,n] and not M[i,:n].any() for i in range(len(M))): return None
    free=[c for c in range(n) if c not in piv]
    part=np.zeros(n,dtype=np.uint8)
    for i,c in enumerate(piv): part[c]=M[i,n]
    basis=[]
    for f in free:
        v=np.zeros(n,dtype=np.uint8); v[f]=1
        for i,c in enumerate(piv): v[c]=M[i,f]
        basis.append(v)
    return part,basis
sols={j:solutions(j,d[j-1]) for j in (1,2,3)}
for j in (1,2,3): print("j",j,"affine dim",len(sols[j][1]))
# local vectors: for each p, each j: 4 bits from (sigma1 class, sigma2 class)
def enc(c): return c[0]*2+c[1]
def vec_bits(j,expv,p,iota,gc):
    acc=[(0,0),(0,0)]
    for k,e in enumerate(expv):
        if e: acc=[addc(acc[0],gc[k][0]),addc(acc[1],gc[k][1])]
    return enc(acc[0])*4+enc(acc[1])
allowed={}; gcls={}
for p in SPLIT:
    iota=sqrtm1(p,N)
    img=local_image(p, 8 if p<1000 else 2)
    allowed[p]=set(sum(enc(v[2*j])*4+enc(v[2*j+1]) << (4*j) for j in range(3)) for v in img)
    for j in (1,2,3): gcls[(p,j)]=[gen_cls(g,p,iota) for g in gens[j]]
    print("p",p,"local image size",len(allowed[p]),"of 4096",flush=True)
for q in INERT:
    img=local_image_inert(q, 6 if q<100 else 2)
    allowed[q]=set(sum(enc(v[j])*4 << (4*j) for j in range(3)) for v in img)
    for j in (1,2,3): gcls[(q,j)]=[[gcls_inert(g[0],g[1],q),(0,0)] for g in gens[j]]
    print("q",q,"inert local image size",len(allowed[q]),"of 64",flush=True)
img=local_image_2()
allowed[2]=set(sum((enc(v[j][0])*4+enc(v[j][1])) << (4*j) for j in range(3)) for v in img)
for j in (1,2,3): gcls[(2,j)]=[list(cls2(g[0],g[1])) for g in gens[j]]
print("2-adic local image size",len(allowed[2]),"of 4096",flush=True)
PR=SPLIT+INERT+[2]
# enumerate each j's affine space with its local vector (concatenated over primes)
def enum(j):
    part,basis=sols[j]; out={}
    for bits in itertools.product((0,1),repeat=len(basis)):
        v=part.copy()
        for b_,bb in zip(bits,basis):
            if b_: v^=bb
        key=tuple(vec_bits(j,v,p,None,gcls[(p,j)]) for p in PR)
        out.setdefault(key,0); out[key]+=1
    return out
E={j:enum(j) for j in (1,2,3)}
for j in (1,2,3): print("j",j,"distinct local signatures",len(E[j]),flush=True)
K={j:np.array(list(E[j].keys()),dtype=np.int64) for j in (1,2,3)}
C={j:np.array(list(E[j].values()),dtype=np.int64) for j in (1,2,3)}
ok=np.ones((len(K[1]),len(K[2])),dtype=bool)
for i,p in enumerate(PR):
    tab=np.zeros(256,dtype=bool)
    for a in allowed[p]: tab[a&255]=True
    ok&=tab[K[1][:,i][:,None] | (K[2][:,i][None,:]<<4)]
pairs=np.argwhere(ok); print("surviving (j1,j2) signature pairs:",len(pairs),flush=True)
surv=0; tabs=[]
for p in PR:
    t=np.zeros(4096,dtype=bool)
    for a in allowed[p]: t[a]=True
    tabs.append(t)
for a,b in pairs:
    m=np.ones(len(K[3]),dtype=bool)
    for i,p in enumerate(PR):
        m&=tabs[i][K[1][a,i] | (K[2][b,i]<<4) | (K[3][:,i]<<8)]
    surv+=int(C[1][a]*C[2][b]*(C[3][m].sum()))
    for c3 in np.nonzero(m)[0]: print('SURVSIG',[int(K[1][a,i])|int(K[2][b,i])<<4|int(K[3][c3,i])<<8 for i in range(len(PR))])
print("class",d,"refined candidates surviving split-prime local conditions:",surv)
# sanity: class vector of the known point (a,b)=(13899,1180) must lie in every local image
import os; PTS=[]; a,b=int(os.environ.get("PA","13899")),int(os.environ.get("PB","1180"))
from fractions import Fraction
for i,p in enumerate(PR):
    vec=0
    for j,(A,B,D) in enumerate(THETA):
        re=D*a-A*b; im=-B*b   # D*A_j(a,b) as Gaussian integer
        if p==2:
            c=cls2(re,im); vec|=(enc(c[0])*4+enc(c[1]))<<(4*j); continue
        if p in SPLIT:
            io=sqrtm1(p,N); c1=addc(cls((re+im*io)%p**N,p),cls(D,p)); c2=addc(cls((re-im*io)%p**N,p),cls(D,p))
            vec|=(enc(c1)*4+enc(c2))<<(4*j)
        else:
            c=addc(gcls_inert(re,im,p),(vp(D,p)&1,0)); vec|=(enc(c)*4)<<(4*j)
    print("known point in local image at",p,":",vec in allowed[p]); PTS.append(vec)

print('POINTSIG',PTS)
