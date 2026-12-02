"""Written by an AI model (g1c), not read by a person. Float probe (not a proof): largest d with a real survivor sigma."""
import math
def qmin(A, B, C):
    v = [C, A + B + C]
    if A > 0:
        x = -B / (2 * A)
        if 0 < x < 1: v.append(C - B * B / (4 * A))
    return min(v)
def surv(d, s1):
    s2 = s1 * s1 / 8
    return (qmin(d*d/2 + 9*d/4 - s2/2, -3*d, 27/4) >= 0 and
            qmin(d*d/2 + 9*d/4 - 3*s1/8, -3*d + 3*s1/4, 9/4) >= 0 and
            qmin(d*d/2 + 9*d/4 - s2/2, -3*d + s1/4, 17/4) >= 0)
for d in range(148, 162):
    ss = [k / 100000 for k in range(100000, 125000) if surv(d, d * k / 100000)]
    print(d, ('sigma in [%.5f, %.5f]' % (ss[0], ss[-1])) if ss else 'none')
