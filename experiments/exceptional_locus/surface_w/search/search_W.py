# Written with Claude (an AI model). Search of the family W: edges (1+i)u(τσ)^2, (1+i)u'(τσ̄)^2, centre N^2,
# corners N^2 ± (I1 ± I2)/2 with I = Im(Γ^4), Γ = τσ, Γ' = τσ̄, N = N(τ)N(σ). Exact int64 (R*P <= 127^2).
# Release 0.9.2 (R092): search of W with exact int64 arithmetic (R*P <= 127^2); with 40 40 the control: 131,200 hits,
# all degenerate. Supports the LEDGER row "Searches and censuses of W" (section "The surface W", tier D); README:
# experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import numpy as np, sys, itertools, math
R=int(sys.argv[1]); P=int(sys.argv[2])
taus=np.array([(r,s) for r in range(1,R+1) for s in range(0,r+1)],dtype=np.int64)
sigs=[(p,q) for p in range(1,P+1) for q in range(0,p+1)]
r=taus[:,0]; s=taus[:,1]; Nt=r*r+s*s
import os as _os, sys as _sys; _sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', 'lib'))
from swlib import issq_np as issq
hits=[]
for (p,q) in sigs:
    x=r*p-s*q; y=r*q+s*p          # Γ = τσ
    x2=r*p+s*q; y2=s*p-r*q        # Γ' = τσ̄
    N=Nt*(p*p+q*q)
    I1=4*x*y*(x*x-y*y); I2=4*x2*y2*(x2*x2-y2*y2)
    M=4*N*N
    v=M+2*(I1+I2); k=issq(v)
    if not k.any(): continue
    for v2 in (M-2*(I1+I2), M+2*(I1-I2), M-2*(I1-I2)):
        k&=issq(v2)
    for j in np.nonzero(k)[0]:
        hits.append((int(r[j]),int(s[j]),p,q))
print("pairs",len(taus)*len(sigs),"hits",len(hits))
import json; json.dump(hits,open(f"hits_{R}_{P}.json","w"))
