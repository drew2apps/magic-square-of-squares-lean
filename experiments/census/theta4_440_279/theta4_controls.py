#!/usr/bin/env python3
"""Written by an AI model, not read by a person.

Controls for theta4_E1.py (the same functions run() and full(), nothing else): curves where the value of Theta_4
is known or predicted beforehand.
  (A) E+ of (72,65) (repository: rank_fisher_theta4.txt, Theta_4(2, 2) != 0): one rational 2-torsion point, the
      two cone pairs over different fields.  Known answer.
  (B) y^2 = x(x - e1)(x - e2) of rank 2 with two independent points (given, checked on the curve), full 2-torsion,
      both cone pairs over the same field as on E1: Theta_4 must be 0 on the classes of the rational points
      (Fisher Thm 2.1).  (-17, 9) and (17, 26) are the same curve with phi at two different 2-torsion points.
  (C) y^2 = x(x - e1)(x - e2) with PARI ellrank [0, 2] and analytic order of Sha 16 (found by a search with PARI
      lfun / ellbsd, conductors 1871328 and 2193776): Theta_4 should be non-zero.  This is a PREDICTION under the
      Birch-Swinnerton-Dyer formula, not a known answer.
  (D) curves on which the computation was NOT completed (every choice of lift and conic points refused by an exact
      check, or no level-4 twist): listed with the reason printed; they count as "not computed", not as agreement.
No rank-0 curve with a predicted value 0 (Sha of exponent 8) was found; not done.

    python3 -I experiments/census/theta4_440_279/theta4_controls.py     (about 2 minutes)
"""
import sys
from pathlib import Path
from fractions import Fraction as Fr
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parents[2] / 'scripts' / 'census' / 'g1_full'))
import theta4_E1 as M
import rank_second as R2, rank_fisher_theta4 as T
say = M.say
TRIES = tuple((i, sd) for sd in (1, 5) for i in range(4))

def sh(pts, k): return [(Fr(x) - k, y) for x, y in pts]

if __name__ == '__main__':
    res = []
    say('Written by an AI model, not read by a person.  Output of theta4_controls.py.')
    a, b, G = R2.sigma_curve(72, 65, 'E+')
    th, dt = M.run('72,65 E+', a, b, 2, 2, [T.sqfree(b), T.sqfree(G[0])])
    res.append(('A', '72,65 E+', -1, th))
    P17 = [(-16, 20), (-9, 36)]; P29 = [(2, 18), (50, 210)]
    for (kind, e1, e2, pts, exp) in (('B', -17, 9, P17, 1), ('B', 17, 26, sh(P17, -17), 1), ('C', 202, 9, [], -1),
                                     ('C', -13, 199, [], -1), ('D', -26, -9, sh(P17, 9), 1), ('D', 29, 8, P29, 1),
                                     ('D', -9, 193, [], -1)):
        th, I = M.full('control (%d,%d)' % (e1, e2), e1, e2, pts, tries=TRIES)
        if th is None: say('  control (%d,%d): not computed (%s)' % (e1, e2, I.get('why')))
        res.append((kind, '(%d,%d)' % (e1, e2), exp, th))
    good = [r for r in res if r[3] == r[2]]; bad = [r for r in res if r[3] is not None and r[3] != r[2]]
    none = [r for r in res if r[3] is None]
    say('controls: %d curves-with-isogeny as expected %s, %d not as expected, %d not computed %s'
        % (len(good), [r[1] for r in good], len(bad), len(none), [r[1] for r in none]))
    print('# matches' if not bad and len(good) == 5 and all(r[0] == 'D' for r in none) else '# DIFFERS')
