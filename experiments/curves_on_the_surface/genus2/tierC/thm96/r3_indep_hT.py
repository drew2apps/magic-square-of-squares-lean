#!/usr/bin/env python3
"""
indep_hT.py -- separate AI review r3 (Claude): an independent construction of h_T(m) = dim H^0(V^sm, S^m Omega)_T.
Written by the reviewer from the mathematics only; it does not import or adapt orbi_affine.py or orbi_count.py.

Different chart from the writer's: the line at infinity is lambda = E + 2 alpha + 5 beta (not a cell line),
so all nine cell lines are affine: L_c = 1 + (i-2) x + (j-5) y, x = alpha/lambda, y = beta/lambda.
phi_T = prod_{c in T} z_c / lambda^{|T|/2}, phi_T^2 = prod_{c in T} L_c; chi_T-part = {phi_T pi^* theta}.
theta = sum_k f_k dx^(m-k) dy^k, f_k = F_k / P, P = prod_{all 9 c} L_c^{e_c}, e_c = floor((m + eps_c)/2).
Conditions:
  cell line c: frame t = L_c, s = y; coefficient G_{c,k'} of dt^(m-k') ds^k' of P*theta divisible by
     L_c^(e_c - floor((m - k' + eps_c)/2))   [v_D(phi_T) = eps_c, v_D(t) = 2, dt = w*(unit dw + w*...)]
  line at infinity (unbranched, v(phi_T) = -|T|/2): u = 1/x, v = y/x; u^{2m} theta = sum_j H_j du^(m-j) dv^j
     computed by expanding products of 1-forms; with Ft_k = u^N F_k(1/u, v/u), S_j = sum_k coef_{jk} Ft_k must be
     divisible by u^(|T|/2 + N + 2m - deg P).
Degree bound N = deg P - m (any element has deg F_k <= deg P - m - |T|/2, by the top-degree argument).
Ranks: exact over Q with python-flint fmpz_mat.rank (rows cleared of denominators), or modulo a prime (nmod_mat).
Usage: python3 indep_hT.py m [exact|modp] [Tfilter]
"""
import sys, itertools
from fractions import Fraction
from math import comb, lcm
import flint

CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]

def even_sets():
    for mask in range(512):
        if bin(mask).count("1") % 2 == 0:
            yield frozenset(CELLS[n] for n in range(9) if mask >> n & 1)

# --- tiny polynomial algebra: dict {(e1,e2): Fraction}
def mul(A, B):
    C = {}
    for k1, x in A.items():
        for k2, y in B.items():
            k = (k1[0]+k2[0], k1[1]+k2[1]); C[k] = C.get(k, 0) + x*y
    return {k: v for k, v in C.items() if v}
def add(A, B, s=1):
    C = dict(A)
    for k, v in B.items(): C[k] = C.get(k, 0) + s*v
    return {k: v for k, v in C.items() if v}
def pw(A, n):
    R = {(0, 0): Fraction(1)}
    for _ in range(n): R = mul(R, A)
    return R

# 1-forms as pairs (coef of d1, coef of d2) with polynomial coefficients; symmetric products as dict power-> poly
def symprod(forms):
    """product of 1-forms -> dict {k: poly} meaning sum poly * d1^(n-k) d2^k"""
    R = {0: {(0, 0): Fraction(1)}}
    for (a, b) in forms:
        S = {}
        for k, p in R.items():
            S[k] = add(S.get(k, {}), mul(p, a))
            S[k+1] = add(S.get(k+1, {}), mul(p, b))
        R = {k: v for k, v in S.items() if v}
    return R

def build(m, T, N=None):
    eps = {c: int(c in T) for c in CELLS}
    e = {c: (m + eps[c]) // 2 for c in CELLS}
    degP = sum(e.values())
    if N is None: N = degP - m
    monos = [(p, q) for p in range(N+1) for q in range(N+1-p)]
    idx = {(k, pq): n for n, (k, pq) in enumerate(itertools.product(range(m+1), monos))}
    rows = []
    for c in CELLS:
        i, j = c; a, b = i-2, j-5
        # x = (t - 1 - b s)/a, y = s ; dx = (dt - b ds)/a, dy = ds    (frame d1 = dt, d2 = ds)
        X = {(1, 0): Fraction(1, a), (0, 0): Fraction(-1, a), (0, 1): Fraction(-b, a)}
        Y = {(0, 1): Fraction(1)}
        dX = ({(0, 0): Fraction(1, a)}, {(0, 0): Fraction(-b, a)})
        dY = ({}, {(0, 0): Fraction(1)})
        Xp = [pw(X, n) for n in range(N+1)]; Yp = [pw(Y, n) for n in range(N+1)]
        frame = {k: symprod([dX]*(m-k) + [dY]*k) for k in range(m+1)}   # dx^(m-k) dy^k in dt, ds
        for kp in range(m+1):            # coefficient of dt^(m-kp) ds^kp
            r = e[c] - (m - kp + eps[c]) // 2
            if r <= 0: continue
            acc = {}
            for k in range(m+1):
                w = frame[k].get(kp, {})
                if not w: continue
                for pq in monos:
                    poly = mul(w, mul(Xp[pq[0]], Yp[pq[1]]))
                    for (xe, ye), cf in poly.items():
                        if xe < r:
                            row = acc.setdefault((xe, ye), {})
                            n = idx[(k, pq)]; row[n] = row.get(n, 0) + cf
            rows += [r_ for r_ in acc.values()]
    # infinity: x = 1/u, y = v/u ; u^2 dx = -du ; u^2 dy = -v du + u dv
    dXu = ({(0, 0): Fraction(-1)}, {})
    dYu = ({(0, 1): Fraction(-1)}, {(1, 0): Fraction(1)})
    frame = {k: symprod([dXu]*(m-k) + [dYu]*k) for k in range(m+1)}     # u^{2m} dx^(m-k) dy^k in du, dv
    rho = len(T)//2 + N + 2*m - degP
    for jj in range(m+1):
        acc = {}
        for k in range(m+1):
            w = frame[k].get(jj, {})
            if not w: continue
            for (p, q) in monos:
                Ft = {(N-p-q, q): Fraction(1)}
                for (ue, ve), cf in mul(w, Ft).items():
                    if ue < rho:
                        row = acc.setdefault((ue, ve), {})
                        n = idx[(k, (p, q))]; row[n] = row.get(n, 0) + cf
        rows += list(acc.values())
    rows = [{k: v for k, v in r_.items() if v} for r_ in rows]
    rows = [r_ for r_ in rows if r_]
    return len(idx), rows, idx

def int_rows(rows):
    out = []
    for r_ in rows:
        L = 1
        for v in r_.values(): L = lcm(L, Fraction(v).denominator)
        out.append({k: int(Fraction(v)*L) for k, v in r_.items()})
    return out

def rank(n, rows, mode, p=1000000007):
    if not rows: return 0
    R = int_rows(rows)
    if mode == "exact":
        M = flint.fmpz_mat(len(R), n)
        for a, r_ in enumerate(R):
            for k, v in r_.items(): M[a, k] = v
        return M.rank()
    M = flint.nmod_mat(len(R), n, p)
    for a, r_ in enumerate(R):
        for k, v in r_.items(): M[a, k] = v % p
    return M.rank()

def label(T): return "{" + ",".join("(%d,%d)" % c for c in sorted(T)) + "}"

if __name__ == "__main__":
    m = int(sys.argv[1]); mode = sys.argv[2] if len(sys.argv) > 2 else "exact"
    tot = 0; nz = []
    for T in even_sets():
        n, rows, _ = build(m, T)
        h = n - rank(n, rows, mode)
        tot += h
        if h: nz.append((label(T), h))
        print("T=%s unknowns=%d rows=%d h=%d" % (label(T), n, len(rows), h), flush=True)
    print("m=%d mode=%s: total %d; nonzero characters %d: %s" % (m, mode, tot, len(nz), nz))
