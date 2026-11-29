#!/usr/bin/env python3
"""Written by an AI model (z39), not read by a person.

b_mwsieve.py takes lambda1 = min of the height form over the box |b_i| <= 12.  Is that the minimum of the lattice?
For some clean rank-2/3 cases of b_mwsieve.txt: PARI ellrank (setrand(1)), ellsaturation(., 100), ellheightmatrix,
then (i) the box minimum as b_mwsieve.py computes it, (ii) qfminim(H, , , 2) (PARI's minimum of a real form),
(iii) the smallest eigenvalue mu of H and the box-completeness test 169*mu >= box minimum.  Computed (PARI).
"""
import itertools, math, sys
import cypari2
pari = cypari2.Pari()
pari.allocatemem(2 * 10**9)


def sqfree(n):
    f = pari.factor(abs(n))
    r = 1
    for i in range(len(f[0])):
        if int(f[1][i]) % 2:
            r *= int(f[0][i])
    return r


def ABd(P):
    P1, P2 = P
    NP = P1 * P1 + P2 * P2
    return NP + 4 * P1 * P2, NP - 4 * P1 * P2, sqfree(NP)


def roots(P, nm):
    A, B, d = ABd(P)
    return {"E1": (0, -d * A, -d * B), "E3": (0, -A * A, -B * B), "E4": (-d * A * B, -d * A * A, -d * B * B)}[nm]


CASES = [((-119, 120), "E1", 5.3), ((41, 840), "E1", 6.73), ((241, 1921), "E1", 3.6), ((-1279, 3761), "E1", 3.92),
         ((1081, 840), "E4", 10.6), ((-31, 17), "E3", 2.39), ((31, 41), "E1", 3.58), ((-799, 881), "E1", 3.37),
         ((7, 16), "E3", 7.72), ((5, 12), "E3", 7.52)]
print("Written by an AI model (z39), not read by a person.  Output of lambda_check.py (computed (PARI)).")
for P, nm, printed in CASES:
    e = sorted(roots(P, nm))
    s1 = sum(e); s2 = e[0] * e[1] + e[0] * e[2] + e[1] * e[2]; s3 = e[0] * e[1] * e[2]
    E = pari.ellinit([0, -s1, 0, s2, -s3])
    pari.setrand(1)
    res = None
    for eff in (1, 3):
        r = pari.ellrank(E, eff)
        lo, hi, pts = int(r[0]), int(r[1]), r[3]
        if lo == hi == len(pts):
            res = (lo, pari.ellsaturation(E, pts, 100))
            break
    if res is None:
        print(f"P = {P} {nm}: ellrank bounds not equal here; skipped")
        continue
    rk, pts = res
    H = pari.ellheightmatrix(E, pts)
    Hf = [[float(H[i][j]) for j in range(rk)] for i in range(rk)]
    box = min(sum(Hf[i][j] * b[i] * b[j] for i in range(rk) for j in range(rk))
              for b in itertools.product(range(-12, 13), repeat=rk) if any(b))
    qm = float(pari("qfminim(%s,,,2)" % str(H))[1]) if rk > 1 else Hf[0][0]
    mu = min(float(x) for x in pari.qfjacobi(H)[0]) if rk > 1 else Hf[0][0]
    print(f"P = {P} {nm}: rank {rk}; box min {box:.6g}; qfminim {qm:.6g}; printed lambda1 {printed}; "
          f"smallest eigenvalue {mu:.4g}; 169*mu >= box min: {169 * mu >= box}")
