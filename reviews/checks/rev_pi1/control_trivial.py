# REV_PI1: positive control for newtest.py at the trivial points (tau, sigma = 1) and (tau = 1 side by symmetry is not in
# this model's fibre form), and a power check: with the true fine class fixed, which (rho_1, rho_2) survive l < LMAX?
# Written with Claude (an AI model).
import sys
sys.path.insert(0,'<workspace>/rev_pi1')
from newtest import *
LMAX=int(sys.argv[1]) if len(sys.argv)>1 else 400
primes=[l for l in primerange(3,LMAX)]
nf=0; fail=0; power=[]; nrho=0
for r in range(2,int(sys.argv[2]) if len(sys.argv)>2 else 60):
    for s in range(1,r):
        if gcd(r,s)!=1 or (r-s)%2==0: continue
        s1=r*r-s*s; s2=2*r*s; a=s1+s2; b=s1-s2; N=r*r+s*s
        d=(cls(a),cls(b),1,1); rho=(1,cls(N)); nf+=1
        Pd,P1,P2,fN=candidates(r,s); RC=rho_cands(P1,P2)
        assert rho in RC, (r,s,rho,RC)
        alive=set(RC)
        for l in primes:
            loc=local(l,r,s,sig=[(1,0)])
            if not loc['ok'][0] or not compatible(loc,0,predicted(l,d,rho)): fail+=1; print('FAIL',r,s,l)
            # power: all sigma mod l compatible with the TRUE fine class d; which rho survive?
            L=local(l,r,s)
            Pt=predicted(l,d,(1,1))
            idx=[i for i in range(len(L['ok'])) if L['ok'][i] and all(Pt[k] in (None,0) or int(L[k][i]) in (0,Pt[k]) for k in ('D1','D2','D3','D4'))]
            new=set()
            for rc in alive:
                P=predicted(l,d,rc)
                if any(compatible(L,i,P) for i in idx): new.add(rc)
            alive=new
        nrho+=len(RC); power.append(len(alive))
        if rho not in alive: fail+=1; print('TRUE CLASS KILLED',r,s)
print('trivial points (tau, 1), r <',sys.argv[2] if len(sys.argv)>2 else 60,': fibres',nf,'; primes 3..%d;'%LMAX,'failures of the predicted class at sigma = 1:',fail)
print('power check: (rho_1, rho_2) candidates in total',nrho,'; surviving the primes with the true fine class fixed:',sum(power),
      '; fibres where only the true rho survives:',sum(1 for x in power if x==1),'of',nf)
