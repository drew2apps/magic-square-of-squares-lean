#!/usr/bin/env python3
"""Written by an AI model, not read by a person.

Controls for lp_theta4.py IN THE SHAPE OF THE TWO TARGET CURVES: a curve F: y^2 = x(x - e1)(x - e2) with
dim Sel^2(F) = 6 and a Cassels-Tate pairing of rank 2 on it, so that the kernel of the pairing is the 2-torsion
and two more classes, and (for a suitable 2-isogeny) the level-2 lifts have to be searched (S'_2 != S'_1), which is
the one change lp_theta4.run2 makes to theta4_440_279/theta4_E1.run and which the controls of lp_theta4.py do not
exercise.  Same functions as for the targets (lp_theta4.stepA, run2, imported).

    python3 -I experiments/research-pairing/last_pair_ranks/lp_theta4_control.py        (from the repository root)

CURVES: found by a random search with PARI (ellrank giving [2, 2, 2] or [0, 2, 2], root number +1).  One has rank 2
by two explicit points (checked on the curve here); six have analytic rank 2 (lp_control_analytic.py: PARI, floating
point), where rank 0 would need L(E,1) between 45 and 180.  On a curve of rank 2 the kernel classes are images of
points, so Theta_4 must be 0: expected zero on all seven.  (Curves of the same shape with a NON-ZERO value are in
lp_theta4_shape_batch.py; their rank is not known independently.)
For every 2-isogeny of F (kernel (r3, 0)) for which the kernel of the pairing contains a non-torsion class (c, c, 1)
(a class c of S_1 that lies in S_3) and a class with x - r3 class y outside the torsion classes, Theta_4(c, y) is
computed.  Also run: (440,279) isogeny A with its conic points found by the norm-equation finder (expected non-zero;
if every choice is refused by an exact check it is reported as not computed and does not count).
Last line: # matches if every value computed is the expected one and all seven curves gave at least one value.
"""
import sys
from pathlib import Path
from fractions import Fraction as Fr
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lp_theta4 as LT
LT.AV = ['x', '--find']
say = LT.say
RI, TE = LT.RI, LT.TE
# (name, roots, points, expected product of the local symbols: +1 means Theta_4 = 0)
CONTROLS = [
    ('control rank 2 by points (-2633, 329)', (0, -2633, 329), [(-1175, 50760), (Fr(573049, 1681), Fr(239363400, 68921))], 1),
    ('control analytic rank 2 (8362, 5409)', (0, 8362, 5409), [], 1),
    ('control analytic rank 2 (-3534, 4817)', (0, -3534, 4817), [], 1),
    ('control analytic rank 2 (-7601, 8682)', (0, -7601, 8682), [], 1),
    ('control analytic rank 2 (-8371, 2190)', (0, -8371, 2190), [], 1),
    ('control analytic rank 2 (-8633, 9257)', (0, -8633, 9257), [], 1),
    ('control analytic rank 2 (-2989, 10021)', (0, -2989, 10021), [], 1),
]
def usable(es, ker, tors):
    out = []
    for r3 in es:
        r1, r2 = [r for r in es if r != r3]
        idx = [es.index(r1), es.index(r2), es.index(r3)]
        def cls(c):                      # (d_r1, d_r2, d_r3) of a kernel element given as (d of es[0], d of es[1])
            d = [c[0], c[1], RI.sqfree_part(c[0] * c[1])]
            return d[idx[0]], d[idx[1]], d[idx[2]]
        K3 = {cls(c) for c in ker}; T3 = {cls(c) for c in tors}
        lifts = sorted({c[0] for c in K3 if c[2] == 1 and c[0] == c[1] and c not in T3 and c[0] != 1}, key=abs)
        tory = {c[2] for c in T3}
        for c in lifts:
            ys = sorted({k[2] for k in K3} - tory, key=lambda z: (abs(z), -z))
            if ys: out.append((r3, r1, r2, c, ys[0], sorted(tory - {1}, key=abs)))
    return out
if __name__ == '__main__':
    say('Written by an AI model, not read by a person.  Output of lp_theta4_control.py.')
    good = True; NC = []
    # (440,279), isogeny A, with the conic points found by the norm-equation finder (forced): expected non-zero
    LT.NORM_MIN = 0; TE.run = LT.run2
    thc, I = TE.full('control 440,279 E1 (isogeny A), norm finder', -161 ** 2, 719 ** 2)
    say('  control (440,279) isogeny A through the norm-equation finder: Theta_4 %s (expected: non-zero)' % ({-1: 'non-zero', 1: 'ZERO', None: 'not computed'}[thc]))
    good = good and thc in (-1, None)
    LT.NORM_MIN = 10 ** 4
    for name, es, pts, expect in CONTROLS:
        for (x, y) in pts: assert Fr(y) ** 2 == Fr(x) * (Fr(x) - es[1]) * (Fr(x) - es[2]), 'point not on the curve'
        ker, tors, bound = LT.stepA(name, es)
        us = usable(es, ker, tors)
        say('  usable (kernel root, lifted class c, y): %s' % [(u[0], u[3], u[4]) for u in us])
        ncomp = 0
        for (r3, r1, r2, c, y, tory) in us:
            e1, e2 = sorted((r1 - r3, r2 - r3)); a, b = -(e1 + e2), e1 * e2
            torsE, torsEp = TE.torsion_classes(e1, e2)
            assert set(tory) == set(torsE) - {1}, (tory, torsE)
            th = None
            for pick, seed in ((0, 1), (1, 1), (2, 1), (0, 5)):
                try:
                    th, dt = LT.run2('%s kernel %d' % (name, r3), a, b, c, y, tory, lam_pick=pick, seed=seed); break
                except AssertionError as ex:
                    if 'CONTROL' in str(ex) or 'not trivial on the classes used' in str(ex): raise
                    say('  choice (lift %d, seed %d) refused by an exact check (%s)' % (pick, seed, str(ex)[:110]))
            if th is None: say('  kernel root %d: not computed' % r3); continue
            ncomp += 1
            say('  kernel root %d: Theta_4(%d, %d) %s; expected %s: %s' % (r3, c, y, 'non-zero' if th == -1 else 'zero',
                'non-zero' if expect == -1 else 'zero', 'as expected' if th == expect else 'NOT AS EXPECTED'))
            good = good and th == expect
        good = good and ncomp >= 1; NC.append(ncomp)
        say('  %s: values computed %d' % (name, ncomp))
    say('zero-controls: %d curves, %d values computed, all zero: %s' % (len(CONTROLS), sum(NC), good))
    print('# matches' if good else '# DIFFERS')
