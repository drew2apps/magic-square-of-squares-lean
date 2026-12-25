# Written with Claude (an AI model) for this project (review REV3, integration INT095, 24 December 2026).
# REV3 task 5c: per-orbit three-term discriminants for the link-1 orbits with a zero exponent
import json, sympy
from fractions import Fraction as Fr
from math import isqrt
from sympy import symbols, groebner, expand
def kernel(K):
    ns=sympy.Matrix(K).nullspace(); v=ns[0]; l=sympy.ilcm(*[x.q for x in v]); v=[int(x*l) for x in v]
    g=0
    for x in v: g=sympy.igcd(g,x)
    return tuple(x//g for x in v)
DD='<workspace>/tree/experiments/centre_primes/nine_three_primes_squarefree/data/'
O=json.load(open(DD+'orbits_356.json'))
LAM={3:(1,1,-1,0),2:(1,-1,0,-1),1:(2,0,-1,-1),0:(0,2,-1,1)}   # relation avoiding index z (0-based)
TABLE={((1,2,0,1),-1):(0,3),((1,1,0,2),-1):(0,3),((1,2,0,1),1):(4,-5),((1,1,0,2),1):(4,-5),
       ((0,2,1,1),-1):(0,0),((0,2,1,1),1):(1,-2),((0,1,1,2),-1):(1,7)}
def sqclass_equal(a,b):
    # a=(A0,A2), b=(B0,B2): a = k^2 b for rational k != 0 ?
    if b==(0,0): return a==(0,0)
    if a[0]*b[1]!=a[1]*b[0]: return False
    r=Fr(a[0],b[0]) if b[0] else Fr(a[1],b[1])
    return r>0 and isqrt(r.numerator)**2==r.numerator and isqrt(r.denominator)**2==r.denominator
cA,sA,cB,sB,w=symbols('cA sA cB sB w')
res={}; fails=[]
for e in O:
    if e['link']!=1: continue
    K=e['K']; mu=kernel(K); key=(tuple(e['mu']),e['coset'])
    if 0 not in mu: res.setdefault('full row class',0); res['full row class']+=1; continue
    z=mu.index(0); L=LAM[z]
    idx=[a for a in range(4) if a!=z]
    two=[a for a in idx if abs(mu[a])==2]
    if two:
        a=two[0]; b,c=[x for x in idx if x!=a]
        # Z_c = Z_a^(-mu_a/mu_c) Z_b^(-mu_b/mu_c)
        eps=Fr(-mu[a],mu[c])/2; dl=Fr(-mu[b],mu[c]); assert abs(eps)==1 and abs(dl)==1
        A0=(L[b]+int(dl)*L[c])**2; A2=-(4*int(dl)*L[b]*L[c]+L[a]**2)
        ok=sqclass_equal((A0,A2),TABLE[key])
        res.setdefault(('exp2',key,ok),0); res[('exp2',key,ok)]+=1
        if not ok: fails.append((K,mu,(A0,A2),TABLE[key]))
    else:
        # all |mu| = 1 on idx: Z_c = Z_a^eps Z_b^dl, check: three-term relation forces Y_a Y_b Y_c = 0 (over C) when |L| all 1
        a,b,c=idx; eps=-mu[a]*mu[c]; dl=-mu[b]*mu[c]
        if all(abs(L[x])==1 for x in idx):
            Yc=expand(sA*(cB if True else 0)*eps + cA*sB*dl)  # sin(eps A + dl B)
            eq=L[a]*sA+L[b]*sB+L[c]*Yc
            G=groebner([eq,cA**2+sA**2-1,cB**2+sB**2-1,w*sA*sB*Yc-1],w,cA,sA,cB,sB,order='grevlex')
            ok=list(G.exprs)==[1]
            res.setdefault(('addition',key,ok),0); res[('addition',key,ok)]+=1
        else:
            # (0,1,1,1): which case: theta_2 = +-2S (mu3==mu4) or +-2D (mu3==-mu4), with relation 2Y2 = Y3 - Y4
            other=1-z   # the index among the corners that carries exponent 1
            if z==0: case=('zero at n1: theta2=2S -> 2ImA=+-ImB' if mu[2]==mu[3] else 'zero at n1: theta2=2D -> 2ReB=+-ReA')
            else: case=('zero at n2: theta1=2S -> 2ReA=+-ReB' if mu[2]==mu[3] else 'zero at n2: theta1=2D -> 2ImB=+-ImA')
            res.setdefault(('halfangle',key,case),0); res[('halfangle',key,case)]+=1
for k,v in sorted(res.items(),key=str): print(k,v)
print('exp-2 mismatches',len(fails)); 
for f in fails[:5]: print(f)
