# Written with Claude (an AI model) for this project (review REV3, integration INT095, 24 December 2026).
# REV3 task 5f: Lemma D per orbit for ALL 16 orbits of (1,1,2,2), (2,2,1,1), allowing unimodular changes of the two blocks
import json, sympy, itertools
from sympy import symbols, expand, Poly, factor
exec(open('t5e.py').read().split('results=[]')[0])
A_,B_=symbols('A B')
UNI=[(a,b,c_,d) for a,b,c_,d in itertools.product(range(-2,3),repeat=4) if a*d-b*c_ in (1,-1)]
out={}
for e in O:
    if e['link']!=1 or tuple(e['mu']) not in ((1,1,2,2),(2,2,1,1),(1,1,1,1)): continue
    K=e['K']; found=set()
    for j in range(3):
        if 0 in K[j]: continue
        i1,i2=[q for q in range(3) if q!=j]
        V={}
        for r,(cs,lam) in REL.items():
            V[r]=expand(sum(l*K[j][a]*(X**K[i1][a]*Y**K[i2][a])**K[j][a] for a,l in zip(cs,lam)))
        G=expand((V[1]*cj(V[2])-cj(V[1])*V[2])/(2*sympy.I))
        for (a,b,c_,d) in UNI:
            Gs=expand(G.subs({X:A_**a*B_**b,Y:A_**c_*B_**d},simultaneous=True))
            P=Poly(expand(Gs*A_**40*B_**40),A_)
            fr=sorted(set(m[0]-40 for m in P.monoms())); nz=[f for f in fr if f!=0]
            if not nz or len(set(abs(f) for f in nz))!=1: continue
            f=abs(nz[0]); coef={}
            for m,co in zip(P.monoms(),P.coeffs()): coef[m[0]-40]=coef.get(m[0]-40,0)+co
            cf=expand(coef.get(f,0)/B_**40); cm=expand(coef.get(-f,0)/B_**40); c0=expand(coef.get(0,0)/B_**40)
            D=expand(4*cf*cm-c0**2)
            Dc=to_cos(D,B_)
            Pc=Poly(Dc,c)
            if all(m[0]%2==0 for m in Pc.monoms()):
                found.add(str(factor(expand(Dc.subs(c,sympy.sqrt(k)))))+' [k]')
            else: found.add(str(factor(Dc))+' [c]')
    out[(tuple(e['mu']),e['index'])]=found
for kk,v in sorted(out.items()): print(kk, sorted(v,key=len)[:6])
