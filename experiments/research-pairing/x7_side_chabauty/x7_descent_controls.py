"""Written by an AI model (X7), not read by a person.

Controls for x7_descent.py: elliptic curves against PARI ellrank, 571a1 (Sha of order 4), genus-2 sanity runs,
and curves built with many rational points (the bound must be >= the lower bound from the points).
Usage: python3 -I x7_descent_controls.py > x7_descent_controls.txt   (about 5 minutes)
"""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
print("# Written by an AI model (X7), not read by a person.")
import x7_descent as X
pari=X.pari
# controls: elliptic curves y^2 = x^3 + a x + b and others; compare with ellrank
tests=['x^3-x','x^3+1','x^3-2','x^3+17','x^3-x+1','x^3+x^2-2*x-1+0','x^3-43*x+166','x^3-7*x+6','x^3+5*x','x^3-5','x^3-11*x+3','x^3+3*x^2+3','x^3-1001']
for t in tests:
    F=pari(t)
    try:
        ds,d2,comps=X.descent(F,t,verbose=False,samples=3000,quad_samples=2000)
    except Exception as e:
        print(t,'ERROR',str(e)[:200]); continue
    E=pari.ellinit(pari.Vec(F)[1:][::-1] if False else [0,int(pari.polcoef(F,2)),0,int(pari.polcoef(F,1)),int(pari.polcoef(F,0))])
    er=pari.ellrank(E)
    t2=len([1 for f in pari.factor(F)[0]])-1
    print(t,': dim Sel2 =',ds,' dim E[2](Q) =',d2,' Sel rank bound =',ds-d2,' | ellrank [r,R,s] =',er[0],er[1],er[2])
pari=X.pari
# 571a1 (Sha[2] of order 4): y^2 = X^3 - 4X^2 - 14864X - 678064
F=pari('x^3-4*x^2-14864*x-678064')
E=pari.ellinit([0,-4,0,-14864,-678064])
print('571a1 conductor', pari.ellglobalred(E)[0], 'ellrank', pari.ellrank(E)[:3])
ds,d2,_=X.descent(F,'571a1',verbose=False)
print('  our dim Sel2', ds, 'E[2]', d2)
# genus 2 sanity: upper bound >= lower bound from points
for t in ['x^5-x+1','x*(x-1)*(x-2)*(x-3)*(x-4)','x^5+x^3+1','x^5-2*x^4+3*x^3-x+1']:
    F=pari(t)
    pts=pari.hyperellratpoints(F,1000)
    ds,d2,_=X.descent(F,t,verbose=False)
    print(t,': Sel rank bound', ds-d2, '; rational points (height<=1000):', len(pts))
pari=X.pari
for t in ['x^5-1','x^5+1','x^5+x','x^5-2','x^5+5*x^3+3*x','x^5-3*x^3+x^2+2']:
    F=pari(t)
    pts=pari.hyperellratpoints(F,3000)
    ds,d2,_=X.descent(F,t,verbose=False)
    print(t,': Sel rank bound', ds-d2, '; points (height<=3000):', [list(map(str,P)) for P in pts][:12])
pari=X.pari
def lower(F, xs):
    # rank >= F2-rank of characters on {x_i - T} minus dim J(Q)[2]  (odd degree, point at infinity rational)
    disc=int(pari.poldisc(F)); rows=[]
    nfac=len(pari.factor(F)[0])
    for l in pari.primes(400):
        l=int(l)
        if l<3 or disc%l==0: continue
        for r in [int(z.lift()) for z in pari.polrootsmod(F,l)]:
            row=[]
            okr=True
            for xx in xs:
                a=(xx-r)%l
                if a==0: okr=False;break
                row.append(0 if pow(a,(l-1)//2,l)==1 else 1)
            if okr: rows.append(row)
    rk=X.rref_rank([list(c) for c in zip(*rows)])
    return rk-(nfac-1)
for F,xs in [(pari('x*(x-1)*(x-2)*(x-3)*(x-4)+(x^2+x+1)^2'),[0,1,2,3,4]),
             (pari('x*(x-1)*(x+1)*(x-2)*(x+2)+(x^2-3)^2'),[0,1,-1,2,-2]),
             (pari('x*(x-1)*(x-2)*(x-3)*(x-5)*(x+1)*(x+3)+(x^3-x+5)^2'),[0,1,2,3,5,-1,-3])]:
    ds,d2,_=X.descent(F,str(F),verbose=False)
    print(F,': lower bound from known points',lower(F,xs),'; Sel rank bound',ds-d2)
print("# end")
