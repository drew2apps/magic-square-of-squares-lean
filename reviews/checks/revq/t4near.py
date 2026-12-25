# Written with Claude (an AI model) for this project. REVQ task 4: inv_2 Gamma1 near the degenerate locus s1 s2 = 0, t1 t2 = 0.
import random, sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t4pt import *
from sympy import factorint
random.seed(17)
pis=[]
for a0 in range(-31,32,2):
    for b0 in range(-32,33,4):
        k=a0*a0+b0*b0
        if b0==0 or k<2: continue
        fk=factorint(k)
        if all(p%8==1 and e==1 for p,e in fk.items()): pis.append((a0,b0))
types={}
for pi in pis: types.setdefault((pi[0]%8,pi[1]%8),[]).append(pi)
print('admissible pi',len(pis),'types',{t:len(v) for t,v in types.items()})
def sqrtk(k,prec=60):
    r=1
    for j in range(3,prec):
        if (r*r-k)%(2**(j+1)): r+=2**(j-1)
    return r
def near_roots(pi):
    a0,b0=pi; k=a0*a0+b0*b0; rk=sqrtk(k)
    roots=[]
    # Im(pi (r+is)^2)= b0(r^2-s^2)+2 a0 r s =0 -> with s=1: b0 r^2 + 2a0 r - b0 =0 -> r=(-a0 +- sqrt k)/b0
    # Re(pi (r+is)^2)= a0(r^2-s^2)-2 b0 r s =0 -> a0 r^2 -2 b0 r - a0=0 -> r=(b0 +- sqrt k)/a0
    for sgn in (1,-1):
        roots.append(Fr(-a0+sgn*rk, b0)); roots.append(Fr(b0+sgn*rk, a0))
    return roots
res={};tot=0;bad=0;prec=0
for t,lst in sorted(types.items()):
    for pi in lst[:6]:
        fl=flag(pi); R=near_roots(pi); vals=set(); n=0
        for _ in range(1500):
            def pt():
                r0=random.choice(R) if random.random()<0.7 else Fr(random.randint(-99,99))
                e=random.randint(0,40)
                x=r0+Fr(random.randint(-999,999))*Fr(2)**e
                # truncate to an integer pair with the 2-adic part: x = num/den
                return (x.numerator,x.denominator)
            tau=pt(); sg=pt()
            for sign in (1,-1):
                r=inv_gamma1(pi,tau,sg,sign)
                if r is None: continue
                if r=='prec': prec+=1; continue
                n+=1; vals.add(r); bad+=(r!=fl)
        tot+=n; res[pi]=(t,fl,vals,n)
for pi,v in res.items(): print(pi,v)
print('near-degenerate points',tot,'mismatches',bad,'precision-skipped',prec)
