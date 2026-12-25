# Written with Claude (an AI model) for this project (review REV3, integration INT095, 24 December 2026).
# REV3 task 3b: exact elimination for each signed arrangement (complex, hence also real)
import json, sympy, time, sys
from sympy import symbols, groebner, I, expand, im, re
c1,s1,c2,s2,w=symbols('c1 s1 c2 s2 w')
arrs=json.load(open('arr.json'))
def Zpow(c,s,e):
    if e==0: return (1,0)
    if e==1: return (c,s)
    return (c,-s)
def Ym(C,a):
    x=Zpow(c1,s1,C[0][a]); y=Zpow(c2,s2,C[1][a])
    return expand(x[0]*y[1]+x[1]*y[0])
res={}
t0=time.time()
for idx,C in enumerate(arrs):
    Y=[Ym(C,a) for a in range(4)]
    E1=expand(Y[0]+Y[1]-Y[2]); E2=expand(Y[0]-Y[1]-Y[3])
    eqs=[E1,E2,c1**2+s1**2-1,c2**2+s2**2-1]
    # nondegeneracy: prod Y_a * prod (Y_a^2-Y_b^2) != 0
    nd=1
    for a in range(4): nd*=Y[a]
    for a in range(4):
        for b in range(a+1,4): nd*=(Y[a]**2-Y[b]**2)
    G=groebner(eqs+[expand(w*nd-1)],w,c1,s1,c2,s2,order='grevlex')
    res[idx]=(list(G.exprs)==[1])
    if idx<3 or not res[idx]: print(idx,C,'empty' if res[idx] else 'NONEMPTY',round(time.time()-t0,1),flush=True)
print('arrangements with no complex non-degenerate solution:',sum(res.values()),'of',len(arrs), round(time.time()-t0,1),'s')
