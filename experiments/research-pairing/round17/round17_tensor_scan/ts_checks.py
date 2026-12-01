"""Written by an AI model, not read by a person.

Checks of the pipeline ts_core.py (round 17, sub-agent g1x).  All modulo the prime 67108763; fixed seed.

 1. Identification: the tensor found at m = 4 (trivial character, regular on V~) equals a constant times the
    closed form omega_4 of MOONSHOT_M3.md section 10.4, compared at 30 random points and tangent vectors
    (chart E = 1, a = alpha/E, b = beta/E; x = (1-a)/b, y = (1+a)/b).
 2. Powers: the tensor found at m = 8, 12, 16 is a constant times the square / cube /
    fourth power of the tensor found at m = 4 (comparison of the numerators as polynomials).
 3. Second chart: at the five affine triple points the conditions written in the other chart of the blow-up
    (x = x0 + t s, y = y0 + t) cut out the same subspace of H_m^T as those of ts_core (x = x0 + t, y = y0 + t s).
 4. Squares: for a twisted tensor tau of H_m^T chosen in the kernel of the conditions at one triple point (when
    that kernel is not zero) or at random in H_m^T, tau^2 * prod_T l is a tensor of degree 2m of the trivial
    character; "tau passes the conditions of T at the triple point q" must be equivalent to "tau^2 passes the
    conditions of the trivial character at q", for each of the eight q.  This tests the rule floor((K + n_p)/2)
    for twisted characters against the rule of the trivial character.
 5. The tensor omega_3 (m = 3, T = the four cells (+-1,0), (0,+-1), i.e. the lines x = 0, y = 0, x + y = +-2) fails
    at exactly two triple points, the ones with E = 0, alpha = +-beta, i.e. (x,y) = (-1,1) and (1,-1).
 6. Negative control for item 4: the same comparison with n_p replaced by n_p mod 2 at the affine triple points.

Run from the repository root:  python3 -I experiments/research-pairing/round17_tensor_scan/ts_checks.py
Needs numpy, python-flint and gcc.  About 3 minutes.  Last line: # matches / # DIFFERS against ts_checks.txt.
"""
import sys
from math import comb
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import ts_core as ts                                               # noqa: E402

P = ts.P1
RUN16 = True
rng = np.random.default_rng(20261130)
out = []
ok = True


def say(s):
    out.append(s)
    print(s, flush=True)


def inv(a):
    return pow(int(a) % P, P - 2, P)


def conv2(A, B):
    """product of two 2D polynomial arrays mod P."""
    C = np.zeros((A.shape[0] + B.shape[0] - 1, A.shape[1] + B.shape[1] - 1), dtype=np.int64)
    if A.size > B.size:
        A, B = B, A
    for i, j in zip(*np.nonzero(A)):
        C[i:i + B.shape[0], j:j + B.shape[1]] = (C[i:i + B.shape[0], j:j + B.shape[1]] + int(A[i, j]) * B) % P
    return C


def trim(A):
    n = 1 + max([i + j for i, j in zip(*np.nonzero(A))], default=0)
    return A[:n, :n]


def regular_vector(m, T=(), sym=None):
    res, st, K, Nreg = ts.analyse(m, T, P, sym)
    return res, st, K, Nreg


def evaluate(st, Avec, x, y, dx, dy):
    """value of sum_k A_k dx^k dy^(m-k) / Den at a point, mod P (Avec: (m+1, M+1, M+1))."""
    m, M = st.m, st.M
    xp = np.array([pow(x, i, P) for i in range(M + 1)], dtype=object)
    yp = np.array([pow(y, i, P) for i in range(M + 1)], dtype=object)
    tot = 0
    for k in range(m + 1):
        v = int((xp @ Avec[k].astype(object) @ yp) % P)
        tot = (tot + v * pow(dx, k, P) * pow(dy, m - k, P)) % P
    den = 1
    for c in ts.CS:
        den = den * pow(x - c, st.PX[c], P) * pow(y - c, st.PY[c], P) % P
    for c in ts.ZS:
        den = den * pow(x + y - c, st.PZ[c], P) % P
    return tot * inv(den) % P


# ---- 1. identification of omega_4 ------------------------------------------------------------------------
res4, st4, K4, N4 = regular_vector(4)
assert res4['dimH'] == 6 and res4['dreg'] == 1
A4 = st4.arrays(ts.matmul_mod(K4, N4, P))[0]
ratios = set()
for _ in range(30):
    a, b, da, db = (int(v) for v in rng.integers(2, P - 2, size=4))
    u0 = (a * db - b * da) % P
    num = (pow(u0, 4, P) - a * a * pow(db, 4, P) - b * b * pow(da, 4, P) - 3 * (a * a + b * b) * da * da * db * db
           + 4 * a * b * da * db * (da * da + db * db) + 3 * da * da * db * db) % P
    D = (1 - a * a) * (1 - b * b) * (1 - (a - b) ** 2) * (1 - (a + b) ** 2) % P
    closed = num * inv(D) % P
    ib = inv(b)
    x, y = (1 - a) * ib % P, (1 + a) * ib % P
    dx = (-da * b - (1 - a) * db) * ib * ib % P
    dy = (da * b - (1 + a) * db) * ib * ib % P
    mine = evaluate(st4, A4, x, y, dx, dy)
    ratios.add(mine * inv(closed) % P)
c1 = len(ratios) == 1
ok &= c1
say('1. m = 4, trivial character: dim H = %d, regular on V~: %d; the regular tensor is a constant multiple of the '
    'closed form omega_4 at 30 random points: %s' % (res4['dimH'], res4['dreg'], c1))

# ---- 2. powers ---------------------------------------------------------------------------------------------
powA = [A4[k] for k in range(5)]            # numerators of omega_4^j as lists indexed by k
cur = [trim(a) for a in powA]
base = [trim(a) for a in powA]
for j, m in ((2, 8), (3, 12), (4, 16)):
    new = [None] * (m + 1)
    for k1, a1 in enumerate(cur):
        for k2, a2 in enumerate(base):
            c = conv2(a1, a2)
            if new[k1 + k2] is None:
                new[k1 + k2] = c
            else:
                s = max(new[k1 + k2].shape[0], c.shape[0])
                t = np.zeros((s, s), dtype=np.int64)
                t[:new[k1 + k2].shape[0], :new[k1 + k2].shape[1]] += new[k1 + k2]
                t[:c.shape[0], :c.shape[1]] += c
                new[k1 + k2] = t % P
    cur = new
    if m == 16 and not RUN16:
        break
    res, st, K, N = regular_vector(m, sym=('klein', 1, 1))
    good = res['dreg'] == 1
    if good:
        A = st.arrays(ts.matmul_mod(K, N, P))[0]
        # compare up to a constant
        ref = None
        for k in range(m + 1):
            B = np.zeros_like(A[k])
            B[:cur[k].shape[0], :cur[k].shape[1]] = cur[k]
            nz = np.nonzero(B)
            if ref is None and len(nz[0]):
                ref = int(A[k][nz[0][0], nz[1][0]]) * inv(B[nz[0][0], nz[1][0]]) % P
            good &= bool(((B * ref - A[k]) % P == 0).all())
        good &= ref not in (None, 0)
    ok &= good
    say('2. m = %d, trivial character, eigenspace (+,+): dim H = %d, regular on V~: %d; the regular tensor is a '
        'constant multiple of (omega_4)^%d: %s' % (m, res['dimH'], res['dreg'], j, good))


# ---- 3. second chart ---------------------------------------------------------------------------------------
def chart2_conditions(st, A, x0, y0):
    m, M = st.m, st.M
    d = A.shape[0]
    npt = st.nT([('x', x0), ('y', y0), ('z', x0 + y0)])
    op = st.PX[x0] + st.PY[y0] + st.PZ[x0 + y0]
    Tx = np.array([[comb(a, i) * pow(x0 % P, a - i, P) % P if a >= i else 0 for a in range(M + 1)]
                   for i in range(M + 1)], dtype=np.int64)
    Ty = np.array([[comb(b, j) * pow(y0 % P, b - j, P) % P if b >= j else 0 for b in range(M + 1)]
                   for j in range(M + 1)], dtype=np.int64)
    Ash = np.einsum('ia,vkab->vkib', Tx, A) % P
    Ash = np.einsum('jb,vkib->vkij', Ty, Ash) % P
    outs = []
    for K in range(m + 1):
        mu = op + 2 * K - m - (K + npt) // 2
        if mu <= 0:
            continue
        G = np.zeros((d, mu + M + 1, mu + M + 1), dtype=np.int64)
        for k in range(m - K, m + 1):
            i0, j0 = k - m + K, m - k
            G[:, i0:i0 + M + 1, j0:j0 + M + 1] = (G[:, i0:i0 + M + 1, j0:j0 + M + 1]
                                                  + comb(k, m - K) % P * Ash[:, k]) % P
        ii, jj = np.nonzero(np.add.outer(np.arange(mu), np.arange(mu)) < mu)
        outs.append(G[:, ii, jj])
    return np.hstack(outs) if outs else np.zeros((d, 0), dtype=np.int64)


def rank(C):
    C = C[:, C.any(axis=0)]
    if C.shape[1] == 0:
        return 0
    return ts.to_flint(C, P).rank()


AFF = [(0, 0), (1, 1), (-1, -1), (1, -1), (-1, 1)]
cases3 = [(4, ()), (6, ()), (7, ()), (8, ()), (9, ()), (3, ((-1, 0), (0, -1), (0, 1), (1, 0))),
          (6, ((-1, -1), (0, 0))), (7, ((-1, -1), (0, 0))), (7, ((-1, -1), (-1, 0), (0, -1), (0, 0))),
          (8, ((-1, -1), (-1, 0))), (8, ((-1, 0), (0, -1), (0, 1), (1, 0))), (9, ((-1, -1), (1, 1)))]
n3 = bad3 = 0
for (m, T) in cases3:
    st = ts.Setup(m, T, P)
    d0, K = st.solve_H()
    if d0 == 0:
        continue
    A = st.arrays(K)
    conds = dict(st.node_conditions(A))
    for (x0, y0) in AFF:
        C1 = conds['p(%d,%d)' % (x0, y0)]
        C2 = chart2_conditions(st, A, x0, y0)
        r1, r2, r12 = rank(C1), rank(C2), rank(np.hstack([C1, C2]))
        n3 += 1
        bad3 += not (r1 == r2 == r12)
ok &= bad3 == 0
say('3. second chart of the blow-up at the affine triple points: %d pairs (m, T, point) compared (12 pairs (m, T) '
    'with dim H > 0 among the listed ones, 5 points each), same subspace in %d' % (n3, n3 - bad3))


# ---- 4. squares ---------------------------------------------------------------------------------------------
def line_poly(kind, c):
    if kind == 'x':
        return np.array([[-c % P], [1]], dtype=np.int64)
    if kind == 'y':
        return np.array([[-c % P, 1]], dtype=np.int64)
    return np.array([[-c % P, 1], [1, 0]], dtype=np.int64)


def square(st, Avec):
    """numerators (2m+1, M'+1, M'+1) of tau^2 prod_T l in the normal form of the trivial character, degree 2m."""
    m = st.m
    st2 = ts.Setup(2 * m, (), P)
    F = np.array([[1]], dtype=np.int64)
    for kind, cs, PP, ee in (('x', ts.CS, st.PX, st.ex), ('y', ts.CS, st.PY, st.ey), ('z', ts.ZS, st.PZ, st.ez)):
        for c in cs:
            for _ in range(m - 2 * PP[c] + ee[c]):
                F = conv2(F, line_poly(kind, c))
    tr = [trim(Avec[k]) for k in range(m + 1)]
    A2 = np.zeros((1, 2 * m + 1, st2.M + 1, st2.M + 1), dtype=np.int64)
    for k1 in range(m + 1):
        if not tr[k1].any():
            continue
        for k2 in range(m + 1):
            if not tr[k2].any():
                continue
            c = conv2(conv2(tr[k1], tr[k2]), F)
            c = trim(c)
            A2[0, k1 + k2, :c.shape[0], :c.shape[1]] = (A2[0, k1 + k2, :c.shape[0], :c.shape[1]] + c) % P
    return st2, A2


cases4 = [(3, ((-1, 0), (0, -1), (0, 1), (1, 0))), (4, ((-1, -1), (0, 0))), (4, ((-1, -1), (1, 1))),
          (4, ((-1, 0), (0, 0))), (5, ((-1, -1), (1, 1))), (5, ((-1, 0), (0, -1))), (5, ((-1, 0), (1, 0))),
          (5, ((-1, -1), (-1, 0), (-1, 1), (0, 0))), (6, ((-1, -1), (0, 0))), (6, ((-1, -1), (-1, 1))),
          (6, ((-1, 0), (0, -1), (0, 1), (1, 0))), (6, ((-1, -1), (-1, 0))), (7, ((-1, -1), (0, 0))),
          (7, ((-1, -1), (-1, 0), (0, -1), (0, 0)))]
n4 = bad4 = ntens = npar = badpar = 0
npass = 0
for (m, T) in cases4:
    st = ts.Setup(m, T, P)
    d0, K = st.solve_H()
    if d0 == 0:
        continue
    A = st.arrays(K)
    conds = list(st.node_conditions(A))
    st.parity_rule = True
    conds_par = list(st.node_conditions(A))
    st.parity_rule = False
    # test vectors: a random element of H, and for each point a random element of the kernel of its conditions
    vecs = [rng.integers(1, P, size=d0)]
    for name, C in conds:
        C = C[:, C.any(axis=0)]
        if C.shape[1] == 0:
            continue
        Nn, n = ts.flint_kernel(ts.to_flint(C.T, P), P)
        if Nn is not None and 0 < n:
            Nn = ts.from_flint(Nn)
            vecs.append(Nn @ rng.integers(1, P, size=n) % P)
    seen = set()
    for v in vecs:
        v = np.asarray(v, dtype=np.int64) % P
        if tuple(v) in seen:
            continue
        seen.add(tuple(v))
        ntens += 1
        pass1 = [not ((v @ C) % P).any() for name, C in conds]
        passpar = [not ((v @ C) % P).any() for name, C in conds_par]
        tau = np.tensordot(v, A, axes=(0, 0)) % P
        st2, A2 = square(st, tau)
        pass2 = [not C2.any() for name, C2 in st2.node_conditions(A2)]
        for q in range(8):
            n4 += 1
            bad4 += pass1[q] != pass2[q]
            npass += pass1[q]
            if q >= 3:
                npar += 1
                badpar += passpar[q] != pass2[q]
ok &= bad4 == 0
say('4. squares: %d tensors tau from %d twisted pairs (m, T); %d comparisons (tensor, triple point), of which %d '
    'with tau regular along the exceptional curve; "tau passes" equals "tau^2 passes (trivial character, degree '
    '2m)" in %d' % (ntens, len(cases4), n4, npass, n4 - bad4))

c6 = badpar > 0
ok &= c6
say('6. negative control: with n_p replaced by its parity (the literal reading of "eps(E_p) = 1 if an odd number of '
    'the three lines lie in T") at the five affine triple points, %d of %d comparisons of item 4 disagree with '
    'the squares (so the rule must use n_p itself when eta*sqrt(prod_T l) is written with the plane equations of '
    'the lines): %s' % (badpar, npar, c6))

# ---- 5. omega_3 --------------------------------------------------------------------------------------------
res, st, K, N = regular_vector(3, ((-1, 0), (0, -1), (0, 1), (1, 0)))
A = st.arrays(K)
fails = [name for name, C in st.node_conditions(A) if C.any()]
c5 = res['dimH'] == 1 and fails == ['p(1,-1)', 'p(-1,1)']
ok &= c5
say('5. m = 3, T = {(-1,0), (0,-1), (0,1), (1,0)}: dim H = %d; fails exactly at the triple points %s (expected: '
    'the two points E = 0, alpha = +-beta, i.e. (x,y) = (1,-1), (-1,1)): %s' % (res['dimH'], fails, c5))

txt = HERE / 'ts_checks.txt'
body = 'Written by an AI model, not read by a person.\n' + '\n'.join(out) + '\n'
if not ok:
    print('# DIFFERS')
elif not txt.exists():
    txt.write_text(body + '# matches\n')
    print('# matches')
else:
    print('# matches' if txt.read_text() == body + '# matches\n' else '# DIFFERS')
