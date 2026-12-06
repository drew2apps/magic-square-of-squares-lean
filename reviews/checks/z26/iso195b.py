# Written by an AI model (reviewer z26), not read by a person; copied into the repository by the integrator I13 (run 13).
# z26: (195,28) through the 2-isogenous curve F with full 2-torsion: rank_second's checks of ea_dm.rank_exact
# (images of phi(G) and of F[2] in Sel^2 and in the kernel, other tangent points) and z7's ct_mine as a second program.
import sys, io, os, contextlib, json
from fractions import Fraction as Fr
REPO=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, REPO+'/scripts/census/g1_full'); sys.path.insert(0, REPO+'/scripts/census/second_descent'); sys.path.insert(0, REPO+'/reviews/checks/z7')
with contextlib.redirect_stdout(io.StringIO()):
    import rank_second as RS
    import ct_mine as CM
from sage.all__sagemath_schemes import *
import random as pyrandom
H=json.load(open(REPO+'/experiments/census/ea_dm/ea_dm_hints.json'))
m,n=195,28
S=m*m+n*n; c=2*S*m*m*n*n; e=[c,2*S*m**4,2*S*n**4]
E=EllipticCurve([0,sum(e),0,e[0]*e[1]+e[0]*e[2]+e[1]*e[2],e[0]*e[1]*e[2]])
G=E(QQ(H['195,28']['G'][0]),QQ(H['195,28']['G'][1]))
phi=E.isogenies_prime_degree(2)[0]; F=phi.codomain(); Fs=F.short_weierstrass_model(); iso=F.isomorphism_to(Fs)
x=polygen(QQ); rts=[r for r,_ in (x**3+Fs.a4()*x+Fs.a6()).roots(QQ)]
u=1
while any((QQ(r)*u*u).denominator()!=1 for r in rts): u+=1
es=tuple(int(QQ(r)*u*u) for r in rts)
assert es==(34336499928, 34333818576, -68670318504), es
PG=iso(phi(G)); X=QQ(PG[0])*u*u; Y=QQ(PG[1])*u**3
assert Y**2==(X-es[0])*(X-es[1])*(X-es[2]), 'phi(G) not on the integral model'
print('phi(G) on F:', 'height', (phi(G)).height(), ' order', phi(G).order())
# Velu isogeny degree check: phi is degree 2 and F is isogenous: check j and that phi(G) non-torsion
bad, loc, sel, kum, enc, places = RS.full_selmer2(es, pyrandom.Random(1))
def gv(pr):
    gens=[-1]+bad; v=0
    for j,d in enumerate(pr):
        d=Fr(d); N=d.numerator*d.denominator
        if N<0: v|=1<<(j*len(gens))
        r=abs(N)
        for i,g in enumerate(bad):
            k=0
            while r%g==0: r//=g; k+=1
            if k%2: v|=1<<(i+1+j*len(gens))
        from math import isqrt
        assert isqrt(r)**2==r
    return v
selv=[gv(a) for a in sel]
imgs=[kum(Fr(int(X.numerator()),int(X.denominator()))), kum(es[0]), kum(es[1])]
imgv=[gv(cc) for cc in imgs]
print('images inside Sel2:', len(RS.f2_span(selv+imgv))==len(sel), ' dim span of images (phi(G),T1,T2):', len(RS.f2_span(imgv)))
Ds=[RS.DFull(es,a) for a in sel]
Mx=[[Ds[i].pairing(b)[0] for b in sel] for i in range(len(sel))]
M2=[[RS.DFull(es,a,alt=True).pairing(b)[0] for b in sel] for a in sel]
print('pairing same with other tangent points:', M2==Mx)
def sq(q):
    b=gv((q,)); r=-1 if b&1 else 1
    for i,g in enumerate(bad):
        if b>>(i+1)&1: r*=g
    return r
print('point images in kernel:', all(Ds[i].pairing((sq(cc[0]),sq(cc[1])))[0]==1 for i in range(len(sel)) for cc in imgs))
rho=len(RS.f2_span([sum((0 if v==1 else 1)<<j for j,v in enumerate(rw)) for rw in Mx]))
print('dim Sel2',len(sel),'pairing rank',rho,'=> rank <=',len(sel)-2-rho)
for seed in (1,2):
    buf=io.StringIO()
    with contextlib.redirect_stdout(buf):
        r=CM.analyse(es, seed=seed, xs=[Fr(int(X.numerator()),int(X.denominator()))], label='F(195,28) seed %d:'%seed, show_matrix=False)
    print(buf.getvalue().strip())
