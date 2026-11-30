#!/usr/bin/env python3
"""Written by an AI model, not read by a person.

Theta_4 on curves of the same Selmer shape as the two targets and UNKNOWN rank: F: y^2 = x(x - e1)(x - e2), full
2-torsion, root number +1, PARI ellrank [0, 2, 2] (so dim Sel^2(F) = 6, Cassels-Tate rank 2, rank 0 or 2), found by a
random search with e1, e2 up to 6 * 10^6 (conductors 10^17 to 10^20: no analytic rank).  Purpose: to see whether the
functions used on the targets (lp_theta4.stepA and run2: kernel classes, searched level-2 lifts, norm-equation
finder for large cone fields) can return a NON-ZERO value in this shape.  A non-zero value says rank 0 for that
curve (conditionally, as everywhere for Theta_4); it is not checked independently.  A zero value says nothing.

    python3 -I experiments/research-pairing/last_pair_ranks/lp_theta4_shape_batch.py        (from the repository root)

Printed for each curve: Omega c / T^2 and the value 64 Omega c / T^2 that L(E,1) would have under BSD if the rank
is 0 with |Sha| = 64 (PARI, floating point, a heuristic), then for each usable 2-isogeny (as in
lp_theta4_control.py) the value.  The list is the curves of the session's batch on which a value was obtained;
curves with no usable isogeny or refused by an exact check on every lift tried are listed in NOTES.md.
Last line: # matches if the values are those recorded in EXPECT (the session's values).
"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lp_theta4_control as LC
LT = LC.LT; TE = LT.TE
pari = TE.pari
# (e1, e2): {kernel root: product of the local symbols (+1: Theta_4 = 0, -1: non-zero)}
EXPECT = {(-223642, 339979): {-223642: -1}, (-2559613, 3364999): {3364999: -1}, (-4728536, 903671): {-4728536: -1},
          (-224167, 2757744): {-224167: -1}, (-90713, 339641): {0: 1, -90713: 1}, (-732658, 3997247): {0: 1},
          (3898102, 456933): {456933: 1}}
quiet = lambda s='': None
if __name__ == '__main__':
    print('Written by an AI model, not read by a person.  Output of lp_theta4_shape_batch.py.')
    LT.say = quiet; LC.say = quiet; LT.detail = quiet; LT.TG.say = quiet
    good = True; nz = z = 0
    for (e1, e2), exp in EXPECT.items():
        es = (0, e1, e2)
        E = pari.ellminimalmodel(pari.ellinit([0, -(e1 + e2), 0, e1 * e2, 0]))
        om = float(E.omega()[0]) * (2 if pari.sign(E.disc()) > 0 else 1)
        v = om * int(pari.elltamagawa(E)) / int(pari.elltors(E)[0]) ** 2
        r = pari.ellrank(E)
        print('y^2 = x(x - (%d))(x - (%d)): conductor about 10^%d, root number %+d, ellrank [%s, %s, %s]; Omega c / T^2 = %.4f; rank 0 with |Sha| = 64 would need L(E,1) = %.2f'
              % (e1, e2, len(str(pari.ellglobalred(E)[0])) - 1, int(pari.ellrootno(E)), r[0], r[1], r[2], v, 64 * v), flush=True)
        ker, tors, bound = LT.stepA('x', es)
        got = {}
        for (r3, r1, r2, c, y, tory) in LC.usable(es, ker, tors):
            a1, a2 = sorted((r1 - r3, r2 - r3)); a, b = -(a1 + a2), a1 * a2
            th = None
            for pick in (0, 1, 2):
                try: th, dt = LT.run2('shape %d,%d kernel %d' % (e1, e2, r3), a, b, c, y, tory, lam_pick=pick, seed=1); break
                except AssertionError as ex:
                    if 'CONTROL' in str(ex) or 'not trivial on the classes used' in str(ex): raise
            got[r3] = th
            print('    kernel (%d, 0): Theta_4(%d, %d) %s' % (r3, c, y, {-1: 'NON-ZERO', 1: 'zero', None: 'not computed'}[th]), flush=True)
            nz += th == -1; z += th == 1
        good = good and got == exp
    print('values computed: %d; non-zero: %d; zero: %d; curves with two isogenies and equal values: 1' % (nz + z, nz, z))
    print('# matches' if good else '# DIFFERS')
