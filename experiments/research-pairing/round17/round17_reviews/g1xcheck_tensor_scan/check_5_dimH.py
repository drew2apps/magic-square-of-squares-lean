"""Written by an AI model, not read by a person.

check_5_dimH.py (reviewer g1xcheck).  Independent computation, trivial character, of dim H_m and of the dimension of
the subspace regular on the resolution, modulo the prime 1048573 (not a prime of the reviewed scan).  No code of the
reviewed folder.  Differences of method from ts_core.py:
  * own row reduction (numpy float64, exact for this prime) instead of ts_rref.c;
  * conditions on the lines x + y = c and on the line beta = 0 by exact coefficient extraction (no sample points);
    beta = 0 in the chart u = 1/y, v = x/y (the reviewed code uses x = 1/u, y = c/u);
  * node conditions from first principles in the chart (z, h) of the resolved node (A = z^2 (1-h^2)^2, B = 4 z^2 h^2
    for two of the three lines A, B, A+B through the triple point), evaluated at NH sample values of h (each is a
    necessary condition, so  dim H - rank  is an upper bound for the regular dimension; omega_4^(m/4) gives the
    lower bound);  P2 by the symmetry x <-> y, P3 after the linear substitution X = (x+y)/2, Y = y.
Only the explicit divisibility of A_k by powers of x - c and y - c is used as in the reviewed code (it is exact).
Run: python3 -I check_5_dimH.py "4 6 8 12"
"""
import sys, time
from math import comb
import numpy as np
import flint

p = 1048573
assert flint.fmpz(p).is_prime()
degs = [int(a) for a in sys.argv[1].split()] if len(sys.argv) > 1 else [4, 5, 6, 7, 8]
expect = {2: (0, 0), 3: (0, 0), 4: (6, 1), 5: (0, 0), 6: (10, 0), 7: (10, 0), 8: (33, 1), 9: (29, 0), 10: (68, 0), 11: (81, 0), 12: (133, 1)}
rng = np.random.RandomState(20261130)


def mm(A, B):
    return (A.astype(np.float64) @ B.astype(np.float64)).astype(np.int64) % p


def polmul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            out[i + j] = (out[i + j] + u * v) % p
    return out


def polpow_lin(c, n):
    out = [1]
    for _ in range(n):
        out = polmul(out, [(-c) % p, 1])
    return out


def kernel_np(C):
    """kernel basis (d x nullity, int64) of the r x d matrix C modulo p; own row reduction in float64
    (p < 2^20: all products are below 2^40, exact)."""
    A = C.astype(np.float64)
    r, d = A.shape
    piv, row = [], 0
    for c in range(d):
        if row >= r:
            break
        nz = np.nonzero(A[row:, c])[0]
        if len(nz) == 0:
            continue
        j = row + int(nz[0])
        if j != row:
            A[[row, j]] = A[[j, row]]
        iv = pow(int(A[row, c]), p - 2, p)
        A[row] = np.mod(A[row] * iv, p)
        f = A[:, c].copy()
        f[row] = 0
        nzr = np.nonzero(f)[0]
        if len(nzr):
            A[nzr] = np.mod(A[nzr] - np.outer(f[nzr], A[row]), p)
        piv.append(c)
        row += 1
    ps = set(piv)
    free = [c for c in range(d) if c not in ps]
    K = np.zeros((d, len(free)), dtype=np.int64)
    K[free, np.arange(len(free))] = 1
    if piv:
        K[piv, :] = np.mod(-A[:len(piv)][:, free], p).astype(np.int64)
    return K


def run(m):
    t0 = time.time()
    P = m // 2
    M = 9 * P - m
    S = M + 1
    # unknowns Q_k, maps E_k: Q coefficients -> A_k array (flattened S*S)
    E, off, tot = [], [], 0
    for k in range(m + 1):
        wx, wy = [1], [1]
        for c in (-1, 0, 1):
            wx = polmul(wx, polpow_lin(c, P - k // 2))
            wy = polmul(wy, polpow_lin(c, P - (m - k) // 2))
        Nk = M - (len(wx) - 1) - (len(wy) - 1)
        mons = [(a, b) for a in range(Nk + 1) for b in range(Nk + 1 - a)] if Nk >= 0 else []
        Ek = np.zeros((len(mons), S * S), dtype=np.int64)
        for r, (a, b) in enumerate(mons):
            for i, u in enumerate(wx):
                for j, v in enumerate(wy):
                    Ek[r, (a + i) * S + (b + j)] = u * v % p
        E.append(Ek)
        off.append(tot)
        tot += len(mons)
    rows = []
    # (i) lines x + y = c0: coefficient of f^i s^n in B_K(s, c0 + f - s), i < P - floor(K/2)
    for c0 in (-2, 0, 2):
        Ls = []
        for i in range(P):
            L = np.zeros((S, S * S), dtype=np.int64)
            for a in range(S):
                for b in range(i, S - a):
                    cb = comb(b, i)
                    for r in range(b - i + 1):            # (c0 - s)^(b-i): s^r coefficient C(b-i, r) (-1)^r c0^(b-i-r)
                        n = a + r
                        if n < S:
                            L[n, a * S + b] = cb * comb(b - i, r) * (-1) ** r * pow(c0, b - i - r) % p
            Ls.append(L)
        for K in range(m + 1):
            for i in range(P - K // 2):
                blk = np.zeros((S, tot), dtype=np.int64)
                for k in range(m - K + 1):
                    if E[k].shape[0] == 0:
                        continue
                    cf = comb(m - k, K) * (-1) ** (m - k - K) % p
                    blk[:, off[k]:off[k] + E[k].shape[0]] = mm(Ls[i], E[k].T) * cf % p
                rows.append(blk)
    # (ii) beta = 0, chart u = 1/y, v = x/y: for l = 0..m and M - m + l < n <= M, for every r:
    #      sum_{k>=l} (-1)^(m-k) C(k,l) (-1)^(k-l) coef_k[r-(k-l), n-r+(k-l)] = 0
    for l in range(m + 1):
        for n in range(M - m + l + 1, M + 1):
            blk = np.zeros((n + m + 1, tot), dtype=np.int64)
            for k in range(l, m + 1):
                if E[k].shape[0] == 0:
                    continue
                cf = (-1) ** (m - k) * comb(k, l) * (-1) ** (k - l) % p
                for r in range(n + m + 1):
                    a = r - (k - l)
                    b = n - a
                    if 0 <= a < S and 0 <= b < S:
                        blk[r, off[k]:off[k] + E[k].shape[0]] = E[k][:, a * S + b] * cf % p
            rows.append(blk)
    Cm = np.vstack(rows) if rows else np.zeros((0, tot), dtype=np.int64)
    Cm = Cm[Cm.any(axis=1)]
    if tot == 0:
        return 0, 0, 0, 0, time.time() - t0
    Kb = None
    for st_ in range(0, Cm.shape[0], 700):
        chunk = Cm[st_:st_ + 700]
        Kn = kernel_np(chunk if Kb is None else mm(chunk, Kb))
        Kb = Kn if Kb is None else mm(Kb, Kn)
        if Kb.shape[1] == 0:
            break
    dH = Kb.shape[1]
    if dH == 0:
        return tot, Cm.shape[0], 0, 0, time.time() - t0
    A = np.zeros((dH, m + 1, S, S), dtype=np.int64)
    for k in range(m + 1):
        if E[k].shape[0]:
            A[:, k] = mm(Kb[off[k]:off[k] + E[k].shape[0]].T, E[k]).reshape(dH, S, S)
    conds = []
    NH = 3 * m + 12
    hs = [int(v) for v in rng.randint(2, p - 2, size=NH)]
    inv = lambda a: pow(a % p, p - 2, p)

    def cprime(u1, u2):
        """c[k][j] = coefficient of D^j in (u1[0] + u1[1] D)^k (u2[0] + u2[1] D)^(m-k)"""
        p1, p2 = [[1]], [[1]]
        for _ in range(m):
            p1.append(polmul(p1[-1], u1))
            p2.append(polmul(p2[-1], u2))
        return [polmul(p1[k], p2[m - k]) for k in range(m + 1)]

    # affine nodes: x - x0 = Z p(h), y - y0 = Z q(h), p = (1-h^2)^2, q = 4h^2;  order of the dz^j dh^(m-j) term of
    # Taylor degree d is 2m - j + 2d - 6P
    dmax = (6 * P - 2 * m + m + 1) // 2 + 1
    for (x0, y0) in [(0, 0), (1, 1), (-1, -1), (1, -1), (-1, 1)]:
        Tx = np.array([[comb(a, i) * pow(x0, a - i) % p if a >= i else 0 for a in range(S)] for i in range(min(dmax, S))], dtype=np.int64)
        Ty = np.array([[comb(b, i) * pow(y0, b - i) % p if b >= i else 0 for b in range(S)] for i in range(min(dmax, S))], dtype=np.int64)
        L = Tx.shape[0]
        Ash = mm(A.reshape(-1, S), Ty.T).reshape(dH, m + 1, S, L)            # y shifted
        Ash = mm(np.ascontiguousarray(Ash.transpose(0, 1, 3, 2)).reshape(-1, S), Tx.T).reshape(dH, m + 1, L, L)   # [v,k,iy,ix]
        for h0 in hs:
            p0, q0 = pow(1 - h0 * h0, 2, p), 4 * h0 * h0 % p
            dp0, dq0 = -4 * h0 * (1 - h0 * h0) % p, 8 * h0 % p
            cp = cprime([dp0, 2 * p0 % p], [dq0, 2 * q0 % p])
            pw_p = [pow(p0, i, p) for i in range(L)]
            pw_q = [pow(q0, i, p) for i in range(L)]
            Sd = np.zeros((dH, m + 1, L), dtype=np.int64)
            for iy in range(L):
                for ix in range(L - iy):
                    Sd[:, :, ix + iy] = (Sd[:, :, ix + iy] + Ash[:, :, iy, ix] * (pw_p[ix] * pw_q[iy] % p)) % p
            for j in range(m + 1):
                cj = np.array([cp[k][j] if j < len(cp[k]) else 0 for k in range(m + 1)], dtype=np.int64)
                d = 0
                while 2 * m - j + 2 * d - 6 * P < 0:
                    assert d < L
                    conds.append((Sd[:, :, d] * cj % p).sum(axis=1) % p)
                    d += 1

    # nodes at infinity, routine for the centre of the pencil x = c (c = -1, 0, 1), the other six lines having a
    # simple pole along u = 1/y = 0:  u = Z pt(h), v = x/y = Z qt(h), pt = (4h^2 - (1-h^2)^2)/2, qt = (1+h^2)^2/2;
    # x = sigma(h) = qt/pt, y = 1/(Z pt);  term a_{k,b}(sigma) y^b dx^k dy^(m-k), coefficient of dz^j dh^(m-j): order
    # 12P - 2b - j - 2(m-k);  conditions: for every w = b + m - k with 2w + j > 12P the sum over k vanishes.
    def infinity_node(Arr):
        i2 = inv(2)
        for h0 in hs:
            a0, b0 = pow(1 - h0 * h0, 2, p), 4 * h0 * h0 % p
            da0, db0 = -4 * h0 * (1 - h0 * h0) % p, 8 * h0 % p
            pt, qt = (b0 - a0) * i2 % p, (a0 + b0) * i2 % p
            dpt, dqt = (db0 - da0) * i2 % p, (da0 + db0) * i2 % p
            if pt == 0:
                continue
            ipt = inv(pt)
            sg = qt * ipt % p
            dsg = (dqt * pt - qt * dpt) % p * ipt % p * ipt % p
            sgp = np.array([pow(sg, a, p) for a in range(S)], dtype=np.int64)
            akb = mm(np.ascontiguousarray(Arr.transpose(0, 1, 3, 2)).reshape(-1, S), sgp.reshape(S, 1)).reshape(dH, m + 1, S)   # [v,k,b]
            ipb = [pow(ipt, b, p) for b in range(S)]
            f1 = (-2 * ipt) % p                    # dy = f1 z^-3 dz + f2 z^-2 dh
            f2 = (-dpt * ipt % p * ipt) % p
            for j in range(m + 1):
                for wv in range((12 * P - j) // 2 + 1, M + m + 1):
                    acc = np.zeros(dH, dtype=np.int64)
                    for k in range(m + 1):
                        b = wv - (m - k)
                        if b < 0 or b >= S or m - k < j:
                            continue
                        cf = ipb[b] * pow(dsg, k, p) % p * comb(m - k, j) % p * pow(f1, j, p) % p * pow(f2, m - k - j, p) % p
                        acc = (acc + akb[:, k, b] * cf) % p
                    conds.append(acc)

    infinity_node(A)                                                         # P1
    A2 = np.ascontiguousarray(A[:, ::-1].transpose(0, 1, 3, 2))              # x <-> y : A'_k(x,y) = A_(m-k)(y,x)
    infinity_node(A2)                                                        # P2
    # P3: X = (x+y)/2, Y = y: x = 2X - Y; dx = 2dX - dY: A''_i = sum_{k>=i} C(k,i) 2^i (-1)^(k-i) A_k(2X - Y, Y)
    Asub = np.zeros_like(A)
    for a in range(S):
        for i in range(a + 1):
            cf = comb(a, i) * pow(2, i) * (-1) ** (a - i) % p
            Asub[:, :, i, (a - i):(a - i) + (S - a)] = (Asub[:, :, i, (a - i):(a - i) + (S - a)] + cf * A[:, :, a, 0:S - a]) % p
    A3 = np.zeros_like(A)
    for i in range(m + 1):
        for k in range(i, m + 1):
            cf = comb(k, i) * pow(2, i) * (-1) ** (k - i) % p
            A3[:, i] = (A3[:, i] + cf * Asub[:, k]) % p
    infinity_node(A3)                                                        # P3
    Cn = np.array(conds, dtype=np.int64)                                     # nconds x dH
    Cn = Cn[Cn.any(axis=1)]
    rk = flint.nmod_mat(Cn.shape[0], dH, Cn.ravel().tolist(), p).rank() if Cn.shape[0] else 0
    return tot, Cm.shape[0], dH, dH - rk, time.time() - t0


ok = True
for m in degs:
    tot, nrows, dH, dreg, sec = run(m)
    print('m = %d: %d unknowns, %d condition rows; dim H_m = %d; regular dimension <= %d; reviewed table: (dim H, regular) = %s   [%.0fs]'
          % (m, tot, nrows, dH, dreg, expect.get(m), sec), flush=True)
    if m in expect:
        ok &= (dH, dreg) == expect[m]
print('# matches' if ok else '# DIFFERS')
