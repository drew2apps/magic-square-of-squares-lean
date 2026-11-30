import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[1]
# Written by an AI model (z49), not read by a person.
# Sha control: 571a1, y^2 + y = x^3 - x^2 - 929x - 10595, rank 0 with Sha[2] = (Z/2)^2 (Cremona's tables: Sha order 4).
# Model: Y = 8y + 4, X = 4x: Y^2 = X^3 - 4X^2 - 14864X - 678064.
import sys; sys.path.insert(0, str(_I16A_HERE)); sys.dont_write_bytecode = True
from z49_descent import *
print("# Written by an AI model (z49), not read by a person.")
f = pari('x^3 - 4*x^2 - 14864*x - 678064')
E0 = pari.ellinit([0, -1, 1, -929, -10595]); E1 = pari.ellinit([0, -4, 0, -14864, -678064])
print("same j-invariant:", E0[12] == E1[12], "; conductor of the 571a1 model:", pari.ellglobalred(E0)[0])
Sbad = sorted(set([2] + [int(q) for q in pari.factor(abs(pari.poldisc(f)))[0]]))
# the cubic field has even class number: enlarge S by good primes until the S-class group has odd order
# (Selmer group unchanged: at the added good odd primes the local condition is imposed with target dim #factors - 1)
for extra in ([], [3], [3, 5], [3, 5, 7], [3, 5, 7, 11, 13]):
    S = sorted(set(Sbad + extra))
    comps = make_components(f, S, certify=False)
    if all(c.clS_no % 2 == 1 for c in comps): break
print("S =", S)
res = descent(f, '571a1 (Y^2 = X^3 - 4X^2 - 14864X - 678064)', S=S, seed=1, verbose=True)
er = pari.ellrank(E1)
print("PARI ellrank [r, R, s]:", er[0], er[1], er[2], "; z49 dim Sel - dim J[2] =", res['dimSel'] - (len(res['comps']) - 1))
print("# end")
