# REV_PI1 extension, item 1: rho test alone (B), program's fine-class test (A), and the JOINT test on (d3,d4,rho_1,rho_2) (J).
# Written with Claude (an AI model).  Conventions as in census.py / newtest.py; a prime dividing a class is skipped for it.
#   l = 1 mod 8: D3~chi(d3), D4~chi(d4), R1~chi(rho1), R2~chi(rho2) on ONE sigma;  l = 5: D3, D4;  l = 7: R1, R2;
#   l = 3 mod 8: C1 ~ chi(rho1), C2 ~ chi(d3 d4 rho2) (-1)^[d3 != d4 mod 4].   (e = 1: d1 = d2 = 1 throughout.)
import sys, time, itertools
import numpy as np
sys.path.insert(0,'<workspace>/rev_pi1')
import newtest
from newtest import *
newtest.CHECK=False
fn=sys.argv[1]; lo=int(sys.argv[2]); hi=int(sys.argv[3]); LMAX=int(sys.argv[4])
fib=[tuple(map(int,x.split()[:2])) for x in open(fn) if x.strip() and x[0]!='#'][lo:hi]
primes=list(primerange(3,LMAX))
def ok1(x,pv): return pv==0 or x==0 or x==pv
def assign_matrix(primes_,allowed=None):
    """all assignments of the primes to class 1 / class 2 / neither; allowed[p] = set of permitted codes"""
    if len(primes_)==0: return np.zeros((1,0),dtype=np.int8)
    opts=[(0,1,2) if allowed is None else tuple(sorted(allowed[p])) for p in primes_]
    M=np.array(list(itertools.product(*opts)),dtype=np.int8).reshape(-1,len(primes_))
    return M
def chars(M,code,cp):
    """product over primes assigned 'code' of cp[prime index] (cp in {-1,0,1})"""
    if M.shape[1]==0: return np.ones(M.shape[0],dtype=np.int64)
    return np.prod(np.where(M==code,cp[None,:],1),axis=1).astype(np.int64)
t0=time.time(); res=[]
for (r,s) in fib:
    Pd,P1,P2,fN=candidates(r,s)
    MA=assign_matrix(Pd)
    allp=sorted(set(P1)|set(P2)); allowed={p:{0}|({1} if p in P1 else set())|({2} if p in P2 else set()) for p in allp}
    MB=assign_matrix(allp,allowed)
    nA,nB=MA.shape[0],MB.shape[0]
    # d3, d4 mod 4 for the sign at l = 3 mod 8
    m4=np.array([p%4 for p in Pd],dtype=np.int64)
    d3m=np.prod(np.where(MA==1,m4[None,:],1),axis=1)%4 if len(Pd) else np.ones(nA,dtype=np.int64)
    d4m=np.prod(np.where(MA==2,m4[None,:],1),axis=1)%4 if len(Pd) else np.ones(nA,dtype=np.int64)
    sgn=np.where(d3m==d4m,1,-1)
    aA=np.ones(nA,dtype=bool); aB=np.ones(nB,dtype=bool); aJ=np.ones((nA,nB),dtype=bool)
    LA=LB=LJ=None
    for l in primes:
        m=l%8
        loc=local(l,r,s); S=achieved(loc,l)
        cpA=np.array([chis(p,l) for p in Pd],dtype=np.int64); cpB=np.array([chis(p,l) for p in allp],dtype=np.int64)
        c3=chars(MA,1,cpA); c4=chars(MA,2,cpA); q1=chars(MB,1,cpB); q2=chars(MB,2,cpB)
        if m in (1,5):
            TA=np.zeros((3,3),dtype=bool); SS=set((t[0],t[1]) for t in S)
            for p3 in (-1,1):
                for p4 in (-1,1): TA[p3+1,p4+1]=any(ok1(x,p3) and ok1(y,p4) for (x,y) in SS)
            TA[1,:]=True; TA[:,1]=True
            okA=TA[c3+1,c4+1]
            aA&=okA
        else: okA=None
        if m in (1,7):
            TB=np.zeros((3,3),dtype=bool); SS=set((t[2],t[3]) for t in S)
            for p1 in (-1,1):
                for p2 in (-1,1): TB[p1+1,p2+1]=any(ok1(x,p1) and ok1(y,p2) for (x,y) in SS)
            TB[1,:]=True; TB[:,1]=True
            aB&=TB[q1+1,q2+1]
        elif m==3:
            T1=np.zeros(3,dtype=bool); SS=set(t[4] for t in S)
            for p1 in (-1,1): T1[p1+1]=any(ok1(x,p1) for x in SS)
            T1[1]=True
            aB&=(T1[q1+1])|(q2==0)
        else:
            if not S: aB[:]=False
        # joint
        if aJ.any():
            if m==1:
                TJ=np.zeros((3,3,3,3),dtype=bool)
                for p3,p4,p1,p2 in itertools.product((-1,1),repeat=4):
                    TJ[p3+1,p4+1,p1+1,p2+1]=any(ok1(t[0],p3) and ok1(t[1],p4) and ok1(t[2],p1) and ok1(t[3],p2) for t in S)
                skip=((c3==0)|(c4==0))[:,None]|((q1==0)|(q2==0))[None,:]
                aJ&=TJ[(c3+1)[:,None],(c4+1)[:,None],(q1+1)[None,:],(q2+1)[None,:]]|skip
            elif m==5:
                aJ&=(okA[:,None])|(((q1==0)|(q2==0))[None,:])
            elif m==7:
                skip=((c3==0)|(c4==0))[:,None]|((q1==0)|(q2==0))[None,:]
                aJ&=(TB[q1+1,q2+1])[None,:]|skip
            else:
                T2=np.zeros((3,3),dtype=bool); SS=set((t[4],t[5]) for t in S)
                for p1 in (-1,1):
                    for p2 in (-1,1): T2[p1+1,p2+1]=any(ok1(x,p1) and ok1(y,p2) for (x,y) in SS)
                pa=c3*c4*sgn                      # 0 if l | d3 d4
                c2=pa[:,None]*q2[None,:]
                skip=(pa==0)[:,None]|((q1==0)|(q2==0))[None,:]
                aJ&=T2[np.broadcast_to((q1+1)[None,:],c2.shape),c2+1]|skip
            if not aJ.any(): LJ=l
        if LA is None and not aA.any(): LA=l
        if LB is None and not aB.any(): LB=l
        if LA is not None and LB is not None and LJ is not None: break
    surv=[]
    if aJ.any():
        ii,jj=np.nonzero(aJ)
        for i,j in list(zip(ii,jj))[:6]:
            d3=d4=1
            for p,c in zip(Pd,MA[i]):
                if c==1: d3*=p
                elif c==2: d4*=p
            x1=x2=1
            for p,c in zip(allp,MB[j]):
                if c==1: x1*=p
                elif c==2: x2*=p
            surv.append((d3,d4,x1,x2))
    res.append((r,s,nA,nB,LA,LB,LJ,int(aA.sum()),int(aB.sum()),int(aJ.sum())))
    print(r,s,'candA',nA,'candB',nB,'joint',nA*nB,'| A dies at',LA,'| B dies at',LB,'| J dies at',LJ,'| survivors A',int(aA.sum()),'B',int(aB.sum()),'J',int(aJ.sum()),surv if surv else '',flush=True)
n=len(res)
def stat(k):
    v=sorted(x[k] for x in res if x[k] is not None)
    return 'excluded %d of %d, last prime max %s median %s'%(len(v),n,v[-1] if v else None,v[len(v)//2] if v else None)
print('SUMMARY',fn.split('/')[-1],lo,hi,'LMAX',LMAX,'| A:',stat(4),'candidates',sum(x[2] for x in res),'| B:',stat(5),'candidates',sum(x[3] for x in res),
      '| J:',stat(6),'candidates',sum(x[2]*x[3] for x in res),'| seconds %.0f'%(time.time()-t0))
