#!/usr/bin/env python3
"""Written by an AI model (X8), not read by a person.

Theorem B (claimed; proof by hand in the report): for r > s > 0 coprime of opposite parity,
a = r^2 + 2rs - s^2, b = |r^2 - 2rs - s^2|, k = r^2 + s^2 and E = E(a, b): y^2 = x(x + a^2)(x - b^2),

    dim_F2 Sel_2(E) = 2 + dim ker M(a, b, k),

M the symmetric F2 matrix on the primes  P = P_a+ (primes = 1 mod 8 of a) | P_b | P_k  with
entry [q/p] (1 if the Legendre symbol (q/p) = -1) between p, q in different blocks and 0 inside a block.
The twist E^(-1) = E(b, a).

This script (exact integers; PARI only to factor, each prime proved) compares
  (1) redei_dim with explicit_selmer.explicit_dim (the local-image description), and
  (2) with indep_rank.full_two_descent (local images sampled at every bad place) and
  (3) with PARI's ellrank (R + s = 2-Selmer rank, a separate program), on all (r, s) with r <= RMAX.
"""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[2]
import sys, json
from math import gcd
sys.path.insert(0, str(_I16A_HERE))
sys.path.insert(0, str(_I16A_ROOT)+"/scripts/census/second_descent")
import indep_rank as IR
import explicit_selmer as X

def leg(q, p):
    return 0 if IR.legendre(q, p) == 1 else 1

def redei_matrix(a, b, k):
    Pa = sorted(p for p in (IR.factor_proved(a) if a > 1 else {}) if p % 8 == 1)
    Pb = sorted(IR.factor_proved(b)) if b > 1 else []
    Pk = sorted(IR.factor_proved(k)) if k > 1 else []
    blocks = [(p, 0) for p in Pa] + [(p, 1) for p in Pb] + [(p, 2) for p in Pk]
    M = [[0 if bp == bq else leg(q, p) for (q, bq) in blocks] for (p, bp) in blocks]
    return M, blocks

def f2_rank(M):
    rows = [int("".join(map(str, r)), 2) if r else 0 for r in M]
    return len(IR.f2_span([x for x in rows if x]))

def redei_dim(a, b, k):
    M, bl = redei_matrix(a, b, k)
    for i in range(len(M)):
        for j in range(len(M)):
            assert M[i][j] == M[j][i]          # reciprocity: the matrix is symmetric
    return 2 + len(M) - f2_rank(M)

def pari_sel(a, b):
    E = IR.pari.ellinit([0, a * a - b * b, 0, -a * a * b * b, 0])
    R = IR.pari.ellrank(E)
    return int(R[1]) + int(R[2])

if __name__ == "__main__":
    RMAX = int(sys.argv[1]); full = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    n = bad = 0
    for r in range(2, RMAX + 1):
        for s in range(1, r):
            if gcd(r, s) != 1 or (r - s) % 2 == 0:
                continue
            a, b, k = r*r + 2*r*s - s*s, abs(r*r - 2*r*s - s*s), r*r + s*s
            for (x, y, tag) in ((a, b, "E"), (b, a, "T")):
                d1 = redei_dim(x, y, k)
                d2 = X.explicit_dim(x, y, k)
                ok = d1 == d2
                if full:
                    d3, _ = IR.full_two_descent((0, -x * x, y * y))
                    d4 = 2 + pari_sel(x, y)
                    ok = ok and d3 == d1 and d4 == d1
                n += 1
                if not ok:
                    bad += 1
                    print("MISMATCH", r, s, tag, d1, d2)
    print("RMAX", RMAX, "full" if full else "redei-vs-explicit", "curves", n, "mismatches", bad)
