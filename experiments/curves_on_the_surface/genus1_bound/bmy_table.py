"""Written by an AI model (g1c), not read by a person.
Companion to bmy_bound.py, Part 6 refined.  Genus-1 orbit D, plane degree d, triple-point data S1 = sum nu_P,
with the adversarial (smallest possible) S2 = S1^2/8.  F_V and F_V~ from bmy_bound.py with chi = 0:
  F_V(al)  = 9/4 - 3 al d + (3/4) al S1 + al^2 (9d/4 + d^2/2) - (3/32) al^2 S1^2
  F_V~(al) = 27/4 - 3 al d + al^2 (9d/4 + d^2/2) - (1/16) al^2 S1^2
For each d: the S1 in [0, 3d] (grid of step d/200) for which neither is negative for any al in (0, 1]
('survivors'), and over the other S1 the largest value of the smallest violating al (so: a genus-1 curve with this
d must have a pair that is not log canonical at that al, or be a survivor).  Floats for the table only.
"""
import math
def smallest_neg(A, B, C):
    # smallest al in (0,1] with A al^2 + B al + C < 0 (C > 0); None if none
    if abs(A) < 1e-15:
        if B < 0:
            r = -C / B
            return r if r < 1 else None
        return None
    disc = B * B - 4 * A * C
    if A > 0:
        if disc <= 0:
            return None
        r1 = (-B - math.sqrt(disc)) / (2 * A); r2 = (-B + math.sqrt(disc)) / (2 * A)
        if r2 <= 0 or r1 >= 1:
            return None
        return max(r1, 0.0)
    # A < 0: negative outside roots; smallest positive al beyond the positive root
    roots = sorted([(-B - math.sqrt(disc)) / (2 * A), (-B + math.sqrt(disc)) / (2 * A)]) if disc > 0 else []
    pos = [r for r in roots if r > 0]
    if not pos:
        return None if disc > 0 else 0.0
    r = pos[0] if len(pos) == 1 else pos[1] if roots[0] > 0 else pos[0]
    return r if r < 1 else None
print('d  | surviving S1/d (S2 = S1^2/8)           | max over violated S1 of smallest violating alpha (and alpha*d)')
for d in list(range(5, 31)) + [40, 60, 100]:
    surv = []; amax = 0.0
    for k in range(0, 601):
        S1 = 3 * d * k / 600
        aV = smallest_neg(9 * d / 4 + d * d / 2 - 3 / 32 * S1 * S1, -3 * d + 0.75 * S1, 9 / 4)
        aT = smallest_neg(9 * d / 4 + d * d / 2 - 1 / 16 * S1 * S1, -3 * d, 27 / 4)
        cands = [x for x in (aV, aT) if x is not None]
        if not cands:
            surv.append(S1 / d)
        else:
            amax = max(amax, min(cands))
    # compress survivors into intervals
    iv = []
    for s in surv:
        if iv and abs(s - iv[-1][1]) < 3 / 600 + 1e-9:
            iv[-1][1] = s
        else:
            iv.append([s, s])
    print('%3d | %-38s | %.4f (%.3f)' % (d, ' '.join('[%.3f,%.3f]' % tuple(x) for x in iv) or 'none', amax, amax * d))
