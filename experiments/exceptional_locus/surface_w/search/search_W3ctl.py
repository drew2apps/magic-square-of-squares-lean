# Written with Claude (an AI model). Family W, larger box: exact τ,σ components; corner values sieved modulo 8 primes
# (quadratic-residue tables), survivors checked exactly with Python integers. Degenerate cases (I1=0, I2=0, I1=±I2)
# dropped when they hold modulo all 8 primes.
import numpy as np, sys, json, time
from math import isqrt
R=int(sys.argv[1]); P=int(sys.argv[2])
primes=[1000003,1000033,1000037,1000039,1000081,1000099,1000117,1000121]
qr=[]
for p in primes:
    t=np.zeros(p,dtype=bool); t[(np.arange(p,dtype=np.int64)**2)%p]=True; qr.append(t)
taus=np.array([(r,s) for r in range(1,R+1) for s in range(0,r+1)],dtype=np.int64)
r=taus[:,0]; s=taus[:,1]; Nt=r*r+s*s
def exact(rr,ss,p,q):
    x,y=rr*p-ss*q, rr*q+ss*p; x2,y2=rr*p+ss*q, ss*p-rr*q
    N=(rr*rr+ss*ss)*(p*p+q*q); I1=4*x*y*(x*x-y*y); I2=4*x2*y2*(x2*x2-y2*y2)
    if I1==0 or I2==0 or I1==I2 or I1==-I2: return False
    return all(v>=0 and isqrt(v)**2==v for v in (4*N*N+2*(I1+I2),4*N*N-2*(I1+I2),4*N*N+2*(I1-I2),4*N*N-2*(I1-I2)))
t0=time.time(); survivors=0; found=[]
for p_ in range(1,P+1):
  for q_ in range(0,p_+1):
    x=r*p_-s*q_; y=r*q_+s*p_; x2=r*p_+s*q_; y2=s*p_-r*q_
    keep=np.ones(len(r),dtype=bool); deg=np.ones(len(r),dtype=bool)
    for pr,t in zip(primes,qr):
        idx=np.nonzero(keep)[0]
        if len(idx)==0: break
        X=x[idx]%pr; Y=y[idx]%pr; X2=x2[idx]%pr; Y2=y2[idx]%pr
        Nm=(Nt[idx]%pr)*((p_*p_+q_*q_)%pr)%pr
        I1=(4*X*Y%pr)*((X*X-Y*Y)%pr)%pr; I2=(4*X2*Y2%pr)*((X2*X2-Y2*Y2)%pr)%pr
        M=4*Nm*Nm%pr; A=(I1+I2)%pr; B=(I1-I2)%pr
        ok=t[(M+2*A)%pr]&t[(M-2*A)%pr]&t[(M+2*B)%pr]&t[(M-2*B)%pr]
        d=(I1==0)|(I2==0)|(A==0)|(B==0)
        keep[idx]=ok; deg[idx]&=d
    idx=np.nonzero(keep&(~deg if len(sys.argv)<4 else True))[0]
    survivors+=len(idx)
    for j in idx:
        if len(sys.argv)<4 and exact(int(r[j]),int(s[j]),p_,q_): found.append((int(r[j]),int(s[j]),p_,q_))
print(f"R={R} P={P} pairs={len(r)*(P*(P+1)//2+P)} sieve-survivors={survivors} non-degenerate solutions={len(found)} time={time.time()-t0:.0f}s")
json.dump(found,open(f"found_{R}_{P}.json","w"))
