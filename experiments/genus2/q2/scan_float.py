"""Written by an AI model (g2), not read by a person.
Float pre-scan (evidence only; the exact statements come from genus_cert.py): largest d with an integer S1 in [0,3d]
surviving all three normalised Miyaoka forms (S2 = S1^2/8), for gam = (g-1)/2^r."""
import numpy as np, sys
def minq(A, B, C):
    # vectorised exact-formula min on [0,1]
    m = np.minimum(C, A + B + C)
    v = np.where(A > 0, -B / (2 * np.where(A > 0, A, 1)), -1.0)
    inside = (v > 0) & (v < 1)
    mv = A * v * v + B * v + C
    return np.where(inside, np.minimum(m, mv), m)
def surv(d, gam):
    S1 = np.arange(0, 3 * d + 1, dtype=float); S2 = S1 ** 2 / 8
    gA, gB = -3 * gam, 6 * gam
    FV = minq(d*d/2 + 9*d/4 - S2/2 + gA, -3*d + gB + 0*S1, 27/4 + 0*S1)
    FZ = minq(d*d/2 + 9*d/4 - 3*S1/8 + gA, -3*d + 0.75*S1 + gB, 9/4 + 0*S1)
    FZ1 = minq(d*d/2 + 9*d/4 - S2/2 + gA, -3*d + 0.25*S1 + gB, 17/4 + 0*S1)
    ok = (FV >= -1e-12) & (FZ >= -1e-12) & (FZ1 >= -1e-12)
    return S1[ok]
for g in range(1, 7):
    for k in range(0, 4):
        gam = (g - 1) / 2 ** k
        if g == 1 and k > 0: continue
        last = None; streak = 0
        for d in range(1, 20001):
            s = surv(d, gam)
            if len(s): last = d; streak = 0
            else:
                streak += 1
                if streak > 500 and last is not None: break
        print('g=%d r=%d gam=%.4f  last surviving d ~ %s' % (g, k, gam, last)); sys.stdout.flush()
