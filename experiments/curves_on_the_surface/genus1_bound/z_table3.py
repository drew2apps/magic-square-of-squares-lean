"""Written by an AI model (g1c), not read by a person.
Same three inequalities as z_table2.py, but the minimum over a in [0,1] of each quadratic is computed exactly
(vertex or endpoint, Fractions), so large d is cheap.  Prints, for each d, the surviving S1 range (S2 = S1^2/8 and
also S2 = its true minimum over integer nu_P >= 0 with sum S1 over 8 points, which is >= S1^2/8)."""
from fractions import Fraction as Fr
def qmin(A, B, C):
    # min over a in [0,1] of A a^2 + B a + C
    vals = [C, A + B + C]
    if A > 0:
        v = -B / (2 * A)
        if 0 < v < 1:
            vals.append(C - B * B / (4 * A))
    return min(vals)
def S2min_int(S1):
    q, r = divmod(S1, 8)
    return r * (q + 1) ** 2 + (8 - r) * q * q
def surv(d, S1, S2):
    fz = qmin(Fr(d*d, 2) + Fr(9*d, 4) - Fr(3, 8)*S1, -3*d + Fr(3, 4)*S1, Fr(9, 4))
    fz1 = qmin(Fr(d*d, 2) + Fr(9*d, 4) - Fr(S2, 2), -3*d + Fr(1, 4)*S1, Fr(17, 4))
    ft = qmin(Fr(d*d, 2) + Fr(9*d, 4) - Fr(S2, 2), Fr(-3*d), Fr(27, 4))
    return fz >= 0 and fz1 >= 0 and ft >= 0
last = {}
for mode in ('S1^2/8', 'integer nu'):
    lastd = None
    rows = []
    for d in range(1, 801):
        s = []
        for S1 in range(0, 3*d + 1):
            S2 = Fr(S1*S1, 8) if mode == 'S1^2/8' else S2min_int(S1)
            if surv(d, S1, S2):
                s.append(S1)
        if s:
            lastd = d
        if d in (5, 10, 20, 40, 60, 80, 100, 120, 150, 200, 300, 400, 600, 800) or (s and d > 100 and d % 25 == 0):
            rows.append('%4d | %s' % (d, '%d..%d (%d values; S1/d in [%.3f,%.3f])' % (s[0], s[-1], len(s), s[0]/d, s[-1]/d) if s else 'none'))
    print('mode S2 =', mode)
    print('\n'.join(rows))
    print('largest d (<= 800) with a survivor:', lastd)
