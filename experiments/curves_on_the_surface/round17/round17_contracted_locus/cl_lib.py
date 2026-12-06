"""Written by an AI model, not read by a person.

Library of round17_contracted_locus (sub-agent g1z).  Everything is modulo a prime p < 2^26.

Decoding.  The vectors of new24_*.npy (copied from the sibling folder round17_tensor_scan; UNREVIEWED data) are
decoded with ts_core.Setup(24, (), p).arrays (ts_core.py is a copy of the sibling's file, used for decoding only)
into numerators A_k(x, y), k = 0..24, of   eta = sum_k A_k dx^k dy^(24-k) / Den,
chart x = (E - alpha)/beta, y = (E + alpha)/beta.  With the direction u = dy/dx:
    N(x, y, u) = sum_k A_k(x, y) u^(24-k)        (the numerator of eta/dx^24).
Rows of the 3 x d matrix of the contracted-locus test:
    N,   a = N_x + u N_y  (degree 25 in u),   b = N_u  (degree 23 in u).
Arrays: A[i, k, al, be] = coefficient of x^al y^be in A_k of the i-th tensor (shape (d, 25, 85, 85)).
"""
import sys
from math import comb
from pathlib import Path

import numpy as np
import flint

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import ts_core as ts                                               # noqa: E402

M = 24
P_A = 67108763
P_B = 67108859
FILES14 = ('new24_p%d.npy', 'new24_s1-1_p%d.npy', 'new24_s-11_p%d.npy', 'new24_s-1-1_p%d.npy')


def load(p, which=14):
    """which = 14: all four Klein eigenspaces (only p = P_A); which = 9: the eigenspace (+,+)."""
    st = ts.Setup(M, (), p)
    names = FILES14 if which == 14 else FILES14[:1]
    R = np.concatenate([np.load(HERE.parent / "round17_tensor_scan" / (n % p)) for n in names], axis=0) % p
    A = st.arrays(R.T.copy())
    assert A.shape[0] == which
    return A                                                       # (d, 25, 85, 85)


def dx_arr(A, p):
    D = np.zeros_like(A)
    n = A.shape[-2]
    D[..., :n - 1, :] = A[..., 1:, :] * np.arange(1, n, dtype=np.int64)[:, None] % p
    return D


def dy_arr(A, p):
    D = np.zeros_like(A)
    n = A.shape[-1]
    D[..., :, :n - 1] = A[..., :, 1:] * np.arange(1, n, dtype=np.int64)[None, :] % p
    return D


def restrict_line(A, c1, c0, p):
    """A[..., al, be] -> coefficients in x of A(x, c1 x + c0): shape (..., n)."""
    n = A.shape[-1]
    Bin = np.zeros((n, n), dtype=np.int64)
    for b in range(n):
        for j in range(b + 1):
            Bin[b, j] = comb(b, j) % p * pow(c0, b - j, p) % p * pow(c1, j, p) % p
    T = (A % p) @ Bin % p                                          # T[..., al, j]
    out = np.zeros(A.shape[:-2] + (2 * n - 1,), dtype=np.int64)
    for al in range(n):
        out[..., al:al + n] += T[..., al, :]
    out %= p
    assert not out[..., n:].any()
    return out[..., :n]


def nab_on_line(A, c1, c0, p):
    """returns Nl, al, bl of shape (d, 26, 85): [i, e, n] = coefficient of u^e x^n of N, a, b restricted to
    the line y = c1 x + c0."""
    d, m1, n, _ = A.shape
    RA = restrict_line(A, c1, c0, p)                               # (d, 25, n)
    RX = restrict_line(dx_arr(A, p), c1, c0, p)
    RY = restrict_line(dy_arr(A, p), c1, c0, p)
    Nl = np.zeros((d, M + 2, n), dtype=np.int64)
    al = np.zeros_like(Nl)
    bl = np.zeros_like(Nl)
    for k in range(M + 1):
        e = M - k
        Nl[:, e] = RA[:, k]
        al[:, e] = (al[:, e] + RX[:, k]) % p
        al[:, e + 1] = (al[:, e + 1] + RY[:, k]) % p
        if e:
            bl[:, e - 1] = e * RA[:, k] % p
    return Nl, al, bl


def eval_point(A, x0, y0, u0, p):
    """values (N, N_x, N_y, N_u) at a point, each a list of d residues."""
    n = A.shape[-1]
    xp = np.array([pow(x0, i, p) for i in range(n)], dtype=np.int64)
    yp = np.array([pow(y0, i, p) for i in range(n)], dtype=np.int64)
    dxp = np.array([i * pow(x0, i - 1, p) % p if i else 0 for i in range(n)], dtype=np.int64)
    dyp = np.array([i * pow(y0, i - 1, p) % p if i else 0 for i in range(n)], dtype=np.int64)
    Ay = A @ yp % p                                                # (d, 25, n)
    V = Ay @ xp % p                                                # (d, 25)
    Vx = Ay @ dxp % p
    Vy = (A @ dyp % p) @ xp % p
    up = np.array([pow(u0, M - k, p) for k in range(M + 1)], dtype=np.int64)
    dup = np.array([(M - k) * pow(u0, M - k - 1, p) % p if k < M else 0 for k in range(M + 1)], dtype=np.int64)
    return V @ up % p, Vx @ up % p, Vy @ up % p, V @ dup % p


def rank_mod(rows, p):
    return flint.nmod_mat([[int(v) for v in r] for r in rows], p).rank()


def rank3(A, x0, y0, u0, p):
    """rank of the 3 x d matrix (N; a; b) and of the 4 x d matrix (N; N_x; N_y; N_u), and whether N = 0."""
    N, Nx, Ny, Nu = eval_point(A, x0, y0, u0, p)
    a = (Nx + u0 * Ny) % p
    return rank_mod([N, a, Nu], p), rank_mod([N, Nx, Ny, Nu], p), not N.any()


def branch_points_on_line(c1, c0, p):
    """x-coordinates of the intersections of y = c1 x + c0 with the nine cell lines, with the line x = y
    (alpha = 0) and with the lines y = x + 2, y = x - 2 (alpha = beta, alpha = -beta)."""
    out = {}
    for c in (0, 1, -1):
        out['x=%d' % c] = c % p
        out['y=%d' % c] = (c - c0) * pow(c1, -1, p) % p
    for c in (0, 2, -2):
        out['x+y=%d' % c] = (c - c0) * pow(1 + c1, -1, p) % p
    out['x=y'] = c0 * pow(1 - c1, -1, p) % p
    out['alpha=beta'] = (2 - c0) * pow(c1 - 1, -1, p) % p          # y = x + 2
    out['alpha=-beta'] = (-2 - c0) * pow(c1 - 1, -1, p) % p        # y = x - 2
    return out


# ---------------------------------------------------------------------------------------------------------
# The elimination on a line.  Input: arrays Nl, al, bl of shape (d, E, n): [i, e, j] = coefficient of u^e x^j of
# the three rows restricted to the line.  M_j(x, u) = det( (N; a; b) . C_j ), C_j a d x 3 matrix over F_p
# (j = 0, 1, 2): three F_p-combinations of the 3 x 3 minors (Cauchy-Binet).  R01 = Res_u(M_0, M_1),
# R02 = Res_u(M_0, M_2) with FORMAL degrees in u (so that a common zero at u = infinity also gives a zero), by
# evaluation at x = 0, 1, ..., T-1 and Newton interpolation; g = gcd(R01, R02).
# ---------------------------------------------------------------------------------------------------------
def combos(Nl, al, bl, C, p):
    """C: (3, d, 3).  Returns G of shape (3, 3, 3, E, n): G[j, r, c] = sum_i row_r[i] C[j, i, c]."""
    rows = np.stack([Nl, al, bl])                                  # (3, d, E, n)
    G = np.einsum('rien,jic->jrcen', rows, C) % p
    return G


def sylvester_res(f, g, m, n, p):
    """formal resultant: f, g coefficient lists (ascending), formal degrees m, n."""
    fc = [int(f[i]) if i < len(f) else 0 for i in range(m + 1)][::-1]
    gc = [int(g[i]) if i < len(g) else 0 for i in range(n + 1)][::-1]
    S = [[0] * (m + n) for _ in range(m + n)]
    for i in range(n):
        for j, c in enumerate(fc):
            S[i][i + j] = c
    for i in range(m):
        for j, c in enumerate(gc):
            S[n + i][i + j] = c
    return int(flint.nmod_mat(S, p).det())


def det3(Pm):
    (a, b, c), (d, e, f), (g, h, i) = Pm
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def minors_at(G, x0, p):
    """the three polynomials M_j(x0, u) as flint nmod_poly."""
    n = G.shape[-1]
    xp = np.array([pow(int(x0), i, p) for i in range(n)], dtype=np.int64)
    V = G @ xp % p                                                 # (3, 3, 3, E)
    return [det3([[flint.nmod_poly([int(v) for v in V[j, r, c]], p) for c in range(3)] for r in range(3)])
            for j in range(3)]


def eval_resultants(G, T, p, chunk=2000, log=None):
    """values of the three minors' degrees and of the flint resultants res(M0,M1), res(M0,M2) at x = 0..T-1;
    then corrected to the formal degrees.  Returns (R01, R02, degs) with degs the formal degrees in u."""
    n = G.shape[-1]
    E = G.shape[-2]
    Gf = G.reshape(27, E, n)
    R01 = np.zeros(T, dtype=np.int64)
    R02 = np.zeros(T, dtype=np.int64)
    dg = np.zeros((T, 3), dtype=np.int64)
    for s in range(0, T, chunk):
        xs = np.arange(s, min(T, s + chunk), dtype=np.int64)
        Vd = np.ones((len(xs), n), dtype=np.int64)
        for i in range(1, n):
            Vd[:, i] = Vd[:, i - 1] * xs % p
        vals = np.einsum('gen,tn->tge', Gf, Vd) % p                # (chunk, 27, E)
        for ti in range(len(xs)):
            v = vals[ti].tolist()
            P = [flint.nmod_poly(v[q], p) for q in range(27)]
            Ms = [det3([P[9 * j + 3 * r: 9 * j + 3 * r + 3] for r in range(3)]) for j in range(3)]
            t = s + ti
            dg[t] = [mm.degree() for mm in Ms]
            if dg[t].min() >= 0:
                R01[t] = int(Ms[0].resultant(Ms[1]))
                R02[t] = int(Ms[0].resultant(Ms[2]))
        if log:
            log('  evaluated %d of %d points' % (min(T, s + chunk), T))
    degs = [int(dg[:, j].max()) for j in range(3)]
    nfix = 0
    for t in np.nonzero((dg != np.array(degs)[None, :]).any(axis=1))[0]:
        t = int(t)
        if dg[t].min() < 0:
            R01[t] = R02[t] = 0                                    # a minor vanishes identically in u at x = t
            continue
        Ms = minors_at(G, t, p)
        cf = [[int(c) for c in mm.coeffs()] for mm in Ms]
        R01[t] = sylvester_res(cf[0], cf[1], degs[0], degs[1], p)
        R02[t] = sylvester_res(cf[0], cf[2], degs[0], degs[2], p)
        nfix += 1
    return R01, R02, degs, nfix


def newton_interpolate(vals, p):
    """the polynomial of degree < T with values vals at 0..T-1 (list of coefficients, ascending)."""
    T = len(vals)
    d = np.array(vals, dtype=np.int64) % p
    delta = np.zeros(T, dtype=np.int64)
    for k in range(T):
        delta[k] = d[0]
        d = (d[1:] - d[:-1]) % p
    # f = sum_k delta_k/k! * x(x-1)...(x-k+1)
    inv = 1
    fact = 1
    coef = np.zeros(T, dtype=np.int64)
    invf = [1] * T
    for k in range(1, T):
        fact = fact * k % p
    invfT = pow(fact, -1, p)
    for k in range(T - 1, 0, -1):
        invf[k] = invfT
        invfT = invfT * k % p
    dk = [int(delta[k]) * invf[k] % p for k in range(T)]
    top = max([k for k in range(T) if dk[k]], default=-1)
    if top < 0:
        return [0]
    P = np.zeros(top + 1, dtype=np.int64)
    P[0] = dk[top]
    ln = 1
    for k in range(top - 1, -1, -1):                               # P <- P*(x - k) + dk[k]
        Q = np.zeros(ln + 1, dtype=np.int64)
        Q[1:] = P[:ln]
        Q[:ln] = (Q[:ln] - k * P[:ln]) % p
        Q[0] = (Q[0] + dk[k]) % p
        ln += 1
        P[:ln] = Q
    return [int(c) for c in P[:ln]]


# ---------------------------------------------------------------------------------------------------------
# Full analysis of one line.
# ---------------------------------------------------------------------------------------------------------
_PARI = None


def _pari():
    global _PARI
    if _PARI is None:
        import cypari2
        _PARI = cypari2.Pari()
        _PARI.allocatemem(800 * 10 ** 6)
    return _PARI


def _xdeg(X):
    nz = np.nonzero(X.reshape(-1, X.shape[-1]).any(axis=0))[0]
    return int(nz[-1]) if len(nz) else -1


def line_gcd(A, c1, c0, p, rnd, log=None, extra=120):
    """returns a dict with the gcd g (flint nmod_poly) of the two resultants and the data needed for the fibres."""
    d = A.shape[0]
    Nl, al, bl = nab_on_line(A, c1, c0, p)
    C = np.array([[[rnd.randrange(p) for c in range(3)] for i in range(d)] for j in range(3)], dtype=np.int64)
    G = combos(Nl, al, bl, C, p)
    DX = _xdeg(Nl) + _xdeg(al) + _xdeg(bl)                         # bound for the x-degree of every minor
    # u-degrees: at most 24 + 25 + 23 = 72; the formal degrees are found from the evaluations
    DUB = 72
    T = 2 * DUB * DX + 1 + extra
    R01, R02, degs, nfix = eval_resultants(G, T, p, log=log)
    bound = (degs[0] + degs[1]) * DX
    bound2 = (degs[0] + degs[2]) * DX
    P01 = newton_interpolate(R01, p)
    P02 = newton_interpolate(R02, p)
    assert len(P01) - 1 <= bound and len(P02) - 1 <= bound2, 'degree bound violated'
    f01 = flint.nmod_poly(P01, p)
    f02 = flint.nmod_poly(P02, p)
    g = f01.gcd(f02)
    return dict(Nl=Nl, al=al, bl=bl, G=G, DX=DX, T=T, degs=degs, nfix=nfix, deg01=f01.degree(), deg02=f02.degree(),
                g=g, c1=c1, c0=c0, f01=f01, f02=f02)


def fibre(res, h, p, d_all=None):
    """h: an irreducible factor (flint nmod_poly) of g.  Looks at the fibre x = t (t a root of h in F_q):
    the gcd D(u) of the three minors M_j(t, u), and for each root u0 of D the rank of (N; a; b) at (t, u0) and
    whether N = 0 there.  Returns a list of dicts."""
    pari = _pari()
    hx = pari.Pol([int(c) for c in h.coeffs()][::-1], 'x') * pari.Mod(1, p)
    t = pari.ffgen(hx, 't')
    G = res['G']
    E = G.shape[-2]

    def at_t(vec):
        return pari.subst(pari.Pol([int(c) for c in vec][::-1], 'x') * pari.Mod(1, p), 'x', t)

    Pm = [[[pari.Pol([at_t(G[j, r, c, e]) for e in range(E)][::-1], 'u') for c in range(3)] for r in range(3)]
          for j in range(3)]
    Ms = [det3(Pm[j]) for j in range(3)]
    out = []
    degs_here = [int(pari.poldegree(mm)) if mm != 0 else -1 for mm in Ms]
    rows_t = [[pari.Pol([at_t(X[i, e]) for e in range(E)][::-1], 'u') for i in range(X.shape[0])]
              for X in (res['Nl'], res['al'], res['bl'])]

    def rank_at(u0, tt_map=None):
        vals = [[pari.subst(P if tt_map is None else pari.ffmap(tt_map, P), 'u', u0) for P in row] for row in rows_t]
        Mat = pari.matrix(3, len(vals[0]), [v for row in vals for v in row])
        return int(pari.matrank(Mat)), all(v == 0 for v in vals[0])

    if all(dd < 0 for dd in degs_here):
        # all u: describe the rank of (N; a; b) as polynomials in u at x = t, at a sample of u
        rk, n0 = rank_at(pari(12345))
        out.append(dict(u='all u (the three combinations of minors vanish identically in u)', rank_sample=rk,
                        N_zero_sample=n0))
        return out, degs_here
    if all(dd < res['degs'][j] for j, dd in enumerate(degs_here)):
        out.append(dict(u='infinity (all three leading coefficients vanish)'))
    D = Ms[0]
    for mm in Ms[1:]:
        D = pari.gcd(D, mm)
    dD = int(pari.poldegree(D))
    if dD <= 0:
        if not out:
            out.append(dict(u='none (no common root of the three combinations: an artefact of the two resultants)'))
        return out, degs_here
    fa = pari.factor(D)
    nfa = int(pari.matsize(fa)[0])
    for q in range(nfa):
        fq = fa[q, 0]
        mult = int(fa[q, 1])
        e2 = int(pari.poldegree(fq))
        if e2 == 1:
            u0 = -pari.polcoef(fq, 0) / pari.polcoef(fq, 1)
            rk, n0 = rank_at(u0)
            out.append(dict(u=str(u0), deg_u=1, mult=mult, rank=rk, N_zero=n0, u_obj=u0))
        else:
            r, mp = pari.ffextend(t, fq, 'w')
            rk, n0 = rank_at(r, mp)
            out.append(dict(u='root of an irreducible factor of degree %d over F_q' % e2, deg_u=e2, mult=mult,
                            rank=rk, N_zero=n0))
    return out, degs_here
