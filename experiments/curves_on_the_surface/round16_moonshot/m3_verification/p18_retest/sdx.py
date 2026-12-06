"""Written by an AI model (p18), not read by a person.

Retest of the scans M3-D (MOONSHOT_M3.md section 10.3, last column) and M3-S (section 11.1) with the EXACT
regularity criterion along the 256 exceptional curves (ERRATUM_M3.md: the criterion "nu >= m" used there is
sufficient, not necessary).  Written from scratch for this retest; it shares no code with sd_common.py / sd_scan.py
(the research session's) or with v1c_m4_space.py (m3v's).

Set-up.  P^2 with coordinates x = (E, alpha, beta); the nine cell lines l_ij = E + i alpha + j beta, i, j in
{-1, 0, 1}; V -> P^2 is the (Z/2)^8-cover branched on them; a character is an even subset T of the lines.
H_m^T = rational symmetric m-differentials eta on P^2, homogeneous of degree -|T|/2, such that
eta * sqrt(prod_{l in T} l) is regular on the smooth locus of V.  Along a line l (local equation f, transversal
coordinate s) this means: the coefficient of (df)^k (ds)^(m-k) has a pole of order <= floor(k/2) (l not in T) or
floor((k+1)/2) (l in T) (MOONSHOT_M3.md 10.1 (2); re-derived: w^2 = f, df = 2w dw).

Parametrisation (not the research session's).  Put e_l = max allowed pole (m//2, or (m+1)//2 for l in T),
G = prod l^(e_l), S = deg G, N = S - m - |T|/2.  Then eta * G is a global section Phi of S^m Omega(N + m), and
every such section is sum_gamma F_gamma(x) w^gamma with w = x cross dx (w_i sections of Omega(2)), deg F = N - m;
the only relations are the multiples of x0 w0 + x1 w1 + x2 w2 = 0 (from 0 -> O(-1) -> O^3 -> T(-1) = Omega(2) -> 0
and H^1(P^2, O(k)) = 0).  A basis of the quotient: the monomials x^a w^gamma with a_0 = 0 or gamma_0 = 0 (they span,
by the rewriting x0 w0 -> -x1 w1 - x2 w2; their number equals the dimension).  Those are the unknowns.

Conditions along a line l: chart x = P0 + s P1 + f Q with l(P0) = l(P1) = 0, l(Q) = 1, so l = f; the coefficient
of df^k ds^(m-k) of Phi must vanish to order e_l - allowed(k) in f; it is a polynomial of degree <= N in s, so the
f-jet is imposed at N + 1 distinct sample values of s (exact).

Conditions at a triple point p (lines a, b, c through p; local affine coordinates A = l_a / L, B = l_b / L with
L(p) != 0): locally V is z_a^2 = A, z_b^2 = B, z_c^2 = lambda A + mu B (a node); on the minimal resolution, near a
general point of the exceptional curve, z_a = t, z_b = t s (t = 0 is the exceptional curve), so A = t^2, B = t^2 s^2.
A monomial A^u B^v dA^j dB^(m-j) becomes 2^m sum_l C(m-j, l) t^(2(u+v)+m+l) s^(2v+2(m-j)-l) dt^(m-l) ds^l, and the
denominator l_a^e_a l_b^e_b l_c^e_c times sqrt of the lines of T through p contributes t^(-2E + n_T) times a
function of s alone (E = e_a + e_b + e_c, n_T = number of lines of T through p); the other lines and L are units
near the exceptional curve.  So the tensor is regular along the exceptional curve iff for every l and every
D = u + v with 2D + m + l + n_T - 2E < 0 the polynomial in s
    sum_{u+v=D, j<=m-l} phi_{u,v,j} C(m-j, l) s^(2v + 2(m-j) - l)
vanishes, phi_{u,v,j} the Taylor coefficients of the dA^j dB^(m-j) part of Phi in (A, B).  This is the exact
criterion (no "nu >= m"); it is applied at all eight triple points (the 32 nodes over a triple point are permuted
by the Galois group, which acts on the twisted tensor by a sign).  Regular on the smooth locus and along the
exceptional curves = regular on the minimal resolution (Hartogs on a smooth surface).

The old criterion (nu >= m at every node) is also computed, for comparison: all phi_{u,v,j} with
u + v < ceil(E - n_T/2 - m/2) vanish.

All linear algebra modulo a prime p (python-flint nmod_mat): a dimension modulo p is an upper bound for the
dimension over Q (all conditions are defined over Z[1/denominators], p prime to them); 0 modulo p proves 0.
"""
import itertools
from fractions import Fraction
from math import comb

import numpy as np
import flint

CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
LINES = [(1, i, j) for (i, j) in CELLS]          # coefficient vectors on (E, alpha, beta)


def cross(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def triple_points():
    """the eight points where three cell lines meet, with the indices of the three lines."""
    out = []
    for tr in itertools.combinations(range(9), 3):
        a, b, c = (LINES[k] for k in tr)
        det = dot(a, cross(b, c))
        if det == 0:
            pt = cross(a, b)
            out.append((pt, tr))
    assert len(out) == 8
    return out


def tname(T):
    return '{' + ', '.join('(%d,%d)' % CELLS[k] for k in sorted(T)) + '}'


def d4_orbits():
    gens = [lambda c: (-c[0], c[1]), lambda c: (c[0], -c[1]), lambda c: (c[1], c[0])]
    seen, reps = set(), []
    for r in range(0, 10, 2):
        for T in itertools.combinations(range(9), r):
            if T in seen:
                continue
            orb, fr = {T}, [T]
            while fr:
                S = fr.pop()
                for g in gens:
                    S2 = tuple(sorted(CELLS.index(g(CELLS[k])) for k in S))
                    if S2 not in orb:
                        orb.add(S2)
                        fr.append(S2)
            seen |= orb
            reps.append((T, len(orb)))
    return reps


class Space:
    def __init__(self, m, T, p):
        self.m, self.T, self.p = m, frozenset(T), p
        assert len(self.T) % 2 == 0
        self.e = [(m + 1) // 2 if i in self.T else m // 2 for i in range(9)]
        self.S = sum(self.e)
        self.N = self.S - m - len(self.T) // 2
        self.d = self.N - m
        d = self.d
        self.alphas = [(a0, a1, d - a0 - a1) for a0 in range(d + 1) for a1 in range(d + 1 - a0)] if d >= 0 else []
        self.gammas = [(g0, g1, m - g0 - g1) for g0 in range(m + 1) for g1 in range(m + 1 - g0)]
        # unknowns: (alpha index, gamma index) with alpha_0 == 0 or gamma_0 == 0
        self.unk = [(ia, ig) for ig, g in enumerate(self.gammas) for ia, a in enumerate(self.alphas)
                    if a[0] == 0 or g[0] == 0]
        self.n = len(self.unk)
        expected = (m + 1) * comb(d + 2, 2) + comb(m + 1, 2) * (d + 1) if d >= 0 else 0
        assert self.n == expected

    def allowed(self, i, k):
        return (k + 1) // 2 if i in self.T else k // 2

    # ------------------------------------------------------------------ along a line
    def line_rows(self, i, lc=None, rk=None):
        """conditions along the cell line i (default), or along an arbitrary line lc (E-coefficient 1) with the
        orders rk[k] of vanishing of the coefficient of df^k ds^(m-k) of Phi."""
        m, p, N = self.m, self.p, self.N
        if lc is None:
            lc = LINES[i]
            rk = [self.e[i] - self.allowed(i, k) for k in range(m + 1)]
        P0, P1, Q = line_chart(lc)
        R = max(rk)
        if R <= 0:
            return np.zeros((0, self.n), dtype=np.int64)
        K = N + 1
        svals = np.arange(2, K + 2, dtype=np.int64)          # distinct sample values of s
        # x_k(s, f) = X0_k(s) + f Q_k ; series in f truncated at order R
        X0 = [(P0[k] + svals * P1[k]) % p for k in range(3)]
        d = self.d
        # pw[k][n]: (X0_k + f Q_k)^n as array (K, R)
        pw = []
        for k in range(3):
            lst = [np.zeros((K, R), dtype=np.int64)]
            lst[0][:, 0] = 1
            base = np.zeros((K, R), dtype=np.int64)
            base[:, 0] = X0[k]
            if R > 1:
                base[:, 1] = Q[k] % p
            for n in range(1, d + 1):
                lst.append(ser_mul(lst[-1], base, p))
            pw.append(lst)
        XA = np.zeros((len(self.alphas), K, R), dtype=np.int64)
        for ia, a in enumerate(self.alphas):
            XA[ia] = ser_mul(ser_mul(pw[0][a[0]], pw[1][a[1]], p), pw[2][a[2]], p)
        # w = (P0 x P1 + f Q x P1) ds + (P0 x Q + s P1 x Q) df
        c01, cq1, c0q, c1q = cross(P0, P1), cross(Q, P1), cross(P0, Q), cross(P1, Q)
        Aser, Bval = [], []
        for k in range(3):
            A = np.zeros((K, R), dtype=np.int64)
            A[:, 0] = c01[k] % p
            if R > 1:
                A[:, 1] = cq1[k] % p
            Aser.append(A)
            Bval.append((c0q[k] + svals * c1q[k]) % p)
        # factor powers: (A_k ds + B_k df)^g, coefficient of df^kk: C(g,kk) B^kk A^(g-kk)
        Apow = [[None] * (m + 1) for _ in range(3)]
        Bpow = [[None] * (m + 1) for _ in range(3)]
        for k in range(3):
            one = np.zeros((K, R), dtype=np.int64)
            one[:, 0] = 1
            Apow[k][0] = one
            Bpow[k][0] = np.ones(K, dtype=np.int64)
            for g in range(1, m + 1):
                Apow[k][g] = ser_mul(Apow[k][g - 1], Aser[k], p)
                Bpow[k][g] = Bpow[k][g - 1] * Bval[k] % p
        rows_idx = [(k, l) for k in range(m + 1) for l in range(rk[k])]
        Mrows = np.zeros((len(rows_idx) * K, self.n), dtype=np.int64)
        col_of = {}
        for c, (ia, ig) in enumerate(self.unk):
            col_of.setdefault(ig, []).append((ia, c))
        for ig, g in enumerate(self.gammas):
            # WG[kk] = coefficient of df^kk ds^(m-kk) of w^gamma, series (K, R)
            facs = []
            for k in range(3):
                fk = []
                for kk in range(g[k] + 1):
                    fk.append(comb(g[k], kk) % p * (Apow[k][g[k] - kk] * Bpow[k][kk][:, None] % p) % p)
                facs.append(fk)
            WG = [np.zeros((K, R), dtype=np.int64) for _ in range(m + 1)]
            for k0 in range(g[0] + 1):
                for k1 in range(g[1] + 1):
                    t01 = ser_mul(facs[0][k0], facs[1][k1], p)
                    for k2 in range(g[2] + 1):
                        WG[k0 + k1 + k2] = (WG[k0 + k1 + k2] + ser_mul(t01, facs[2][k2], p)) % p
            ias = [ia for ia, c in col_of[ig]]
            cols = [c for ia, c in col_of[ig]]
            XAg = XA[ias]                                    # (na, K, R)
            for r, (k, l) in enumerate(rows_idx):
                val = np.zeros((len(ias), K), dtype=np.int64)
                for l1 in range(l + 1):
                    val = (val + XAg[:, :, l1] * WG[k][None, :, l - l1]) % p
                Mrows[r * K:(r + 1) * K, cols] = val.T
        return Mrows

    # ------------------------------------------------------------------ at a triple point
    def node_rows(self, pt, tr, exact=True, shift=0):
        """exact=True: the tensor has t-order >= shift along the exceptional curves over pt (shift = 0: regular,
        shift = 1: vanishing); exact=False: the old criterion nu >= m (shift must be 0)."""
        m, p = self.m, self.p
        a, b, c = tr
        E = self.e[a] + self.e[b] + self.e[c]
        nT = sum(1 for k in tr if k in self.T) - shift      # t-order >= shift  <=>  (order - shift) >= 0
        assert exact or shift == 0
        if exact:
            # (D, l) with 2D + m + l + nT - 2E < 0
            Dmax = -1
            for l in range(m + 1):
                for D in range(0, 100):
                    if 2 * D + m + l + nT - 2 * E < 0:
                        Dmax = max(Dmax, D)
        else:
            Dmin = -((-(2 * E - nT - m)) // 2)              # ceil(E - nT/2 - m/2)
            Dmax = Dmin - 1
        if Dmax < 0:
            return np.zeros((0, self.n), dtype=np.int64)
        n = Dmax + 1
        # chart: rows (L, l_a, l_b); x = Minv (1, A, B)
        for Lc in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 2, 3)):
            if dot(Lc, pt) != 0:
                break
        M = [list(Lc), list(LINES[a]), list(LINES[b])]
        Minv = inv3(M)
        cols3 = [[Minv[r][q] for r in range(3)] for q in range(3)]   # c0, c1, c2 (columns)
        cmod = [[int(v.numerator * pow(v.denominator, -1, p) % p) for v in col] for col in cols3]
        c0, c1, c2 = cmod
        mask = np.add.outer(np.arange(n), np.arange(n)) <= Dmax
        def lin(k):
            U = np.zeros((n, n), dtype=np.int64)
            U[0, 0] = c0[k]
            if n > 1:
                U[1, 0] = c1[k]
                U[0, 1] = c2[k]
            return U
        one = np.zeros((n, n), dtype=np.int64)
        one[0, 0] = 1
        pw = []
        for k in range(3):
            lst = [one]
            for _ in range(self.d):
                lst.append(bmul(lst[-1], lin(k), p, mask))
            pw.append(lst)
        XA = np.zeros((len(self.alphas), n, n), dtype=np.int64)
        for ia, al in enumerate(self.alphas):
            XA[ia] = bmul(bmul(pw[0][al[0]], pw[1][al[1]], p, mask), pw[2][al[2]], p, mask)
        # w = (c0 x c1 + B c2 x c1) dA + (c0 x c2 + A c1 x c2) dB   (all mod p)
        def crossm(u, v):
            return [x % p for x in cross(u, v)]
        k01, k21, k02, k12 = crossm(c0, c1), crossm(c2, c1), crossm(c0, c2), crossm(c1, c2)
        Wa, Wb = [], []
        for k in range(3):
            U = np.zeros((n, n), dtype=np.int64)
            U[0, 0] = k01[k]
            if n > 1:
                U[0, 1] = k21[k]          # times B
            Wa.append(U)
            V = np.zeros((n, n), dtype=np.int64)
            V[0, 0] = k02[k]
            if n > 1:
                V[1, 0] = k12[k]          # times A
            Wb.append(V)
        Apw = [[one] for _ in range(3)]
        Bpw = [[one] for _ in range(3)]
        for k in range(3):
            for g in range(1, m + 1):
                Apw[k].append(bmul(Apw[k][-1], Wa[k], p, mask))
                Bpw[k].append(bmul(Bpw[k][-1], Wb[k], p, mask))
        # condition list
        if exact:
            conds = [[(u, v, j, cf % p) for (u, v, j, cf) in terms] for terms in node_conditions(m, E, nT)]
        else:
            conds = [[(u, D - u, j, 1)] for D in range(Dmax + 1) for u in range(D + 1) for j in range(m + 1)]
        col_of = {}
        for cidx, (ia, ig) in enumerate(self.unk):
            col_of.setdefault(ig, []).append((ia, cidx))
        Mrows = np.zeros((len(conds), self.n), dtype=np.int64)
        for ig, g in enumerate(self.gammas):
            # coefficient of dA^j dB^(m-j) of w^gamma, bivariate (n, n)
            facs = []
            for k in range(3):
                fk = [comb(g[k], j) % p * bmul(Apw[k][j], Bpw[k][g[k] - j], p, mask) % p for j in range(g[k] + 1)]
                facs.append(fk)
            WG = [np.zeros((n, n), dtype=np.int64) for _ in range(m + 1)]
            for j0 in range(g[0] + 1):
                for j1 in range(g[1] + 1):
                    t01 = bmul(facs[0][j0], facs[1][j1], p, mask)
                    for j2 in range(g[2] + 1):
                        WG[j0 + j1 + j2] = (WG[j0 + j1 + j2] + bmul(t01, facs[2][j2], p, mask)) % p
            ias = [ia for ia, cidx in col_of[ig]]
            cidxs = [cidx for ia, cidx in col_of[ig]]
            XAg = XA[ias]
            PHI = [bmul(XAg, WG[j], p, mask) for j in range(m + 1)]     # each (na, n, n)
            for r, terms in enumerate(conds):
                val = np.zeros(len(ias), dtype=np.int64)
                for (u, v, j, cf) in terms:
                    val = (val + PHI[j][:, u, v] * cf) % p
                Mrows[r, cidxs] = val
        return Mrows

    def all_line_rows(self):
        return [self.line_rows(i) for i in range(9)]

    def all_node_rows(self, exact=True, shift=0):
        return [self.node_rows(pt, tr, exact, shift) for (pt, tr) in triple_points()]

    def conic_rows(self):
        """vanishing on the 128 conics: the coefficients of Phi vanish along alpha = 0 and beta = 0 (the
        preimages of these lines are the 128 conics; the lines are not branch lines)."""
        return [self.line_rows(None, lc, [1] * (self.m + 1)) for lc in ((0, 1, 0), (0, 0, 1))]

    def generic_line_rows(self):
        """vanishing along the preimage of the general line E + 3 alpha + 7 beta = 0 (sections of S^m Omega(-H))."""
        return [self.line_rows(None, (1, 3, 7), [1] * (self.m + 1))]


def line_chart(lc):
    """integer P0, P1, Q with l(P0) = l(P1) = 0, l(Q) = 1, independent."""
    lc = tuple(lc)
    for Q in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
        if dot(lc, Q) == 1:
            break
    else:
        raise ValueError(lc)
    ker = []
    for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
        w = tuple(v[k] - dot(lc, v) * Q[k] for k in range(3))
        if any(w) and len(ker) < 2:
            cand = ker + [w]
            if len(cand) == 1 or any(cross(cand[0], cand[1])):
                ker = cand
    P0, P1 = ker
    assert dot(lc, P0) == 0 and dot(lc, P1) == 0 and dot(P0, cross(P1, Q)) != 0
    return P0, P1, Q


def node_conditions(m, E, nT):
    """the exact conditions at a triple point, as lists of (u, v, j, integer coefficient): for each l and each
    D = u + v with 2D + m + l + nT - 2E < 0 and each exponent of s, sum phi_{u,v,j} C(m-j, l) = 0 over the terms
    A^u B^v dA^j dB^(m-j) contributing t^(2D+m+l) s^(2v+2(m-j)-l) dt^(m-l) ds^l."""
    conds = []
    for l in range(m + 1):
        for D in range(0, max(0, E) + 1):
            if 2 * D + m + l + nT - 2 * E < 0:
                for cc in range(-m, D + 1):            # cc = v - j fixes the exponent of s
                    terms = []
                    for j in range(0, m - l + 1):
                        v = cc + j
                        if 0 <= v <= D:
                            terms.append((D - v, v, j, comb(m - j, l)))
                    if terms:
                        conds.append(terms)
    return conds


def ser_mul(U, V, p):
    """truncated product of power series in f, arrays (..., R) with the same R."""
    R = U.shape[-1]
    W = np.zeros(np.broadcast_shapes(U.shape, V.shape), dtype=np.int64)
    for l1 in range(R):
        W[..., l1:] = (W[..., l1:] + U[..., l1:l1 + 1] * V[..., :R - l1]) % p
    return W


def bmul(U, V, p, mask):
    """truncated product of bivariate polynomials (..., n, n) x (n, n), kept where a + b <= Dmax (mask)."""
    n = V.shape[-1]
    W = np.zeros(U.shape, dtype=np.int64)
    for a1 in range(n):
        for b1 in range(n - a1):
            v = int(V[a1, b1])
            if v == 0:
                continue
            W[..., a1:, b1:] = (W[..., a1:, b1:] + U[..., :n - a1, :n - b1] * v) % p
    return W * mask


def inv3(M):
    M = [[Fraction(x) for x in r] for r in M]
    det = (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
           + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))
    assert det != 0
    adj = [[None] * 3 for _ in range(3)]
    for r in range(3):
        for c in range(3):
            minor = [[M[i][j] for j in range(3) if j != r] for i in range(3) if i != c]
            adj[r][c] = (-1) ** (r + c) * (minor[0][0] * minor[1][1] - minor[0][1] * minor[1][0])
    return [[adj[r][c] / det for c in range(3)] for r in range(3)]


def to_flint(A, p):
    A = np.ascontiguousarray(A % p)
    return flint.nmod_mat(A.shape[0], A.shape[1], A.ravel().tolist(), p)


def rank(blocks, p):
    A = np.vstack([B for B in blocks if B.shape[0]]) if any(B.shape[0] for B in blocks) else None
    if A is None:
        return 0
    return to_flint(A, p).rank()


def null_basis(blocks, n, p):
    """basis of the common kernel of the row blocks, as an (n x dim) numpy array."""
    nz = [B for B in blocks if B.shape[0]]
    if not nz:
        return np.eye(n, dtype=np.int64)
    X, nul = to_flint(np.vstack(nz), p).nullspace()
    return np.array([[int(X[i, j]) for j in range(nul)] for i in range(n)], dtype=np.int64).reshape(n, nul)
