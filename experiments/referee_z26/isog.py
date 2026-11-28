# Written by an AI model (reviewer z26), not read by a person; copied into the repository by the integrator I13 (run 13).
# z26: rank bounds on every curve in the 2-power isogeny class of E_a (rank is an isogeny invariant)
import sys
from sage.all__sagemath_schemes import *
from sage.all__sagemath_pari import *
for (m,n) in [(223,167),(609,200),(809,409),(195,28)]:
    S=m*m+n*n; c=2*S*m*m*n*n; e=[c,2*S*m**4,2*S*n**4]
    E=EllipticCurve([0,sum(e),0,e[0]*e[1]+e[0]*e[2]+e[1]*e[2],e[0]*e[1]*e[2]]).minimal_model()
    C=E.isogeny_class(algorithm='sage')
    print(f'== ({m},{n}) isogeny class size {len(C)}')
    for F in C.curves:
        F=F.minimal_model(); r=pari.ellrank(pari(F))
        print('  ',F.ainvs(),' tors',F.torsion_subgroup().invariants(),' sel2',F.selmer_rank(),' mwrank',F.rank_bounds(),' ellrank',r[0],r[1],r[2])
