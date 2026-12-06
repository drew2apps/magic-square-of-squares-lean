# Written by an AI model (reviewer z26), not read by a person; copied into the repository by the integrator I13 (run 13).
# z26: rank of E_a(195,28) through a 2-isogenous curve with full rational 2-torsion, using rank_second.py's
# complete 2-descent and Cassels-Tate pairing (the routines B2 uses), run on that curve. Rank is an isogeny invariant.
import sys, io, os, random, contextlib
from fractions import Fraction as Fr
REPO=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, REPO+'/scripts/census/g1_full'); sys.path.insert(0, REPO+'/scripts/census/second_descent')
with contextlib.redirect_stdout(io.StringIO()):
    import rank_second as RS
from sage.all__sagemath_schemes import *
import random as pyrandom
m,n=195,28
S=m*m+n*n; c=2*S*m*m*n*n; e=[c,2*S*m**4,2*S*n**4]
E=EllipticCurve([0,sum(e),0,e[0]*e[1]+e[0]*e[2]+e[1]*e[2],e[0]*e[1]*e[2]])
x=polygen(QQ)
for phi in E.isogenies_prime_degree(2):
    F=phi.codomain()
    # bring F to y^2 = cubic (a1=a3=0) with integral roots if it has full 2-torsion
    Fs=F.short_weierstrass_model()
    f=x**3+Fs.a4()*x+Fs.a6()
    rts=[r for r,_ in f.roots(QQ)]
    print('isogenous curve', F.ainvs()[:2], '... rational 2-torsion roots', len(rts))
    if len(rts)<3: continue
    # integral model: roots e_i with y^2 = prod (x - e_i); scale x -> x/u^2 so the roots are integers
    den=lcm([QQ(r).denominator() for r in rts]); u=1
    while any((QQ(r)*u*u).denominator()!=1 for r in rts): u+=1
    es=tuple(int(QQ(r)*u*u) for r in rts)
    # remove common square factors? keep as is (any integral model with these roots)
    print('  roots', es)
    for seed in (1,2):
        with contextlib.redirect_stdout(io.StringIO()):
            bad, loc, sel, kum, enc, places = RS.full_selmer2(es, pyrandom.Random(seed))
            Ds=[RS.DFull(es,a) for a in sel]
            Mx=[[Ds[i].pairing(b)[0] for b in sel] for i in range(len(sel))]
        sym=all(Mx[i][j]==Mx[j][i] for i in range(len(sel)) for j in range(len(sel))) and all(Mx[i][i]==1 for i in range(len(sel)))
        rho=len(RS.f2_span([sum((0 if v==1 else 1)<<j for j,v in enumerate(rw)) for rw in Mx]))
        print('  seed',seed,'bad',bad,'dim Sel2',len(sel),'pairing rank',rho,'sym/alt',sym,'=> rank <=',len(sel)-2-rho)
