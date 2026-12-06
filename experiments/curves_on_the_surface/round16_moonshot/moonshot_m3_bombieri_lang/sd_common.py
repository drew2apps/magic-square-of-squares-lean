"""Written by an AI model, not read by a person.

Orbifold symmetric differentials on (P^2, half of an arrangement of lines), by linear algebra modulo a prime.

Space H_m^T (T an even subset of the lines): rational symmetric m-differentials eta on P^2 such that
eta * sqrt(prod_{i in T} l_i) pulls back to a regular symmetric differential on the smooth locus of the
(Z/2)^k-cover branched along the lines (the isotypic piece of the character T).  Local condition along a line
l (f = l, s a transversal coordinate): the coefficient of (df)^k ds^(m-k) has a pole of order at most
    floor(k/2)      if l is not in T,        floor((k+1)/2)   if l is in T
(MOONSHOT_M3.md, section 10).  The line at infinity Z0 = 0 is not a branch line; affine coordinates
X = Z1/Z0, Y = Z2/Z0.  Ansatz: eta = sum_j P_j(X,Y) dX^j dY^(m-j) / prod_i l_i^(e_i), e_i the largest allowed pole,
deg P_j <= N = sum e_i - m - |T|/2 (regularity at infinity of eta*sqrt(..) forces this bound; the remaining
conditions at infinity are 'Z0^m divides the homogeneous bracket', written out as linear equations).

All arithmetic modulo a prime P < 2^26 (exact in doubles); the row reduction is the C routine sd_rref.c,
compiled with gcc into this folder at first use.  A dimension found modulo P is an upper bound for the
dimension over Q; dimension 0 modulo P proves dimension 0 over Q.
"""
import ctypes
import subprocess
from math import comb
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PRIME = 67108859            # largest prime below 2^26


def _lib():
    so = HERE / '_sd_rref.so'
    src = HERE / 'sd_rref.c'
    if not so.exists() or so.stat().st_mtime < src.stat().st_mtime:
        subprocess.check_call(['gcc', '-O3', '-march=native', '-shared', '-fPIC', '-o', str(so), str(src), '-lm'])
    lib = ctypes.CDLL(str(so))
    lib.sd_rref.restype = ctypes.c_int
    lib.sd_rref.argtypes = [ctypes.POINTER(ctypes.c_double), ctypes.c_int, ctypes.c_int, ctypes.c_double,
                            ctypes.POINTER(ctypes.c_int)]
    return lib


def rref(A, p=PRIME):
    """A: integer array (R x C) modulo p.  Returns (rank, pivot columns, reduced matrix as float array)."""
    A = np.ascontiguousarray(np.asarray(A) % p, dtype=np.float64)
    R, C = A.shape
    piv = (ctypes.c_int * max(R, 1))()
    rank = _lib().sd_rref(A.ctypes.data_as(ctypes.POINTER(ctypes.c_double)), R, C, float(p), piv)
    return rank, list(piv[:rank]), A


def nullspace(A, p=PRIME):
    """basis (list of int64 vectors mod p) of the right kernel of A modulo p."""
    rank, piv, Rr = rref(A, p)
    C = Rr.shape[1]
    free = [c for c in range(C) if c not in set(piv)]
    basis = []
    for fcol in free:
        v = np.zeros(C, dtype=np.int64)
        v[fcol] = 1
        for i, pc in enumerate(piv):
            v[pc] = (-int(Rr[i, fcol])) % p
        basis.append(v)
    return rank, basis


def inv(a, p=PRIME):
    return pow(int(a) % p, p - 2, p)


class Problem:
    """lines: list of integer triples (c0, c1, c2), the line c0 Z0 + c1 Z1 + c2 Z2 = 0; all with c2 != 0 mod p
    and none equal to Z0 = 0.  T: set of indices of lines (even size)."""

    def __init__(self, lines, m, T=(), p=PRIME):
        self.lines, self.m, self.T, self.p = [tuple(l) for l in lines], m, frozenset(T), p
        assert len(self.T) % 2 == 0
        self.e = [(m + 1) // 2 if i in self.T else m // 2 for i in range(len(lines))]
        self.N = sum(self.e) - m - len(self.T) // 2
        N = self.N
        self.mons = [(a, b) for a in range(N + 1) for b in range(N + 1 - a)] if N >= 0 else []
        self.monidx = {ab: n for n, ab in enumerate(self.mons)}
        self.nm = len(self.mons)
        self.ncols = (m + 1) * self.nm

    def allowed(self, i, k):
        return (k + 1) // 2 if i in self.T else k // 2

    def col(self, j, a, b):
        return j * self.nm + self.monidx[(a, b)]

    # ---- equations ---------------------------------------------------------------------------------------
    def rows_infinity(self):
        m, N, p = self.m, self.N, self.p
        rows = []
        for r in range(m + 1):
            for r2 in range(m + 1 - r):
                for A in range(N + m + 1):
                    for B in range(max(0, N + 1 - A), N + m + 1 - A):
                        row = {}
                        for j in range(r, m - r2 + 1):
                            a, b = A - j + r, B - m + j + r2
                            if a < 0 or b < 0 or a + b > N:
                                continue
                            row[self.col(j, a, b)] = comb(j, r) * comb(m - j, r2) % p
                        if row:
                            rows.append(row)
        M = np.zeros((len(rows), self.ncols), dtype=np.int64)
        for n, row in enumerate(rows):
            for c, v in row.items():
                M[n, c] = v
        return M

    def rows_line(self, i):
        m, N, p = self.m, self.N, self.p
        c0, c1, c2 = self.lines[i]
        assert c2 % p != 0
        ic2 = inv(c2, p)
        npts = N + 2
        S = np.arange(1, npts + 1, dtype=np.int64)                       # sample values of s = X
        Y = (-(c0 + c1 * S) % p) * ic2 % p
        avals = np.array([a for a, b in self.mons], dtype=np.int64)
        bvals = np.array([b for a, b in self.mons], dtype=np.int64)
        # powers
        Xpow = np.ones((npts, N + 1), dtype=np.int64)
        Ypow = np.ones((npts, N + 1), dtype=np.int64)
        for d in range(1, N + 1):
            Xpow[:, d] = Xpow[:, d - 1] * S % p
            Ypow[:, d] = Ypow[:, d - 1] * Y % p
        blocks = []
        for k in range(m + 1):
            order = self.e[i] - self.allowed(i, k)
            if order <= 0:
                continue
            for l in range(order):
                # jet[pt, mon] = X0^a * C(b,l) * Y0^(b-l) * c2^(-l)
                cb = np.array([comb(int(b), l) % p for b in bvals], dtype=np.int64)
                ypart = np.where(bvals >= l, Ypow[:, np.maximum(bvals - l, 0)], 0)
                jet = Xpow[:, avals] * ypart % p * cb % p * pow(ic2, l, p) % p
                M = np.zeros((npts, self.ncols), dtype=np.int64)
                for j in range(m - k + 1):
                    coef = comb(m - j, k) * pow(-c1 % p, m - j - k, p) % p * pow(ic2, m - j, p) % p
                    M[:, j * self.nm:(j + 1) * self.nm] = jet * coef % p
                blocks.append(M)
        if not blocks:
            return np.zeros((0, self.ncols), dtype=np.int64)
        return np.vstack(blocks)

    def matrix(self):
        parts = [self.rows_infinity()] + [self.rows_line(i) for i in range(len(self.lines))]
        return np.vstack(parts)

    def rows_point(self, x0, y0, order):
        """all P_j vanish to order >= order at the affine point (x0, y0) (x0, y0: pairs (numerator, denominator))."""
        p, N = self.p, self.N
        xv = x0[0] * inv(x0[1], p) % p
        yv = y0[0] * inv(y0[1], p) % p
        xp = [pow(xv, k, p) for k in range(N + 1)]
        yp = [pow(yv, k, p) for k in range(N + 1)]
        base = []
        for c in range(order):
            for d in range(order - c):
                row = np.zeros(self.nm, dtype=np.int64)
                for n, (a, b) in enumerate(self.mons):
                    if a >= c and b >= d:
                        row[n] = comb(a, c) * comb(b, d) % p * xp[a - c] % p * yp[b - d] % p
                base.append(row)
        base = np.array(base, dtype=np.int64).reshape(len(base), self.nm)
        M = np.zeros((base.shape[0] * (self.m + 1), self.ncols), dtype=np.int64)
        for j in range(self.m + 1):
            M[j * base.shape[0]:(j + 1) * base.shape[0], j * self.nm:(j + 1) * self.nm] = base
        return M

    def blocks(self):
        inf = self.rows_infinity()
        for st in range(0, inf.shape[0], 1500):
            yield inf[st:st + 1500]
        for i in range(len(self.lines)):
            yield self.rows_line(i)
        for (x0, y0, order) in getattr(self, 'points', []):
            yield self.rows_point(x0, y0, order)

    def solve(self, chunked=True):
        """returns (dimension, K) with K an integer matrix (ncols x dim) whose columns span the solutions mod p."""
        if self.N < 0 or self.ncols == 0:
            return 0, np.zeros((self.ncols, 0), dtype=np.int64)
        if not chunked:
            M = self.matrix()
            rank, basis = nullspace(M, self.p)
            K = np.array(basis, dtype=np.int64).T.reshape(self.ncols, len(basis))
            return self.ncols - rank, K
        K = None
        for B in self.blocks():
            if B.shape[0] == 0:
                continue
            MB = B % self.p if K is None else matmul_mod(B, K, self.p)
            rank, basis = nullspace(MB, self.p)
            Nb = np.array(basis, dtype=np.int64).T.reshape(MB.shape[1], len(basis))
            K = Nb if K is None else matmul_mod(K, Nb, self.p)
            if K.shape[1] == 0:
                break
        return K.shape[1], K


def matmul_mod(A, B, p=PRIME):
    """exact (A @ B) mod p for integer matrices with entries in [0, p), p < 2^26, inner dimension < 8192*k (chunked)."""
    A = np.asarray(A, dtype=np.int64) % p
    B = np.asarray(B, dtype=np.int64) % p
    n = A.shape[1]
    out = np.zeros((A.shape[0], B.shape[1]), dtype=np.int64)
    Bf = B.astype(np.float64)
    for st in range(0, n, 4096):
        Ac = A[:, st:st + 4096]
        A0 = (Ac & 8191).astype(np.float64)
        A1 = (Ac >> 13).astype(np.float64)
        Bc = Bf[st:st + 4096]
        lo = (A0 @ Bc).astype(np.int64) % p
        hi = (A1 @ Bc).astype(np.int64) % p
        out = (out + lo + hi * 8192) % p
    return out


def transform(lines, G):
    """lines given in coordinates W; substitution W = G Z (G 3x3 integer): coefficient vectors c -> c G."""
    out = []
    for c in lines:
        out.append(tuple(sum(c[i] * G[i][k] for i in range(3)) for k in range(3)))
    return out
