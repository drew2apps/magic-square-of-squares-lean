"""Upper side of G1E (Computation 4.9), recomputed independently with NumPy.

At the slope c* (default -2) and the prime p (default 67108763):
  R_0j(x) = Res_u^(71,71)(M_0, M_j) for j = 1, 2, by evaluation at 33087 consecutive integers (vectorised
  Euclid on the binary forms, Sylvester determinant where Euclid's degree pattern breaks) and interpolation;
  then deg R_0j, the affine gcd mod p, its multiplicity at each affine special point, and the non-special part.
Independent of the programs in the repository: shares only the tensor file and the seed of the C_j.
"""
import os
import random
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import minors as MN  # noqa: E402

DX, DU = 233, 71
NPTS = 2 * DU * DX + 1   # 33087


def vpow(a, e, p):
    a = a % p
    r = np.ones_like(a)
    while e:
        if e & 1:
            r = r * a % p
        a = a * a % p
        e >>= 1
    return r


def coeff_matrix(M, p):
    C = np.zeros((DU + 1, DX + 1), dtype=np.int64)
    for (a, i), c in M.items():
        C[i, a] = c % p
    return C


def evaluate(Cm, xs, p):
    """values of the u-coefficients at the points xs: array (len(xs), DU+1)."""
    V = np.zeros((DU + 1, len(xs)), dtype=np.int64)
    for a in range(DX, -1, -1):
        V = (V * xs[None, :] + Cm[:, a:a + 1]) % p
    return V.T.copy()


def sylvester_res(f, g, n, p):
    """formal resultant of two forms of formal degree n (coefficient lists low->high), mod p."""
    N = 2 * n
    S = [[0] * N for _ in range(N)]
    for r in range(n):
        for k in range(n + 1):
            S[r][r + k] = int(f[n - k]) % p
            S[n + r][r + k] = int(g[n - k]) % p
    det = 1
    for col in range(N):
        piv = next((r for r in range(col, N) if S[r][col]), None)
        if piv is None:
            return 0
        if piv != col:
            S[col], S[piv] = S[piv], S[col]
            det = -det
        pv = S[col][col]
        det = det * pv % p
        inv = pow(pv, p - 2, p)
        for r in range(col + 1, N):
            if S[r][col]:
                fct = S[r][col] * inv % p
                row, prow = S[r], S[col]
                for k in range(col, N):
                    row[k] = (row[k] - fct * prow[k]) % p
    return det % p


def res_vectorised(A, B, p):
    """A, B: (npts, n+1) coefficient arrays (formal degree n). Returns values and a mask of points that
    need the Sylvester fallback."""
    n = A.shape[1] - 1
    bad = (A[:, n] == 0) | (B[:, n] == 0)
    res = np.ones(A.shape[0], dtype=np.int64)
    m = n
    A = A.copy()
    B = B.copy()
    while True:
        if n == 0:
            res = res * vpow(B[:, 0], m, p) % p
            break
        lb = B[:, n]
        bad |= lb == 0
        inv = vpow(np.where(lb == 0, 1, lb), p - 2, p)
        R = A.copy()
        for d in range(m, n - 1, -1):
            q = R[:, d] * inv % p
            R[:, d - n:d + 1] = (R[:, d - n:d + 1] - q[:, None] * B[:, 0:n + 1]) % p
        r = n - 1
        bad |= R[:, r] == 0
        sgn = -1 if (m * n) % 2 else 1
        res = res * vpow(lb, m - r, p) % p
        if sgn < 0:
            res = (-res) % p
        A, B, m, n = B, R[:, :n], n, r
    return res, bad


def interpolate_consecutive(vals, x0, p):
    """monomial coefficients of the polynomial of degree < len(vals) with values vals at x0, x0+1, ..."""
    N = len(vals)
    d = vals.copy()
    fwd = np.zeros(N, dtype=np.int64)
    fwd[0] = d[0]
    for k in range(1, N):
        d = (d[1:] - d[:-1]) % p
        fwd[k] = d[0]
    P = np.array([fwd[N - 1]], dtype=np.int64)
    for k in range(N - 1, 0, -1):
        inv = pow(k, p - 2, p)
        new = np.zeros(len(P) + 1, dtype=np.int64)
        new[1:] = P
        new[:-1] = (new[:-1] - ((x0 + k - 1) % p) * P) % p
        new = new * inv % p
        new[0] = (new[0] + fwd[k - 1]) % p
        P = new
    return P


def trim(a):
    nz = np.nonzero(a)[0]
    return a[:nz[-1] + 1] if len(nz) else a[:0]


def polymod(a, b, p):
    a = a.copy()
    db = len(b) - 1
    inv = pow(int(b[-1]), p - 2, p)
    for d in range(len(a) - 1, db - 1, -1):
        q = int(a[d]) * inv % p
        if q:
            a[d - db:d + 1] = (a[d - db:d + 1] - q * b) % p
    return trim(a[:db]) if db > 0 else a[:0]


def polygcd(a, b, p):
    a, b = trim(a), trim(b)
    while len(b):
        a, b = b, polymod(a, b, p)
    return a * pow(int(a[-1]), p - 2, p) % p


def multiplicity(G, x0, p):
    """order of vanishing of G at x0 (repeated synthetic division, vectorised)."""
    if x0 % p == 0:
        nz = np.nonzero(G)[0]
        return int(nz[0])
    k = 0
    g = G.copy()
    while len(g) > 1:
        n = len(g)
        idx = np.arange(n, dtype=np.int64)
        # powers x0^i by blocks
        pw = np.ones(n, dtype=np.int64)
        base = x0 % p
        e = idx.copy()
        b = np.full(n, base, dtype=np.int64)
        while e.any():
            pw = np.where(e & 1, pw * b % p, pw)
            b = b * b % p
            e >>= 1
        h = g * pw % p
        S = np.cumsum(h[::-1] % p)[::-1] % p          # S_k = sum_{i>=k} g_i x0^i
        if S[0] % p:
            break
        invx = pow(base, p - 2, p)
        ipw = np.ones(n, dtype=np.int64)
        e = idx.copy()
        b = np.full(n, invx, dtype=np.int64)
        while e.any():
            ipw = np.where(e & 1, ipw * b % p, ipw)
            b = b * b % p
            e >>= 1
        # q_{k-1} = S_k x0^{-k}, k = 1..n-1
        g = S[1:] * ipw[1:] % p
        k += 1
    return k


def main():
    path = sys.argv[1]
    c = int(sys.argv[2]) if len(sys.argv) > 2 else -2
    p = int(sys.argv[3]) if len(sys.argv) > 3 else 67108763
    t0 = time.time()
    names, T = MN.load_tensors(path)
    Ms = MN.minors_on_line(T, c, 5 - 2 * c)
    print(f'minors exact at c = {c}: {time.time() - t0:.0f}s', flush=True)
    Cs = [coeff_matrix(M, p) for M in Ms]
    X0 = 1000
    xs = np.arange(X0, X0 + NPTS, dtype=np.int64)
    V = [evaluate(Cm, xs, p) for Cm in Cs]
    print(f'evaluated: {time.time() - t0:.0f}s', flush=True)
    R = {}
    for j in (1, 2):
        vals, bad = res_vectorised(V[0], V[j], p)
        nb = int(bad.sum())
        for k in np.nonzero(bad)[0]:
            vals[k] = sylvester_res(V[0][k], V[j][k], DU, p)
        P = trim(interpolate_consecutive(vals, X0, p))
        # self-check at random points against the Sylvester determinant
        rnd = random.Random(7)
        for _ in range(3):
            xr = rnd.randrange(p)
            Ve = [evaluate(Cm, np.array([xr], dtype=np.int64), p)[0] for Cm in (Cs[0], Cs[j])]
            direct = sylvester_res(Ve[0], Ve[1], DU, p)
            via = 0
            for co in P[::-1]:
                via = (via * xr + int(co)) % p
            assert direct == via, ('interpolation check failed', j, xr)
        R[j] = P
        print(f'R0{j}: degree {len(P) - 1} (fallback points {nb}); check at 3 random points ok; {time.time() - t0:.0f}s',
              flush=True)
    G = polygcd(R[1], R[2], p)
    dG = len(G) - 1
    zpow = min(2 * DU * DX - (len(R[1]) - 1), 2 * DU * DX - (len(R[2]) - 1))
    print(f'affine gcd degree {dG}; homogeneous gcd degree D_p = {dG} + {zpow} = {dG + zpow}; {time.time() - t0:.0f}s',
          flush=True)
    import local as LO
    from fractions import Fraction as Fr
    tot = 0
    for name, x0, centres in LO.special_layout(c):
        if x0 is None:
            continue
        xm = x0.numerator * pow(x0.denominator % p, p - 2, p) % p
        mu = multiplicity(G, xm, p)
        tot += mu
        print(f'  multiplicity at {name:7s} (x = {x0}): {mu}')
    print(f'sum over affine special points {tot}; non-special part degree {dG - tot}; total {time.time() - t0:.0f}s')


if __name__ == '__main__':
    main()
