# Written with Claude (an AI model) for this project (review REV3, integration INT095, 24 December 2026).
# REV3 task 5a: Jacobians, conductors, ranks, torsion of the link-1 models; rational point search
import cypari2, time
from fractions import Fraction as Fr
from math import gcd, isqrt
pari=cypari2.Pari()
pari.allocatemem(2*10**9)
import sympy
t=sympy.symbols('t')
models=[('(0,1,1,1)a','t**4+t**2+1',[0,1,0,-4,-4]),('(0,1,1,1)b','t**4-14*t**2+1',[0,1,0,-4,-4]),
 ('(1,2,0,1)+','t**4-3*t**2+1',[0,0,0,-7,6]),('(0,2,1,1)+','t**4-6*t**2+1',[0,0,0,-1,0]),
 ('(0,1,1,2)-','t**4+30*t**2+1',[0,0,0,-19,30]),('(1,1,1,1)a','t*(1-t)*(32*t**2-8*t+1)',[0,0,0,13,34]),
 ('(1,1,1,1)b','t*(1-t)*(-16*t**2+16*t+1)',[0,0,0,-107,426]),('(1,1,2,2)','(1-t)*(16*t**2-15*t+3)',[0,1,0,-32,-12]),
 ('(2,2,1,1)','(t+2)*(t**3+6*t**2-52*t+136)',[0,-1,1,0,0])]
def IJ(f):
    p=sympy.Poly(sympy.expand(f),t); c=p.all_coeffs()
    while len(c)<5: c=[0]+c
    a,b,cc,d,e=c
    I=12*a*e-3*b*d+cc*cc; J=72*a*cc*e+9*b*cc*d-27*a*d*d-27*e*b*b-2*cc**3
    return a,b,cc,d,e,I,J
def issq(fr):
    if fr<0: return False
    n,d=fr.numerator,fr.denominator; return isqrt(n)**2==n and isqrt(d)**2==d
def ratpts(coeffs,H):
    a,b,c,d,e=coeffs; pts=set()
    for q in range(1,H+1):
        for p_ in range(-H*1,H+1):
            if gcd(p_,q)!=1: continue
            x=Fr(p_,q); v=a*x**4+b*x**3+c*x**2+d*x+e
            if issq(v): pts.add((x,1 if v==0 else 2))
    n=sum(m for _,m in pts)
    inf=2 if (a>0 and isqrt(a)**2==a) else (1 if a==0 else 0)
    return n,inf,sorted(x for x,_ in pts)
for name,f,ai in models:
    a,b,c,d,e,I,J=IJ(f)
    Jac=pari.ellinit([0,0,0,-27*I,-27*J]); St=pari.ellinit(ai)
    mJ=pari.ellminimalmodel(Jac); mS=pari.ellminimalmodel(St)
    same=[int(x) for x in mJ[:5]]==[int(x) for x in mS[:5]]
    N=pari.ellglobalred(St)[0]
    r=pari.ellrank(St); tors=pari.elltors(St)[0]
    try: lab=pari.ellidentify(St)[0][0]
    except Exception as ex: lab='n/a'
    n,inf,xs=ratpts((a,b,c,d,e),60)
    print(f"{name:12s} {f:32s} Jac==stated:{same} min={[int(x) for x in mS[:5]]} N={N} ellrank={[int(r[0]),int(r[1])]} tors={tors} label={lab} pts(H<=60)={n}+{inf}inf x={xs}")
