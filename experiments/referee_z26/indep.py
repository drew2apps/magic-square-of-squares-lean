# Written by an AI model (reviewer z26), not read by a person; copied into the repository by the integrator I13 (run 13).
# z26: independent rank/torsion/height/saturation computations with Sage (eclib/mwrank) and PARI (finder-level)
import sys, time
from sage.all__sagemath_schemes import *
from sage.all__sagemath_pari import *
ratios=[(int(a),int(b)) for a,b in (s.split(',') for s in sys.argv[1:])] or [(223,167),(609,200),(809,409),(195,28)]
for (m,n) in ratios:
    t0=time.time()
    S=m*m+n*n; c=2*S*m*m*n*n; e=[c,2*S*m**4,2*S*n**4]
    a2=sum(e); a4=e[0]*e[1]+e[0]*e[2]+e[1]*e[2]; a6=e[0]*e[1]*e[2]
    E=EllipticCurve([0,a2,0,a4,a6])
    Em=E.minimal_model()
    print(f'== ({m},{n}) S={S} c={c}  conductor={Em.conductor().factor()}  tors={E.torsion_subgroup().invariants()}')
    print('  Tamagawa (min model):', [(p,Em.tamagawa_number(p),Em.kodaira_symbol(p)) for p in Em.conductor().prime_divisors()])
    print('  real components:', E.real_components())
    try:
        rb=E.rank_bounds(); print('  mwrank rank_bounds:',rb)
    except Exception as ex: print('  rank_bounds err',ex)
    pe=pari(E); r=pari.ellrank(pe); print('  PARI ellrank:',r[0],r[1],'s=',r[2])
    print('  selmer_rank (2-Selmer, incl 2-torsion):', E.selmer_rank())
    print('  time',round(time.time()-t0,1))
