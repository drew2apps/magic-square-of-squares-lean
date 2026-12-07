"""Table 5 (Appendix C) of the paper: for each of the thirteen special lines, the points P with v_P != 0 (as (E:alpha:beta))
and the cells c whose forms E + i*alpha + j*beta vanish there (on a cell line its own form is left out), with
n, b, r, the genus 1 + 2^(r-2)(b-4) and the number 2^(n-1-r) of components (Proposition 5.1). Exact arithmetic.

    python3 -I parity_table.py
"""
from fractions import Fraction as F
from itertools import product
cells=[(i,j) for i in (-1,0,1) for j in (-1,0,1)]
def form(c): i,j=c; return (1,i,j)   # E + i a + j b
lines={}
for c in cells: lines['L%+d%+d'%c]=form(c)
lines['alpha=0']=(0,1,0); lines['beta=0']=(0,0,1); lines['alpha=beta']=(0,1,-1); lines['alpha=-beta']=(0,1,1)
def cross(u,v): return (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
def norm(p):
    for x in p:
        if x!=0: return tuple(F(y,1)/x for y in p)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
name={(-1,0):'(-1,0)'}
for ln,l in lines.items():
    forms=[c for c in cells if form(c)!=l]
    pts={}
    for c in forms:
        p=cross(l,form(c))
        if all(x==0 for x in p): continue
        pts.setdefault(norm(p),set())
    for p in pts:
        pts[p]={c for c in forms if dot(form(c),p)==0}
    # rank
    n=len(forms)
    vecs=[sum(1<<forms.index(c) for c in s) for s in pts.values()]
    ones=(1<<n)-1
    def rank(vs):
        basis=[];
        for v in vs:
            for b in basis: v=min(v,v^b)
            if v: basis.append(v)
        return len(basis)
    r=rank(vecs+[ones])-1
    b=len(pts)
    g=1+2**(r-2)*(b-4) if r>=2 else None
    print(ln, 'n=',n,'b=',b,'r=',r,'genus',(F(2**r*(b-4),4)+1),'comps',2**(n-1-r))
    for p,s in sorted(pts.items(), key=lambda t:str(t[0])):
        print('   P=(%s)'%':'.join(str(x) for x in p), sorted(s))
