# Written by an AI model (reviewer z26), not read by a person; copied into the repository by the integrator I13 (run 13).
# z26: compare lam_exact's Binf (h - hhat on E0-everywhere points of a minimal model) with Sage's CPS bound (all points)
# and recompute the enclosure of hhat(G) exactly for one ratio from the printed B, U.
import json
from sage.all__sagemath_schemes import *
from math import log
H=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', '..', '..', 'experiments', 'census', 'ea_dm', 'ea_dm_hints.json')))
for (m,n) in [(223,167),(609,200),(809,409)]:
    S=m*m+n*n; c=2*S*m*m*n*n; e=[c,2*S*m**4,2*S*n**4]
    E=EllipticCurve([0,sum(e),0,e[0]*e[1]+e[0]*e[2]+e[1]*e[2],e[0]*e[1]*e[2]])
    Em=E.minimal_model(); j=Em.j_invariant(); b2=Em.b2()
    Binf=max(0,log(abs(float(j))))/4 + (max(0,log(abs(float(b2))/12)) if b2 else 0) + (log(2) if b2 else 0) + 1.946
    print((m,n),'Binf =',round(Binf,3),' Sage CPS (all points) =',round(Em.CPS_height_bound(),3), ' Em.ainvs[:2]',Em.ainvs()[:2])
print('test h - hhat <= Binf on points of E0 everywhere (multiples m*k*G on the minimal model), and on G+T etc.:')
for (m,n),mm in [((223,167),12),((609,200),24),((809,409),12)]:
    S=m*m+n*n; c=2*S*m*m*n*n; e=[c,2*S*m**4,2*S*n**4]
    E=EllipticCurve([0,sum(e),0,e[0]*e[1]+e[0]*e[2]+e[1]*e[2],e[0]*e[1]*e[2]])
    Em=E.minimal_model(); phi=E.isomorphism_to(Em)
    G=phi(E(QQ(H['%d,%d'%(m,n)]['G'][0]),QQ(H['%d,%d'%(m,n)]['G'][1])))
    j=Em.j_invariant(); b2=Em.b2()
    Binf=max(0,log(abs(float(j))))/4 + (max(0,log(abs(float(b2))/12)) if b2 else 0) + (log(2) if b2 else 0) + 1.946
    worst=-1e9
    for k in range(1,6):
        Q=(mm*k)*G; x=Q[0]; h=log(int(max(abs(x.numerator()),abs(x.denominator()))))
        d=h-float(Q.height(precision=200)); worst=max(worst,d)
    # also all points k*G+T, k<=30 (not all in E0): max of h - hhat, compare with Sage CPS
    w2=-1e9
    for k in range(1,31):
        for T in Em.torsion_points():
            Q=k*G+T
            if Q==Em(0): continue
            x=Q[0]; h=log(int(max(abs(x.numerator()),abs(x.denominator())))); w2=max(w2,h-float(Q.height(precision=200)))
    print((m,n),'max (h - hhat) over E0 multiples:',round(worst,3),'<= Binf',round(Binf,3),worst<=Binf,' | over kG+T, k<=30:',round(w2,3),'(CPS',round(Em.CPS_height_bound(),3),')')
