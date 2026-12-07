"""Independent recomputation of the minors M_j of the G1E paper on a line y = c1*x + c0.

Written from the definitions printed in the paper (Sections 3.2, 3.3, 4.1), using only Python integers:
  eta_i = N_i dx^24 / D^12,  N_i = sum_k A_{i,k} u^(24-k),  A_{i,k} = W_k Q_{i,k},
  W_k = X^(12 - k//2) Y^(12 - (24-k)//2),  X = x^3 - x,  Y = y^3 - y,
  a = N_x + u N_y,  b = N_u,  M_j = det((N; a; b) C_j),  C_j from random.Random(20261202), entries in [-9, 9].
The tensor file is read as data only. Multiplication uses Kronecker substitution on Python integers.
"""
import json
import random
import sys

SX = 256          # x-slot stride per u power (x-degree of the minors <= 233)
NU = 73           # u-degrees 0..72


# ----------------------------------------------------------------- Kronecker helpers
def _pack(coeffs, B):
    """sum c_k 2^(B k) for signed c_k with |c_k| < 2^(B-1); B a multiple of 8."""
    half = 1 << (B - 1)
    nb = B // 8
    buf = b''.join((c + half).to_bytes(nb, 'little') for c in coeffs)
    off = int.from_bytes(b''.join(half.to_bytes(nb, 'little') for _ in coeffs), 'little')
    return int.from_bytes(buf, 'little') - off


def _unpack(n, B, count):
    half = 1 << (B - 1)
    nb = B // 8
    off = int.from_bytes(b''.join(half.to_bytes(nb, 'little') for _ in range(count)), 'little')
    raw = (n + off).to_bytes(nb * count + 8, 'little')
    out = []
    for k in range(count):
        out.append(int.from_bytes(raw[k * nb:(k + 1) * nb], 'little') - half)
    assert int.from_bytes(raw[nb * count:], 'little') == 0
    return out


def _bits_for(maxabs_a, maxabs_b, terms):
    return ((maxabs_a * maxabs_b * terms).bit_length() + 2 + 7) // 8 * 8


def pmul(f, g):
    """product of univariate integer polynomials (lists, low degree first)."""
    if not f or not g:
        return []
    B = _bits_for(max(map(abs, f)) or 1, max(map(abs, g)) or 1, min(len(f), len(g)))
    h = _unpack(_pack(f, B) * _pack(g, B), B, len(f) + len(g) - 1)
    return h


def padd(f, g, s=1):
    n = max(len(f), len(g))
    return [(f[i] if i < len(f) else 0) + s * (g[i] if i < len(g) else 0) for i in range(n)]


def pscale(f, s):
    return [s * c for c in f]


def pderiv(f):
    return [i * f[i] for i in range(1, len(f))]


def lin_mul(h, c0, c1):
    """h * (c0 + c1 x)"""
    out = [0] * (len(h) + 1)
    for i, c in enumerate(h):
        out[i] += c0 * c
        out[i + 1] += c1 * c
    return out


# ----------------------------------------------------------------- data
def load_tensors(path):
    with open(path) as fh:
        fh.readline()  # one header line, then JSON
        data = json.loads(fh.read())['tensors']
    names = sorted(n for n in data if n.startswith('pp'))
    T = []
    for n in names:
        qk = []
        for k in range(25):
            d = {}
            for key, c in data[n][str(k)].items():
                a, b = map(int, key.split(','))
                if int(c):
                    d[(a, b)] = int(c)
            qk.append(d)
        T.append(qk)
    return names, T


def make_C(seed=20261202, nt=9):
    rnd = random.Random(seed)
    return [[[rnd.randrange(-9, 10) for _ in range(3)] for _ in range(nt)] for _ in range(3)]


# ----------------------------------------------------------------- rows on the line
def rows_on_line(T, c1, c0):
    yl = [c0, c1]
    X = [0, -1, 0, 1]
    dX = [-1, 0, 3]
    y2 = pmul(yl, yl)
    Yl = padd(pmul(y2, yl), yl, -1)
    dYl = padd(pscale(y2, 3), [1], -1)
    Xp = [[1]]
    Yp = [[1]]
    for _ in range(13):
        Xp.append(pmul(Xp[-1], X))
        Yp.append(pmul(Yp[-1], Yl))
    rows = []
    for qk in T:
        N = {}
        a = {}
        b = {}
        for k in range(25):
            q = qk[k]
            byb = {}
            for (ea, eb), c in q.items():
                byb.setdefault(eb, {})[ea] = c
            maxb = max(byb) if byb else 0
            Pb = []
            for eb in range(maxb + 1):
                dd = byb.get(eb, {})
                co = [0] * ((max(dd) + 1) if dd else 0)
                for ea, c in dd.items():
                    co[ea] = c
                Pb.append(co)
            # Horner in y = c0 + c1 x for Q, Q_x and Q_y
            Qv, Qx, Qy = [], [], []
            for eb in range(maxb, -1, -1):
                Qv = padd(lin_mul(Qv, c0, c1) if Qv else [], Pb[eb])
                Qx = padd(lin_mul(Qx, c0, c1) if Qx else [], pderiv(Pb[eb]))
            for eb in range(maxb, 0, -1):
                Qy = padd(lin_mul(Qy, c0, c1) if Qy else [], pscale(Pb[eb], eb))
            al = 12 - k // 2
            be = 12 - (24 - k) // 2
            W = pmul(Xp[al], Yp[be])
            Wx = pmul(pscale(pmul(Xp[al - 1], dX), al), Yp[be]) if al else []
            Wy = pmul(pscale(pmul(Yp[be - 1], dYl), be), Xp[al]) if be else []
            A = pmul(W, Qv)
            Ax = padd(pmul(Wx, Qv), pmul(W, Qx))
            Ay = padd(pmul(Wy, Qv), pmul(W, Qy))
            e = 24 - k
            N[e] = padd(N.get(e, []), A)
            a[e] = padd(a.get(e, []), Ax)
            a[e + 1] = padd(a.get(e + 1, []), Ay)
            if e:
                b[e - 1] = padd(b.get(e - 1, []), pscale(A, e))
        rows.append((N, a, b))
    return rows


def biv_pack(d, B):
    """{u_power: x-list} -> integer, slot (a, i) at index a + SX*i."""
    co = [0] * (SX * NU)
    for i, f in d.items():
        for a, c in enumerate(f):
            co[a + SX * i] += c
    return _pack(co, B)


def minors_on_line(T, c1, c0, C=None):
    """[M_0, M_1, M_2] as dicts {(x_exp, u_exp): int}, exact."""
    if C is None:
        C = make_C()
    rows = rows_on_line(T, c1, c0)
    mx = 1
    for r in rows:
        for d in r:
            for f in d.values():
                if f:
                    mx = max(mx, max(map(abs, f)))
    # entries of G are sums of <= 9*9 terms; det is 6 products of 3 entries of <= 79*26 terms each
    ent = mx * 81
    B = ((ent ** 3 * 6 * (79 * 26) ** 2).bit_length() + 2 + 7) // 8 * 8
    packed = [[biv_pack(d, B) for d in r] for r in rows]  # packed[i][r]
    out = []
    for Cj in C:
        G = [[sum(Cj[i][c] * packed[i][r] for i in range(len(rows))) for c in range(3)] for r in range(3)]
        det = (G[0][0] * (G[1][1] * G[2][2] - G[1][2] * G[2][1])
               - G[0][1] * (G[1][0] * G[2][2] - G[1][2] * G[2][0])
               + G[0][2] * (G[1][0] * G[2][1] - G[1][1] * G[2][0]))
        co = _unpack(det, B, SX * NU + 2 * SX)
        M = {}
        for idx, c in enumerate(co):
            if c:
                M[(idx % SX, idx // SX)] = c
        out.append(M)
    return out


if __name__ == '__main__':
    import time
    t0 = time.time()
    names, T = load_tensors(sys.argv[1])
    c = int(sys.argv[2]) if len(sys.argv) > 2 else -2
    Ms = minors_on_line(T, c, 5 - 2 * c)
    for j, M in enumerate(Ms):
        dx = max(a for a, i in M)
        du = max(i for a, i in M)
        print(f'M{j}: terms {len(M)}, deg_x {dx}, deg_u {du}, max bits {max(abs(v) for v in M.values()).bit_length()}')
    print('time', round(time.time() - t0, 1))
