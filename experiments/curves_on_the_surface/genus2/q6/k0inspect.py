"""Written by an AI model (g2), not read by a person.  Inspect the non-unit cases of k0cubics.py (mod p): minimal
associated primes, and for each whether a generic cell's form vanishes identically (Gamma = cell line) or all forms
share the root of h1 (base point).  usage: K0P=p k0inspect.py "K0" hcase tcase"""
import sys, os
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent))
from k0cubics import build
from sage.all__sagemath_singular import GF
p = int(os.environ['K0P']); F = GF(p)
K0 = [tuple(int(v) for v in x.split(',')) for x in sys.argv[1].split(';')]
hc, tc = int(sys.argv[2]), int(sys.argv[3])
R, eqs, T1, T2, gen, S = build(K0, hc, tc, F)
I = R.ideal(eqs)
for P in I.minimal_associated_primes():
    print('PRIME (dim %d):' % (P.dimension() - 2), [str(g) for g in P.gens()][:14])
    for c in gen:
        coeffs = [S[c].coefficient({R.gens_dict()['t']: 3 - k, R.gens_dict()['s']: k}) for k in range(4)]
        if all(x in P for x in coeffs): print('   generic cell', c, 'form identically 0 on this component')
