"""Regularity of the nine tensors along the exceptional lines E_p over the five affine triple points p,
by the explicit criterion of Appendix A of the paper (independent of the programs cited for Computation 3.2).

In the chart x = x0 + t, y = y0 + t*s at p = (x0, y0) one has dx = dt, dy = s dt + t ds, D = t^3 * (unit), and
    eta = sum_K t^(24-K) S_K(t, s) / D^12 * dt^K ds^(24-K),
    S_K = sum_{k <= K} binom(24-k, K-k) s^(K-k) A_k(x0 + t, y0 + t s).
Proposition 3.1 (e = 2) asks 2*ord_t(c_K) + K >= 0, that is 2*ord_t S_K >= 24 + K, for K = 0..24.
Only the t-degrees <= 23 of S_K matter. The program prints, for each tensor and point, the order o of the A_k at p
(the least total degree in x - x0, y - y0), the least t-degree of each S_K, and whether every condition holds.
With --dump it also writes the parts of A_k of total degree o..23 at the origin for pp_2 (the data a reader needs
to check the identities by hand or with any computer algebra system).

    python3 -I regtriple.py TENSORS [--dump FILE]
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from math import comb
import minors as MN

TOP = 23


def pmul(a, b):
    r = {}
    for (i, j), c in a.items():
        for (k, l), d in b.items():
            key = (i + k, j + l)
            r[key] = r.get(key, 0) + c * d
    return {k: v for k, v in r.items() if v}


def ppow(a, n):
    r = {(0, 0): 1}
    for _ in range(n):
        r = pmul(r, a)
    return r


X = {(3, 0): 1, (1, 0): -1}
Y = {(0, 3): 1, (0, 1): -1}
WK = [pmul(ppow(X, 12 - k // 2), ppow(Y, 12 - (24 - k) // 2)) for k in range(25)]


def shift_low(P, x0, y0, top=TOP):
    """coefficients of P(x0 + X, y0 + Y) in X^i Y^j with i + j <= top."""
    r = {}
    for (a, b), c in P.items():
        for i in range(min(a, top) + 1):
            ci = comb(a, i) * x0 ** (a - i)
            if ci == 0:
                continue
            for j in range(min(b, top - i) + 1):
                cj = comb(b, j) * y0 ** (b - j)
                if cj:
                    r[(i, j)] = r.get((i, j), 0) + c * ci * cj
    return {k: v for k, v in r.items() if v}


def to_ts(Psh):
    """X = t, Y = t s: X^i Y^j -> t^(i+j) s^j; returns {(deg_t, deg_s): coeff}."""
    return {(i + j, j): c for (i, j), c in Psh.items()}


def main():
    path = sys.argv[1]
    dump = sys.argv[sys.argv.index('--dump') + 1] if '--dump' in sys.argv else None
    names, T = MN.load_tensors(path)
    pts = [(0, 0), (1, 1), (-1, -1), (1, -1), (-1, 1)]
    allok = True
    for n, qk in zip(names, T):
        A = [pmul(WK[k], qk[k]) for k in range(25)]
        for (x0, y0) in pts:
            low = [to_ts(shift_low(A[k], x0, y0)) for k in range(25)]
            o = min((dt for L in low for (dt, ds) in L), default=TOP + 1)   # 24 means >= 24
            ords = []
            ok = True
            for K in range(25):
                S = {}
                for k in range(K + 1):
                    b = comb(24 - k, K - k)
                    for (dt, ds), c in low[k].items():
                        key = (dt, ds + K - k)
                        S[key] = S.get(key, 0) + b * c
                S = {k: v for k, v in S.items() if v}
                ot = min((dt for (dt, ds) in S), default=TOP + 1)   # >= 24 if nothing up to degree 23
                ords.append(ot)
                if 2 * ot < 24 + K:
                    ok = False
            allok &= ok
            print(f'{n} p=({x0:2d},{y0:2d}) o={o} ord_t S_K (K=0..24; 24 means >=24): {ords} '
                  f'{"ok" if ok else "FAIL"}', flush=True)
            if dump and n == 'pp_2' and (x0, y0) == (0, 0):
                with open(dump, 'w') as fh:
                    fh.write('# pp_2 at p = (0,0): coefficients of A_k(X, Y) in X^i Y^j with o <= i + j <= 23\n')
                    fh.write('# columns: k i j coefficient\n')
                    for k in range(25):
                        Lsh = shift_low(A[k], 0, 0)
                        for (i, j) in sorted(Lsh):
                            fh.write(f'{k} {i} {j} {Lsh[(i, j)]}\n')
    print('all conditions hold' if allok else 'SOME CONDITION FAILS')


if __name__ == '__main__':
    main()
