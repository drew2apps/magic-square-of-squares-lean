"""Written by an AI model (z47), not read by a person. Which constants differ between the authors' list and z47's."""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[1]
import sys, pathlib
from fractions import Fraction as Fr
sys.path.insert(0, str(_I16A_HERE)); sys.path.insert(0, sys.argv[1])
import z47lib as Z, elim7
for (shape, k, l, data, eps, i1) in [('2a', 6, 5, (5, 4), (1, 1, -1), 10), ('2a', 5, 4, (4, 3), (1, 1, -1), 6)]:
    (nq, sq, h), (npp, sp_, j), _, lines = elim7.case_data(shape, k, l, data, eps)
    d1, L1t, F1t = elim7.factor_polys(nq, sq)[i1]
    A, B = elim7.strip_exponents('II', k, l, j, h, d1, None)
    th = elim7.constants('II', A, B, L1t, None)
    mine_fac = [x for x in Z.factors(nq, sq) if x[0] == d1]
    print(k, l, data, 'deg', d1, 'L theirs', L1t, float(L1t), 'L mine', [float(x[1]) for x in mine_fac], '(A,B)', (A, B))
    for dd, LL, FF in mine_fac[:1]:
        mi = Z.constant_list('II', A, B, LL, None)
        print('  only theirs:', sorted(set(th) - set(mi)), ' only mine:', sorted(set(mi) - set(th)), ' bound exact?', float(LL)**A * 3**B)
