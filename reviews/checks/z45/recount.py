#!/usr/bin/env python3
"""Written by an AI model (z45), not read by a person.

Recount of X8's coverage numbers (R5) with z45's own code for (A) and (B):
  square-type ratios (r > s > 0 coprime, opposite parity), (M, N) = (max, min) of (r^2 - s^2, 2rs), M <= MMAX;
  (A)  Cand(M, N) == {sqf(2MN)}, Cand written here from THEOREM_E_LEAN_READY.md section 1 (not theorem_e.py);
  (B)  M(a, b, k) or M(b, a, k) invertible over F2 (own Redei matrix, test_B.py);
  (A') Cand ∩ R == {sqf(2MN)}, R the radical of Theta on S'(E_08): the radical test is the REPOSITORY's
       famlib.in_radical (note2's Sprime/Theta), not independent of X8 (X8 used the same library).
Also lists which of the nine open census ratios satisfy what.
"""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[2]
import sys, math, itertools
from math import gcd
sys.path.insert(0, str(_I16A_HERE))
import descent as D
from test_B import redei_kernel_dim

def fac(x):
    x = abs(int(x))
    if x <= 1:
        return {}
    F = D.pari.factor(x)
    return {int(p): int(e) for p, e in zip(F[0], F[1])}

def sqf(x):
    return math.prod(p for p, e in fac(x).items() if e % 2)

def cand(m, n):
    assert m > n > 0 and gcd(m, n) == 1
    mn = m * n
    H2 = mn % 4 == 0 or (mn % 2 == 1 and ((m - n) % 8 == 0 or (m + n) % 8 == 0))
    if not H2:
        return set()
    f = fac(mn)
    P3 = [p for p, e in f.items() if p % 8 in (3, 5) and e % 2]
    P1 = [p for p in f if p % 8 in (1, 7)]
    eps = 2 if (mn % 2 == 0 and f[2] % 2 == 0) else 1
    base = eps * math.prod(P3)
    Q = [q for q in set(fac(m * m - n * n)) | set(fac(m * m + n * n)) if q % 4 == 1]
    out = set()
    for T in itertools.product((0, 1), repeat=len(P1)):
        d = base * math.prod(p for p, t in zip(P1, T) if t)
        if mn % 2 == 1 and d % 8 not in (1, 7):
            continue
        if all(pow(d % q, (q - 1) // 2, q) == 1 for q in Q):
            out.add(d)
    return out

def main(MMAX, do_G):
    if do_G:
        sys.path.insert(0, str(_I16A_ROOT)+"/experiments/local_laws_and_pairings/pairing_conjecture")
        import famlib as FL
    c = dict(total=0, A=0, B=0, BE=0, BT=0, AB=0, Ap=0, ApB=0)
    open9 = {(195, 28), (223, 167), (609, 200), (809, 409), (861, 620), (440, 279), (719, 161), (627, 364), (991, 263)}
    seen9 = {}
    for r in range(2, 2 * int(math.isqrt(MMAX)) + 3):
        for s in range(1, r):
            if gcd(r, s) != 1 or (r - s) % 2 == 0:
                continue
            m, n = r * r - s * s, 2 * r * s
            M, N = max(m, n), min(m, n)
            if M > MMAX:
                continue
            a, b, k = r * r + 2 * r * s - s * s, abs(r * r - 2 * r * s - s * s), r * r + s * s
            c["total"] += 1
            C = cand(M, N)
            t = sqf(2 * M * N)
            assert t in C, (M, N, C)
            A = C == {t}
            BE = redei_kernel_dim(a, b, k)[0] == 0
            BT = redei_kernel_dim(b, a, k)[0] == 0
            B = BE or BT
            c["A"] += A; c["B"] += B; c["BE"] += BE; c["BT"] += BT; c["AB"] += A and B
            if do_G:
                rad = {d for d in C if FL.in_radical(M, N, d)}
                assert t in rad, (M, N)
                Ap = rad == {t}
                c["Ap"] += Ap; c["ApB"] += Ap and B
            if (M, N) in open9 or (a, b) in open9:
                seen9[(M, N)] = dict(rs=(r, s), abk=(a, b, k), Cand=sorted(C), A=A, BE=BE, BT=BT,
                                      Ap=(Ap if do_G else None))
    print("MMAX", MMAX, c)
    for key, v in sorted(seen9.items()):
        print("  open-census ratio", key, v)

if __name__ == "__main__":
    main(int(sys.argv[1]), len(sys.argv) > 2 and sys.argv[2] == "G")
