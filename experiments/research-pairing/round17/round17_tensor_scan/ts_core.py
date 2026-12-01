"""Written by an AI model, not read by a person.

Library for the scan of regular symmetric m-differentials on the resolution V~ of the surface of 3x3 magic
squares of squares (round 17, sub-agent g1x).  Own formulation; no code shared with sd_common.py or with p18.

Plane coordinates  x = (E - alpha)/beta,  y = (E + alpha)/beta  (cells E + i alpha + j beta).  The nine cell lines:
    i = -1:  x = -j        i = +1:  y = -j        i = 0:  x + y = -2j          (j = -1, 0, 1),
three pencils with constant differentials dx, dy, dz = dx + dy.  The line at infinity (beta = 0) is not a branch
line; it carries the triple points P1 (centre of the pencil x = c), P2 (y = c), P3 (x + y = c).  The other five
triple points are (0,0), (1,1), (-1,-1), (1,-1), (-1,1).

A character is an even subset T of the nine lines.  The piece H_m^T is the space of rational tensors
    eta = sum_k A_k(x,y) dx^k dy^(m-k) / Den,     Den = prod over lines of l^(P_l),  P_l = floor((m + [l in T])/2),
such that eta*sqrt(prod_T l) is regular on the smooth locus of the (Z/2)^8-cover.  Conditions (derived in
TENSOR_SCAN.md, section 1):
  x-lines:  (x-c)^(PX_c - floor((k+eps)/2)) | A_k;  y-lines: (y-c)^(PY_c - floor((m-k+eps)/2)) | A_k
            (solved explicitly: A_k = W_k Q_k, the unknowns are the coefficients of Q_k, deg Q_k <= M - deg W_k);
  z-lines:  (x+y-c)^(PZ_c - floor((K+eps)/2)) | B_K := sum_k C(m-k,K) (-1)^(m-k-K) A_k        (K = 0..m);
  infinity: deg sum_{k<=K} C(m-k,K-k) y^(K-k) x^k A_k <= M := deg Den - m - |T|/2            (K = 0..m).
Regularity on V~ (exact criterion at the exceptional curves, n_p = number of lines of T through p):
  affine triple point p, o_p = sum of P_l over the three lines through p:
     mult_p ( sum_{k<=K} C(m-k,K-k) (x-x0)^k (y-y0)^(K-k) A_k ) >= o_p + 2K - m - floor((K+n_p)/2)   (K = 0..m);
  P1: deg_y A_k <= deg_y Den + floor((m-k+n_P1-|T|)/2) - 2(m-k);   P2: deg_x A_k <= deg_x Den + floor((k+n_P2-|T|)/2) - 2k;
  P3: deg_x B_K(x, z-x) <= sum PX + sum PY + floor((m-K+n_P3-|T|)/2) - 2(m-K).
Linear algebra modulo a prime below 2^26 (numpy int64 for building; elimination for H by a reduced echelon basis
updated with float BLAS products and the C routine ts_rref.c; python-flint nmod_mat for the node conditions).
A dimension modulo p is an upper bound for the dimension over Q; dimension 0 modulo p proves 0 over Q.
"""
import itertools
import time
from math import comb

import ctypes
import subprocess
from pathlib import Path

import numpy as np
import flint

HERE = Path(__file__).resolve().parent
_LIB = None


def _lib():
    """the row reduction routine ts_rref.c (a verbatim copy of the repository's sd_rref.c), compiled at first use:
    gcc -O3 -march=native -shared -fPIC -o _ts_rref.so ts_rref.c -lm"""
    global _LIB
    if _LIB is None:
        so, src = HERE / '_ts_rref.so', HERE / 'ts_rref.c'
        if not so.exists() or so.stat().st_mtime < src.stat().st_mtime:
            subprocess.check_call(['gcc', '-O3', '-march=native', '-shared', '-fPIC', '-o', str(so), str(src), '-lm'])
        _LIB = ctypes.CDLL(str(so))
        _LIB.sd_rref.restype = ctypes.c_int
        _LIB.sd_rref.argtypes = [ctypes.POINTER(ctypes.c_double), ctypes.c_int, ctypes.c_int, ctypes.c_double,
                                 ctypes.POINTER(ctypes.c_int)]
    return _LIB


P1 = 67108763
P2 = 67108859
P3 = 524287            # 2^19 - 1, used for the larger cases (one BLAS product instead of two)
CS = (0, 1, -1)
ZS = (0, 2, -2)
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]


def cell_of(kind, c):
    return {'x': (-1, -c), 'y': (1, -c), 'z': (0, -c // 2)}[kind]


def tname(T):
    return '{' + ', '.join('(%d,%d)' % c for c in sorted(T)) + '}'


def d4_orbits():
    """orbit representatives (as sorted tuples of cells) of the even subsets under the group of order 8."""
    gens = [lambda c: (-c[0], c[1]), lambda c: (c[0], -c[1]), lambda c: (c[1], c[0])]
    seen, reps = set(), []
    for r in range(0, 10, 2):
        for T in itertools.combinations(CELLS, r):
            if T in seen:
                continue
            orbit, frontier = {T}, [T]
            while frontier:
                S = frontier.pop()
                for g in gens:
                    S2 = tuple(sorted(g(c) for c in S))
                    if S2 not in orbit:
                        orbit.add(S2)
                        frontier.append(S2)
            seen |= orbit
            reps.append((T, sorted(orbit)))
    return reps


def polypow_lin(c, n, p):
    """coefficients (ascending) of (t - c)^n mod p."""
    return np.array([comb(n, i) * pow(-c % p, n - i, p) % p for i in range(n + 1)], dtype=np.int64)


def polymul(a, b, p):
    out = np.zeros(len(a) + len(b) - 1, dtype=np.int64)
    for i, ai in enumerate(a):
        if ai:
            out[i:i + len(b)] = (out[i:i + len(b)] + int(ai) * b) % p
    return out


def matmul_mod(A, B, p):
    """exact (A @ B) mod p, entries in [0,p).  Float BLAS: for p < 2^19 one product per 8192 columns of A
    (sums below 2^51); for p < 2^26 a 13-bit split of A (two products)."""
    A = np.asarray(A, dtype=np.int64)
    Bf = np.asarray(B, dtype=np.float64)
    out = np.zeros((A.shape[0], B.shape[1]), dtype=np.int64)
    for st in range(0, A.shape[1], 8192):
        Ac = A[:, st:st + 8192]
        if p < 2 ** 19:
            out = (out + (Ac.astype(np.float64) @ Bf[st:st + 8192]).astype(np.int64)) % p
        else:
            lo = ((Ac & 8191).astype(np.float64) @ Bf[st:st + 8192]).astype(np.int64) % p
            hi = ((Ac >> 13).astype(np.float64) @ Bf[st:st + 8192]).astype(np.int64) % p
            out = (out + lo + hi * 8192) % p
    return out


def to_flint(A, p):
    A = np.asarray(A, dtype=np.int64)
    return flint.nmod_mat(A.shape[0], A.shape[1], A.ravel().tolist(), p)


def from_flint(X):
    return np.array(X.entries(), dtype=np.int64).reshape(X.nrows(), X.ncols())


def flint_kernel(Mf, p):
    """kernel basis (flint matrix ncols x nullity) of a flint matrix."""
    X, n = Mf.nullspace()
    d = Mf.ncols()
    if n == d:
        return None, n            # identity (no condition)
    flat = [0] * (d * n)
    for i in range(n):
        flat[i * n + i] = 1
    return X * flint.nmod_mat(d, n, flat, p), n


class Setup:
    def __init__(self, m, T=(), p=P1, sym=None, keep=None):
        """T: iterable of cells (i,j).  sym: None or (s_sigma, s_nu) in {1,-1}^2, the eigenvalues under
        sigma: x<->y and nu: (x,y)->(-x,-y); only for T invariant under both."""
        self.m, self.p = m, p
        self.T = frozenset(T)
        assert len(self.T) % 2 == 0
        tT = len(self.T)
        self.tT = tT
        eps = lambda kind, c: 1 if cell_of(kind, c) in self.T else 0
        self.ex = {c: eps('x', c) for c in CS}
        self.ey = {c: eps('y', c) for c in CS}
        self.ez = {c: eps('z', c) for c in ZS}
        self.PX = {c: (m + self.ex[c]) // 2 for c in CS}
        self.PY = {c: (m + self.ey[c]) // 2 for c in CS}
        self.PZ = {c: (m + self.ez[c]) // 2 for c in ZS}
        self.sPX, self.sPY, self.sPZ = sum(self.PX.values()), sum(self.PY.values()), sum(self.PZ.values())
        self.M = self.sPX + self.sPY + self.sPZ - m - tT // 2
        M = self.M
        self.Wx, self.Wy, self.N = [], [], []
        for k in range(m + 1):
            wx = np.array([1], dtype=np.int64)
            wy = np.array([1], dtype=np.int64)
            for c in CS:
                wx = polymul(wx, polypow_lin(c, self.PX[c] - (k + self.ex[c]) // 2, p), p)
                wy = polymul(wy, polypow_lin(c, self.PY[c] - (m - k + self.ey[c]) // 2, p), p)
            self.Wx.append(wx)
            self.Wy.append(wy)
            self.N.append(M - (len(wx) - 1) - (len(wy) - 1))
        self.off, self.mons = [], []
        tot = 0
        for k in range(m + 1):
            Nk = self.N[k]
            ms = [(a, b) for a in range(Nk + 1) for b in range(Nk + 1 - a)] if Nk >= 0 else []
            self.off.append(tot)
            self.mons.append(ms)
            tot += len(ms)
        self.ncols_full = tot
        self.av = [np.array([a for a, b in ms], dtype=np.int64) for ms in self.mons]
        self.bv = [np.array([b for a, b in ms], dtype=np.int64) for ms in self.mons]
        # symmetry reduction: reduced unknown u = col c1 (+ s2 * col c2)
        # sym = None | ('klein', s_sigma, s_nu) | ('sig', s) | ('nu', s) | ('signu', s)
        self.sym = sym
        if sym is None:
            self.ncols = tot
        else:
            sig = lambda S: frozenset((-i, j) for (i, j) in S)        # alpha -> -alpha : x <-> y
            nu = lambda S: frozenset((i, -j) for (i, j) in S)         # beta -> -beta : (x,y) -> (-x,-y)
            kind = sym[0]
            if kind in ('klein', 'sig'):
                assert sig(self.T) == self.T
            if kind in ('klein', 'nu'):
                assert nu(self.T) == self.T
            if kind == 'signu':
                assert sig(nu(self.T)) == self.T
            if kind != 'nu':
                assert all(self.N[k] == self.N[m - k] for k in range(m + 1))
            snu = {'klein': sym[-1], 'nu': sym[1]}.get(kind)
            spair = {'klein': sym[1], 'sig': sym[1], 'signu': sym[1]}.get(kind)
            idx = {}
            for k in range(m + 1):
                for n, ab in enumerate(self.mons[k]):
                    idx[(k,) + ab] = self.off[k] + n
            c1, c2, s2 = [], [], []
            for k in range(m + 1):
                for (a, b) in self.mons[k]:
                    par = (a + b + self.N[k]) % 2
                    if snu is not None and (par == 0) != (snu == 1):
                        continue
                    if spair is None:
                        c1.append(idx[(k, a, b)]); c2.append(-1); s2.append(0)
                        continue
                    sg = spair * ((-1) ** par if kind == 'signu' else 1)
                    k2, a2, b2 = m - k, b, a
                    if (k2, a2, b2) < (k, a, b):
                        continue
                    if (k2, a2, b2) == (k, a, b):
                        if sg == -1:
                            continue
                        c1.append(idx[(k, a, b)]); c2.append(-1); s2.append(0)
                    else:
                        c1.append(idx[(k, a, b)]); c2.append(idx[(k2, a2, b2)]); s2.append(sg % p)
            self.c1, self.c2, self.s2 = (np.array(v, dtype=np.int64) for v in (c1, c2, s2))
            if keep is not None:
                # optional restriction of the unknowns to a given set of coordinates (boolean array over the full
                # list of coefficients): the result is then the subspace of the solutions supported there.  Used
                # only to produce further residues for a lift (ts_new24_support.py), never for an upper bound.
                msk = np.asarray(keep, dtype=bool)[self.c1]
                self.c1, self.c2, self.s2 = self.c1[msk], self.c2[msk], self.s2[msk]
            self.ncols = len(self.c1)

    # -- column reduction -------------------------------------------------------------------------------
    def red(self, B):
        if self.sym is None:
            return B
        out = B[:, self.c1].copy()
        has = self.c2 >= 0
        out[:, has] = (out[:, has] + B[:, self.c2[has]] * self.s2[has]) % self.p
        return out

    def expand(self, Kred):
        """reduced kernel (ncols x d) -> full (ncols_full x d)."""
        if self.sym is None:
            return Kred
        out = np.zeros((self.ncols_full, Kred.shape[1]), dtype=np.int64)
        out[self.c1] = Kred
        has = self.c2 >= 0
        out[self.c2[has]] = Kred[has] * self.s2[has][:, None] % self.p
        return out

    # -- condition blocks (rows x ncols_full, before reduction) ---------------------------------------------
    def zline_blocks(self, c):
        m, p, M = self.m, self.p, self.M
        PZ, e = self.PZ[c], self.ez[c]
        nK = [PZ - (K + e) // 2 for K in range(m + 1)]
        nmax = max(nK)
        if nmax <= 0:
            return
        npts = M + 1
        S = np.arange(3, 3 + npts, dtype=np.int64)
        Y = (c - S) % p
        Spow = np.ones((npts, M + 2), dtype=np.int64)
        Ypow = np.ones((npts, M + 2), dtype=np.int64)
        for d in range(1, M + 2):
            Spow[:, d] = Spow[:, d - 1] * S % p
            Ypow[:, d] = Ypow[:, d - 1] * Y % p
        JA = []
        for k in range(m + 1):
            if not self.mons[k]:
                JA.append(None)
                continue
            av, bv = self.av[k], self.bv[k]
            JQ = []
            for l in range(nmax):
                cb = np.array([comb(int(b), l) % p for b in bv], dtype=np.int64)
                JQ.append(Spow[:, av] * Ypow[:, np.maximum(bv - l, 0)] % p * cb % p)
            wx, wy = self.Wx[k], self.Wy[k]
            wxv = (Spow[:, :len(wx)] * wx % p).sum(axis=1) % p
            WJ = []
            for i in range(nmax):
                if i >= len(wy):
                    WJ.append(np.zeros(npts, dtype=np.int64))
                    continue
                cf = np.array([comb(b, i) % p * int(wy[b]) % p if b >= i else 0 for b in range(len(wy))],
                              dtype=np.int64)
                val = np.zeros(npts, dtype=np.int64)
                for b in range(i, len(wy)):
                    val = (val + cf[b] * Ypow[:, b - i]) % p
                WJ.append(val * wxv % p)
            ja = []
            for j in range(nmax):
                acc = np.zeros_like(JQ[0])
                for i in range(j + 1):
                    acc = (acc + WJ[i][:, None] * JQ[j - i]) % p
                ja.append(acc)
            JA.append(ja)
        for K in range(m + 1):
            for j in range(nK[K]):
                nr = max(M - j + 1, 1)
                B = np.zeros((nr, self.ncols_full), dtype=np.int64)
                for k in range(m - K + 1):
                    if JA[k] is None:
                        continue
                    coef = comb(m - k, K) * (1 if (m - k - K) % 2 == 0 else p - 1) % p
                    B[:, self.off[k]:self.off[k] + len(self.mons[k])] = JA[k][j][:nr] * coef % p
                yield B

    def infinity_blocks(self):
        m, p, M = self.m, self.p, self.M
        npts = M + m + 1
        Cc = np.arange(2, 2 + npts, dtype=np.int64)
        Cpow = np.ones((npts, M + m + 2), dtype=np.int64)
        for d in range(1, M + m + 2):
            Cpow[:, d] = Cpow[:, d - 1] * Cc % p
        # (restructured in the second session to save memory: one layer i at a time for all k, instead of all
        # layers of all k at once; the rows are the same, in a different order)
        pre = []
        for k in range(m + 1):
            if not self.mons[k]:
                pre.append(None)
                continue
            av, bv, Nk = self.av[k], self.bv[k], self.N[k]
            deg = av + bv
            wx, wy = self.Wx[k], self.Wy[k]
            wk = len(wx) + len(wy) - 2
            # homogeneous layers of W_k (from the top): value at (1, c)
            WL = []
            for i1 in range(m):
                d = wk - i1
                val = np.zeros(npts, dtype=np.int64)
                if d >= 0:
                    for b in range(len(wy)):
                        a = d - b
                        if 0 <= a < len(wx):
                            val = (val + int(wx[a]) * int(wy[b]) % p * Cpow[:, b]) % p
                WL.append(val)
            pre.append((deg, Nk, WL, bv))
        for i in range(m):
            LAi = []
            for k in range(m + 1):
                if pre[k] is None:
                    LAi.append(None)
                    continue
                deg, Nk, WL, bv = pre[k]
                acc = np.zeros((npts, len(bv)), dtype=np.int64)
                for i1 in range(i + 1):
                    sel = (deg == Nk - (i - i1))
                    if sel.any() and WL[i1].any():
                        acc[:, sel] = (acc[:, sel] + WL[i1][:, None] * Cpow[:, bv[sel]]) % p
                LAi.append(acc)
            for K in range(i + 1, m + 1):
                nr = M + K - i + 1
                B = np.zeros((nr, self.ncols_full), dtype=np.int64)
                for k in range(K + 1):
                    if LAi[k] is None:
                        continue
                    coef = comb(m - k, K - k) % p
                    B[:, self.off[k]:self.off[k] + len(self.mons[k])] = \
                        LAi[k][:nr] * (Cpow[:nr, K - k] * coef % p)[:, None] % p
                yield B

    def all_blocks(self):
        zs = ZS if (self.sym is None or self.sym[0] == 'sig') else (0, 2)
        for c in zs:
            for B in self.zline_blocks(c):
                yield B
        for B in self.infinity_blocks():
            yield B

    # -- H_m^T ------------------------------------------------------------------------------------------
    def solve_H(self, chunk_entries=5e6, chunk_rows=600, verbose=False):
        """returns (dim, K) with K an int64 array (ncols_full x dim), a basis modulo p of H_m^T (or of its
        eigenspace).  Method: a reduced row echelon basis E of the row space of the conditions is kept as a float
        array; each chunk of conditions is first reduced against E (float BLAS, exact), then row-reduced on the
        free columns by the C routine ts_rref.c, and E is updated."""
        p = self.p
        C = self.ncols
        if C == 0:
            self.rows_used = 0
            return 0, np.zeros((self.ncols_full, 0), dtype=np.int64)
        E = np.zeros((0, C), dtype=np.float64)       # reduced echelon rows, stored on the free columns only
        piv = np.zeros(0, dtype=np.int64)
        free = np.arange(C, dtype=np.int64)
        buf, nbuf = [], 0
        self.rows_used = 0

        def flush():
            nonlocal E, piv, free, buf, nbuf
            if not buf:
                return
            B = np.vstack(buf)
            buf, nbuf = [], 0
            B = B[B.any(axis=1)]
            if B.shape[0] == 0:
                return
            self.rows_used += B.shape[0]
            if len(piv):
                Bfree = (B[:, free] - matmul_mod(B[:, piv], E, p)) % p
            else:
                Bfree = B
            Bfree = Bfree[Bfree.any(axis=1)]
            if Bfree.shape[0] == 0:
                return
            Bd = np.ascontiguousarray(Bfree, dtype=np.float64)
            pc = (ctypes.c_int * Bd.shape[0])()
            rk = _lib().sd_rref(Bd.ctypes.data_as(ctypes.POINTER(ctypes.c_double)), Bd.shape[0], Bd.shape[1],
                                float(p), pc)
            if rk == 0:
                return
            loc = np.array(pc[:rk], dtype=np.int64)
            keep = np.ones(len(free), dtype=bool)
            keep[loc] = False
            Enew = Bd[:rk][:, keep]
            if len(piv):
                Ep = E[:, loc].astype(np.int64)
                E = np.mod(E[:, keep] - matmul_mod(Ep, Enew, p), float(p))
            else:
                E = np.zeros((0, Enew.shape[1]), dtype=np.float64)
            E = np.vstack([E, Enew])
            piv = np.concatenate([piv, free[loc]])
            free = free[keep]
            if verbose:
                print('      chunk: rank now %d of %d' % (len(piv), C), flush=True)

        for B in self.all_blocks():
            buf.append(self.red(B))
            nbuf += B.shape[0]
            if nbuf >= chunk_rows or nbuf * max(len(free), 1) >= chunk_entries:
                flush()
                if len(free) == 0:
                    break
        flush()
        d = len(free)
        if d == 0:
            return 0, np.zeros((self.ncols_full, 0), dtype=np.int64)
        Kred = np.zeros((C, d), dtype=np.int64)
        Kred[free, np.arange(d)] = 1
        if len(piv):
            Kred[piv, :] = np.mod(-E, float(p)).astype(np.int64)
        return d, self.expand(Kred)

    # -- arrays A_k of the basis vectors -----------------------------------------------------------------
    def arrays(self, K):
        """K: (ncols_full x d).  Returns A of shape (d, m+1, M+1, M+1): A[v,k,a,b] = coefficient of x^a y^b in A_k."""
        m, p, M = self.m, self.p, self.M
        d = K.shape[1]
        A = np.zeros((d, m + 1, M + 1, M + 1), dtype=np.int64)
        for k in range(m + 1):
            if not self.mons[k]:
                continue
            Q = np.zeros((d, M + 1, M + 1), dtype=np.int64)
            Q[:, self.av[k], self.bv[k]] = K[self.off[k]:self.off[k] + len(self.mons[k])].T
            wx, wy = self.Wx[k], self.Wy[k]
            T1 = np.zeros_like(Q)
            for i, w in enumerate(wx):
                if w:
                    T1[:, i:, :] = (T1[:, i:, :] + int(w) * Q[:, :M + 1 - i, :]) % p
            T2 = np.zeros_like(Q)
            for i, w in enumerate(wy):
                if w:
                    T2[:, :, i:] = (T2[:, :, i:] + int(w) * T1[:, :, :M + 1 - i]) % p
            A[:, k] = T2
        return A

    def nT(self, lines):
        return sum(1 for kind, c in lines if cell_of(kind, c) in self.T)

    def node_conditions(self, A):
        """yields (name, C) with C an int64 array (d x nconds): the values of the linear conditions for regularity
        along the exceptional curve of each of the eight triple points on the d basis vectors."""
        m, p, M, tT = self.m, self.p, self.M, self.tT
        d = A.shape[0]
        # P1, P2: degree bounds
        n1 = self.nT([('x', c) for c in CS])
        n2 = self.nT([('y', c) for c in CS])
        n3 = self.nT([('z', c) for c in ZS])
        DY, DX = self.sPY + self.sPZ, self.sPX + self.sPZ
        out1, out2 = [], []
        for k in range(m + 1):
            by = DY + (m - k + n1 - tT) // 2 - 2 * (m - k)
            bx = DX + (k + n2 - tT) // 2 - 2 * k
            if by < M:
                out1.append(A[:, k, :, max(by + 1, 0):].reshape(d, -1))
            if bx < M:
                out2.append(A[:, k, max(bx + 1, 0):, :].reshape(d, -1))
        yield 'P1', (np.hstack(out1) if out1 else np.zeros((d, 0), dtype=np.int64))
        yield 'P2', (np.hstack(out2) if out2 else np.zeros((d, 0), dtype=np.int64))
        # P3
        out3 = []
        for K in range(m + 1):
            bx = self.sPX + self.sPY + (m - K + n3 - tT) // 2 - 2 * (m - K)
            if bx >= M:
                continue
            Bk = np.zeros((d, M + 1, M + 1), dtype=np.int64)
            for k in range(m - K + 1):
                coef = comb(m - k, K) * (1 if (m - k - K) % 2 == 0 else p - 1) % p
                Bk = (Bk + coef * A[:, k]) % p
            Cx = np.zeros((d, M + 1, M + 1), dtype=np.int64)       # coefficient of x^i z^j of B(x, z - x)
            for b in range(M + 1):
                col = Bk[:, :M + 1 - b, b]
                if not col.any():
                    continue
                for j in range(b + 1):
                    coef = comb(b, j) * (1 if (b - j) % 2 == 0 else p - 1) % p
                    Cx[:, b - j:M + 1 - j, j] = (Cx[:, b - j:M + 1 - j, j] + coef * col) % p
            out3.append(Cx[:, max(bx + 1, 0):, :].reshape(d, -1))
        yield 'P3', (np.hstack(out3) if out3 else np.zeros((d, 0), dtype=np.int64))
        # affine triple points
        for (x0, y0) in [(0, 0), (1, 1), (-1, -1), (1, -1), (-1, 1)]:
            npt = self.nT([('x', x0), ('y', y0), ('z', x0 + y0)])
            if getattr(self, 'parity_rule', False):          # only for the negative control of ts_checks.py
                npt = npt % 2
            op = self.PX[x0] + self.PY[y0] + self.PZ[x0 + y0]
            Tx = np.array([[comb(a, i) * pow(x0 % p, a - i, p) % p if a >= i else 0 for a in range(M + 1)]
                           for i in range(M + 1)], dtype=np.int64)
            Ty = np.array([[comb(b, j) * pow(y0 % p, b - j, p) % p if b >= j else 0 for b in range(M + 1)]
                           for j in range(M + 1)], dtype=np.int64)
            L = min(M + 1, max(1, max(op + 2 * K - m - (K + npt) // 2 for K in range(m + 1))))
            # Taylor coefficients of order < L in each variable (float BLAS, exact below 2^53)
            Ash = matmul_mod(A.reshape(-1, M + 1), Ty[:L].T, p).reshape(d, m + 1, M + 1, L)
            Ash = np.ascontiguousarray(Ash.transpose(0, 1, 3, 2))
            Ash = matmul_mod(Ash.reshape(-1, M + 1), Tx[:L].T, p).reshape(d, m + 1, L, L).transpose(0, 1, 3, 2)
            outs = []
            for K in range(m + 1):
                mu = op + 2 * K - m - (K + npt) // 2
                if mu <= 0:
                    continue
                G = np.zeros((d, mu, mu), dtype=np.int64)
                for k in range(K + 1):
                    i0, j0 = k, K - k
                    if i0 >= mu or j0 >= mu:
                        continue
                    coef = comb(m - k, K - k) % p
                    sa = min(mu - i0, L)
                    sb = min(mu - j0, L)
                    G[:, i0:i0 + sa, j0:j0 + sb] = (G[:, i0:i0 + sa, j0:j0 + sb] + coef * Ash[:, k, :sa, :sb]) % p
                ii, jj = np.nonzero(np.add.outer(np.arange(mu), np.arange(mu)) < mu)
                outs.append(G[:, ii, jj])
            yield 'p(%d,%d)' % (x0, y0), (np.hstack(outs) if outs else np.zeros((d, 0), dtype=np.int64))

    def regular(self, K, vchunk=None):
        """K: basis of H (ncols_full x d).  Returns (dreg, Nreg (d x dreg), nconds, per-node dims)."""
        p = self.p
        d = K.shape[1]
        if vchunk is None:
            vchunk = max(1, int(1.5e8 // ((self.m + 1) * (self.M + 1) ** 2 * 8)))
        parts = {}
        names = []
        for st in range(0, d, vchunk):
            A = self.arrays(K[:, st:st + vchunk])
            for name, C in self.node_conditions(A):
                if name not in parts:
                    parts[name] = []
                    names.append(name)
                parts[name].append(C)
            del A
        Nf, cur, nconds, trace = None, d, 0, []
        for name in names:
            C = np.vstack(parts[name])
            C = C[:, C.any(axis=0)]
            nconds += C.shape[1]
            if C.shape[1] and cur > 0:
                Cf = to_flint(C.T, p)
                MB = Cf if Nf is None else Cf * Nf
                Nn, n = flint_kernel(MB, p)
                if Nn is not None:
                    Nf = Nn if Nf is None else Nf * Nn
                    cur = n
            trace.append((name, cur))
        if cur == 0:
            return 0, np.zeros((d, 0), dtype=np.int64), nconds, trace
        Nreg = np.eye(d, dtype=np.int64) if Nf is None else from_flint(Nf)
        return cur, Nreg, nconds, trace


def analyse(m, T=(), p=P1, sym=None, verbose=False, keep=None):
    t0 = time.time()
    st = Setup(m, T, p, sym, keep)
    d0, K = st.solve_H(verbose=verbose)
    t1 = time.time()
    res = {'m': m, 'T': sorted(st.T), 'p': p, 'sym': sym, 'unknowns': st.ncols, 'rows_H': st.rows_used if st.ncols else 0,
           'dimH': d0, 'secH': round(t1 - t0, 1)}
    if d0 == 0:
        res.update(node_conds=0, rank=0, dreg=0, sec=round(time.time() - t0, 1))
        return res, st, K, None
    dreg, Nreg, nconds, trace = st.regular(K)
    res.update(node_conds=nconds, rank=d0 - dreg, dreg=dreg, trace=trace, sec=round(time.time() - t0, 1))
    return res, st, K, Nreg
