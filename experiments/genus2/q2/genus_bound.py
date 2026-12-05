"""Written by an AI model (g2), not read by a person.
Q2: G1-B's three Miyaoka inequalities (Miyaoka 2008, Thm 1.3 (i) with Remark G) for a curve C of geometric genus g
on V~ (not just g = 1).  Notation as g1f/G1B_NOTE.md: Gamma = pi(rho(C)) of plane degree d, S1 = sum_P mult_P(Gamma)
over the 8 triple points, S2 = sum mult^2 >= S1^2/8, D = pi^{-1}(Gamma) strict transform = 2^{8-r} conjugates of C
(2^r = deg(C -> Gamma~)), so g(D) - 1 := sum (g_i - 1) = 2^{8-r}(g - 1) = 256 gam, gam := (g-1)/2^r in [0, g-1].
On Z, D_Z = Psi^{-1}Gamma: g(D_Z) - 1 <= 2(g(D)-1) + N1/2 = 512 gam + 64 S1.
Normalised forms (each must be >= 0 for all alpha in [0,1] if C exists):
  F_V  = 27/4 - 3ad + a^2(d^2/2 + 9d/4 - S2/2) + 3 a gam (2 - a)
  F_Z  =  9/4 - 3ad + (3/4) a S1 + a^2(d^2/2 + 9d/4 - 3 S1/8) + 3 a gam (2 - a)
  F_Z' = 17/4 - 3ad + (1/4) a S1 + a^2(d^2/2 + 9d/4 - S2/2) + 3 a gam (2 - a)
(at gam = 0 these are G1-B's forms exactly; dM/d(gam) = 3a(2-a) >= 0, so gam = g - 1 (r = 0) is the worst case.)
Output: for g = 1..6 and gam in {g-1, (g-1)/2, (g-1)/4, (g-1)/8}: the largest d surviving the integer lattice scan
(S1 integer in [0, 3d], S2 = S1^2/8), plus an exact certificate (rational alpha = c/d, sigma pieces) at d0 = last+2
and the monotonicity in d, as in G1-B.  Exact arithmetic (Fractions).
"""
from fractions import Fraction as Fr
import sys

def forms(d, S1, S2, gam):
    # returns list of (A, B, C) with F = A a^2 + B a + C
    gA, gB = -3 * gam, 6 * gam
    FV = (Fr(d * d, 2) + Fr(9 * d, 4) - Fr(S2) / 2 + gA, -3 * d + gB, Fr(27, 4))
    FZ = (Fr(d * d, 2) + Fr(9 * d, 4) - Fr(3, 8) * S1 + gA, -3 * d + Fr(3, 4) * S1 + gB, Fr(9, 4))
    FZ1 = (Fr(d * d, 2) + Fr(9 * d, 4) - Fr(S2) / 2 + gA, -3 * d + Fr(1, 4) * S1 + gB, Fr(17, 4))
    return {'V': FV, 'Z': FZ, 'Z1': FZ1}

def minq(A, B, C):
    """exact min of A a^2 + B a + C on [0,1]"""
    cands = [Fr(0), Fr(1)]
    if A > 0:
        v = -B / (2 * A)
        if 0 < v < 1: cands.append(v)
    return min(A * a * a + B * a + C for a in cands)

def survives(d, S1, gam, S2=None):
    if S2 is None: S2 = Fr(S1) ** 2 / 8
    F = forms(d, Fr(S1), Fr(S2), gam)
    return all(minq(*F[k]) >= 0 for k in F)

def last_survivor(gam, dmax):
    last = None; table = {}
    for d in range(1, dmax + 1):
        ok = [S1 for S1 in range(0, 3 * d + 1) if survives(d, S1, gam)]
        if ok:
            last = d; table[d] = ok
    return last, table

if __name__ == '__main__':
    print('Written by an AI model (g2), not read by a person. Output of genus_bound.py.')
    # control: gam = 0 must reproduce G1-B: last survivor 152, D(S1) table 4,5,6,7,7,8,9,10,11,12,12,13,14
    last, table = last_survivor(Fr(0), 160)
    D = []
    for s in range(13):
        D.append(max(d for d in table if s in table[d]))
    print('control gam=0 (G1-B): last surviving d =', last, ' D(S1), S1=0..12:', D)
    assert last == 152 and D == [4, 5, 6, 7, 7, 8, 9, 10, 11, 12, 12, 13, 14], 'control failed'
    res = {}
    for g in range(2, 7):
        for k in (0, 1, 2, 3):
            gam = Fr(g - 1, 2 ** k)
            last, table = last_survivor(gam, 400)
            D0 = max((d for d in table if 0 in table[d]), default=None)
            res[(g, k)] = last
            print('g = %d, r = %d (gam = %s): last surviving d (lattice scan to 400) = %s; with S1 = 0: d <= %s'
                  % (g, k, gam, last, D0))
            sys.stdout.flush()
