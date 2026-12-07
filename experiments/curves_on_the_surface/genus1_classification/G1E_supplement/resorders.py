"""Orders of the two resultants R_01, R_02 themselves (not only of their gcd) at the affine special points of the
line of slope c* (default -2), computed modulo the prime p (default 67108763).

The order modulo p of a polynomial with integer coefficients is an upper bound for its order over Q at the same
rational point (reduction can only add roots). Together with the lower bounds lambda_j of the paper this brackets
the true order. Not used in the proof; answers how sharp the Newton bounds are for the individual resultants.

    python3 -I resorders.py TENSORS [c] [p]
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import time
import random
import numpy as np
import minors as MN
import modp as MP
import local as LO


def main():
    path = sys.argv[1]
    c = int(sys.argv[2]) if len(sys.argv) > 2 else -2
    p = int(sys.argv[3]) if len(sys.argv) > 3 else 67108763
    t0 = time.time()
    names, T = MN.load_tensors(path)
    Ms = MN.minors_on_line(T, c, 5 - 2 * c)
    Cs = [MP.coeff_matrix(M, p) for M in Ms]
    X0 = 1000
    xs = np.arange(X0, X0 + MP.NPTS, dtype=np.int64)
    V = [MP.evaluate(Cm, xs, p) for Cm in Cs]
    R = {}
    for j in (1, 2):
        vals, bad = MP.res_vectorised(V[0], V[j], p)
        for k in np.nonzero(bad)[0]:
            vals[k] = MP.sylvester_res(V[0][k], V[j][k], MP.DU, p)
        R[j] = MP.trim(MP.interpolate_consecutive(vals, X0, p))
        print(f'R0{j}: degree {len(R[j]) - 1}; {time.time() - t0:.0f}s', flush=True)
    G = MP.polygcd(R[1], R[2], p)
    print(f'{"point":8s} {"x":>6s} {"ord R01":>8s} {"ord R02":>8s} {"ord gcd":>8s}')
    s1 = s2 = 0
    for name, x0, centres in LO.special_layout(c):
        if x0 is None:
            continue
        xm = x0.numerator * pow(x0.denominator % p, p - 2, p) % p
        o1, o2, og = (MP.multiplicity(F, xm, p) for F in (R[1], R[2], G))
        s1 += o1
        s2 += o2
        print(f'{name:8s} {str(x0):>6s} {o1:8d} {o2:8d} {og:8d}')
    print(f'sum over affine special points: R01 {s1}, R02 {s2}; at infinity each R0j has order '
          f'{2 * MP.DU * MP.DX - (len(R[1]) - 1)} and {2 * MP.DU * MP.DX - (len(R[2]) - 1)}; '
          f'total {time.time() - t0:.0f}s')


if __name__ == '__main__':
    main()
