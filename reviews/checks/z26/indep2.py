# Written by an AI model (reviewer z26), not read by a person; copied into the repository by the integrator I13 (run 13).
# z26: independent generator/saturation/height/listing check with Sage (eclib) — guide-level where floats are used,
# exact where it matters (the listing is exact rational arithmetic in Sage).
import sys, json, time
from sage.all__sagemath_schemes import *
from sage.all__sagemath_pari import *
H=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', '..', '..', 'experiments', 'census', 'ea_dm', 'ea_dm_hints.json')))
EXTRA=int(sys.argv[1]) if len(sys.argv)>1 else 0
def forms(m,n,t):
    s=QQ(m*m+n*n)/2; F0=m*m+n*n*t*t; F8=n*n+m*m*t*t; F4=s*(1+t*t)
    return [F0,F8,F4,F4-2*m*n*t,F4+2*m*n*t]
for (m,n) in [(223,167),(609,200),(809,409),(195,28)]:
    t0=time.time()
    S=m*m+n*n; c=2*S*m*m*n*n; e=[c,2*S*m**4,2*S*n**4]
    E=EllipticCurve([0,sum(e),0,e[0]*e[1]+e[0]*e[2]+e[1]*e[2],e[0]*e[1]*e[2]])
    g=H['%d,%d'%(m,n)]['G']; G=E(QQ(g[0]),QQ(g[1]))
    R=RealField(300)
    hG=G.height(precision=300)
    print(f'== ({m},{n}) hhat(G) = {RealField(40)(hG)}  order inf: {G.order()==oo}')
    sat=E.saturation([G])            # eclib, computes its own index bound
    print('  eclib saturation([G]) -> index', sat[1], ' points', [tuple(P.xy()) == tuple(G.xy()) or tuple(P.xy())==tuple((-G).xy()) for P in sat[0]])
    try:
        gens=E.gens(proof=False); print('  mwrank gens:', [ (P.height(), P==G or P==-G or any(P==G+T or P==-G+T for T in E.torsion_points())) for P in gens])
    except Exception as ex: print('  gens err', ex)
    Em=E.minimal_model()
    try:
        lam=Em.height_function().min(0.0001,20); print('  Cremona–Siksek/Thongjunthug lower bound lambda on Em:', RealField(30)(lam), ' index bound sqrt(hG/lambda)=', RealField(30)((hG/lam).sqrt()))
    except Exception as ex: print('  lambda err', ex)
    sil=R(E.silverman_height_bound()); silm=E.silverman_height_bound(algorithm='mwrank')
    cps=Em.CPS_height_bound()
    print('  Silverman bound (pari formula, this model):', RealField(30)(sil), ' mwrank silverman:', RealField(30)(silm), ' CPS (min model):', RealField(30)(cps))
    # my own DM bound: |(a^2-a'^2) hG| <= 2*sil + 2 log c  (two-sided Silverman, both sides <= sil)
    bd=2*sil+2*R(c).log()
    amax=floor((bd/(hG*R(0.9999))+1)/2)
    print(f'  my bound 2*sil + 2 log c = {RealField(30)(bd)}; amax = {amax}')
    # exact listing to amax+EXTRA
    tors=E.torsion_points(); P=E(0); hits=[]; nX=0
    for a in range(0,amax+EXTRA+1):
        for T in tors:
            Q=P+T
            if Q==E(0): continue
            X=Q[0]; nX+=1; w=X/c
            if w.is_square():
                tt=w.sqrt()
                for t in {tt,-tt}:
                    onC=(prod(forms(m,n,t)[:3])).is_square()
                    five=all(f.is_square() for f in forms(m,n,t))
                    hits.append((a,str(t),onC,five))
        P=P+G
    # |a|=|a'| case: X(P) X(P+T'') = c^2
    x=polygen(QQ)
    roots=[c,-c]
    for T in tors:
        if T==E(0) or T[1]!=0: continue
        ee=T[0]; beta=E.division_polynomial(2)  # not used
        f=x**3+E.a2()*x**2+E.a4()*x+E.a6(); b=f.derivative()(ee)
        pol=x*(ee*(x-ee)+b)-c**2*(x-ee)
        roots+= [r for r,_ in pol.roots(QQ)]
    rh=[]
    for X in roots:
        w=QQ(X)/c
        if w.is_square():
            for t in {w.sqrt(),-w.sqrt()}: rh.append((str(t),prod(forms(m,n,t)[:3]).is_square(),all(f.is_square() for f in forms(m,n,t))))
    print(f'  listing a<= {amax+EXTRA}: {nX} X values; X/c square at: {hits};  |a|=|a\'| roots: {len(roots)}, square ones {rh}')
    print('  time', round(time.time()-t0,1))
