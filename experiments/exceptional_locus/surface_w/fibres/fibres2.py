# Written with Claude (an AI model). For each tau: the 5 quadratic forms on the fibre of W, the 10 elliptic quotients
# y^2 = Ci*Cj, their rank bounds (PARI ellrank), and for a rank-0 quotient the rational points of y^2 = Ci*Cj, to see
# whether the fibre has a non-degenerate point. Assumes the corner law (W contains every magic square of squares).
# Release 0.9.2 (R092): for each tau with 0 < s < r <= 13 the five forms of the fibre F_tau, the ten elliptic
# quotients, their ranks (PARI ellrank) and, on a rank-0 quotient, its rational points with a torsion certificate
# (fibres.json). Supports the LEDGER row "The surface W and its fibres" (section "The surface W", tier D); README:
# experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import cypari2, math, sys, json, itertools
pari=cypari2.Pari(); pari.allocatemem(2*10**9); pari.default("parisizemax",4*10**9)
def forms(r,s):
    s1,s2=r*r-s*s,2*r*s
    return {'C1':f"({(s1+s2)**2})*x^2+({(s1-s2)**2})", 'C2':f"({(s1-s2)**2})*x^2+({(s1+s2)**2})",
            'C3':f"({s1*s1+s2*s2})*(x^2+1)+({2*(s1*s1-s2*s2)})*x", 'C4':f"({s1*s1+s2*s2})*(x^2+1)-({2*(s1*s1-s2*s2)})*x",
            'Wt':"x^2+1"}
import os as _os, sys as _sys; _sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', 'lib'))
from swlib import issq
def all_square(r,s,a,b):     # t = (a,b) integers
    s1,s2=r*r-s*s,2*r*s
    v=[(s1+s2)**2*a*a+(s1-s2)**2*b*b,(s1-s2)**2*a*a+(s1+s2)**2*b*b,(s1*s1+s2*s2)*(a*a+b*b)+2*(s1*s1-s2*s2)*a*b,
       (s1*s1+s2*s2)*(a*a+b*b)-2*(s1*s1-s2*s2)*a*b,a*a+b*b]
    return all(issq(x) for x in v)
def quartic_points(Q,H=300):
    pts=set()
    P=pari(Q)
    for b in range(1,H+1):
        for a in range(-H,H+1):
            if math.gcd(a,b)!=1: continue
            v=pari.substpol(P,'x',pari(a)/b)*b**4
            if pari.issquare(v): pts.add((a,b))
    # point(s) at infinity: leading coefficient a square
    if pari.issquare(pari.pollead(P)): pts.add((1,0))
    return pts
taus=[(r,s) for r in range(2,int(sys.argv[1])+1) for s in range(1,r) if math.gcd(r,s)==1 and (r-s)%2==1]
res={}
for r,s in taus:
    F=forms(r,s); info={}
    for (i,j) in itertools.combinations(F,2):
        Q=f"({F[i]})*({F[j]})"
        E=pari.ellinit(pari.ellfromeqn(pari(f"y^2-({Q})")))
        R=pari.ellrank(E); info[i+j]=(int(R[0]),int(R[1]))
    zero=[k for k,v in info.items() if v[1]==0]
    verdict='bad'
    for k in zero:
        i,j=k[:2],k[2:]
        Q=f"({F[i]})*({F[j]})"
        pts=quartic_points(Q,H=60)
        E0=pari.ellinit(pari.ellfromeqn(pari(f"y^2-({Q})"))); T=int(pari.elltors(E0)[0])
        P=pari(Q); npts=0
        for (a,b) in pts:
            v=pari.substpol(P,'x',pari(a)/b)*b**4 if b else pari.pollead(P)
            npts+= 1 if v==0 else 2
        info['tors']=T; info['npts']=npts
        if npts!=T: verdict='UNCERTIFIED'; info['used']=k; break
        nondeg=[(a,b) for (a,b) in pts if a!=0 and b!=0 and all_square(r,s,a,b)]
        verdict='excluded (certified)' if not nondeg else f'CANDIDATE {nondeg}'
        info['used']=k; info['points']=sorted(pts); break
    res[f"{r},{s}"]=(verdict,info)
    print((r,s),verdict,{k:v for k,v in info.items() if k not in('points',)},flush=True)
json.dump(res,open('fibres.json','w'))
