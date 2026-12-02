"""Written by an AI model (g1c), not read by a person.

Item 2 search (rational case): curves of genus 1 on V over a RATIONAL plane curve Gamma of degree d.
A map x = (E, al, be): P^1 -> P^2 (binary forms of degree d, no common zero) gives the nine cell forms
f_ij = E + i al + j be.  The components of the preimage of Gamma in V have genus 1 + 2^(r-2)(b - 4), b = number of
points of P^1 where some f_ij has odd order; genus 1 <=> b = 4.  So: every f_ij = lambda * O_ij * q_ij^2 with O_ij a
divisor of one squarefree quartic B (the 4 odd points), and lcm(O_ij) = B.
Search over F_p, exhaustive for each B up to PGL2(F_p) x scaling: E (centre cell, normalised) and G = E + al,
G' = E + be from the allowed set A_B = { lambda O q^2 : O | B over F_p, deg O = d mod 2 }; meet-in-the-middle as in
m3v's v4_search.py: list G with G and 2E - G allowed, then test the four corners on pairs.
Controls: (a) b = 3, d = 1 (B a cubic): must find the lines alpha = 0, beta = 0 (the 128 conics);
          (b) d = 1 with E = 0 allowed (the centre line, b = 4): must find it.
Usage: python3 rat_b4.py p d [control]
"""
import sys, itertools, time
import numpy as np
import sympy as sp

p = int(sys.argv[1]); d = int(sys.argv[2]); mode = sys.argv[3] if len(sys.argv) > 3 else 'main'
INV = np.array([0] + [pow(x, p - 2, p) for x in range(1, p)], dtype=np.int64)
W = {}
def weights(n):
    if n not in W:
        W[n] = (p ** np.arange(n, dtype=np.int64))[::-1].copy()
    return W[n]
def normalize(A):
    A = A % p
    nz = A != 0
    first = np.argmax(nz, axis=1)
    lead = A[np.arange(A.shape[0]), first]
    return (A * INV[lead][:, None]) % p, nz.any(axis=1)
def encode(A):
    return (A % p) @ weights(A.shape[1])
def mul(a, b):
    return np.convolve(a, b) % p
def all_forms(n):
    """all nonzero normalised binary forms of degree n (coefficient vectors of length n+1)"""
    out = []
    for k in range(n + 1):
        rest = n - k
        grid = (np.array(list(itertools.product(range(p), repeat=rest)), dtype=np.int64).reshape(-1, rest)
                if rest > 0 else np.zeros((1, 0), dtype=np.int64))
        blk = np.zeros((grid.shape[0], n + 1), dtype=np.int64); blk[:, k] = 1; blk[:, k + 1:] = grid
        out.append(blk)
    return np.vstack(out)
s, t = sp.symbols('s t')
def to_poly(v):
    n = len(v) - 1
    return sp.Poly(sum(int(c) * s**(n - k) * t**k for k, c in enumerate(v)), s, t, modulus=p)
def factors_binary(v):
    """irreducible factors of a binary form over F_p, as coefficient vectors (with multiplicity)"""
    v = [int(x) % p for x in v]
    n = len(v) - 1
    m_inf = 0
    while m_inf <= n and v[m_inf] == 0:
        m_inf += 1                         # leading zeros: factor t^m_inf
    res = [np.array([0, 1], dtype=np.int64)] * m_inf
    rest = v[m_inf:]
    deg = len(rest) - 1
    if deg > 0:
        x = sp.symbols('x')
        P = sp.Poly(sum(c * x**(deg - k) for k, c in enumerate(rest)), x, modulus=p)
        _, fl = P.factor_list()
        for f, e in fl:
            cs = [int(c) % p for c in f.all_coeffs()]
            res += [np.array(cs, dtype=np.int64)] * e
    return res
def squarefree4(v):
    fs = factors_binary(v)
    keys = [tuple(f) for f in fs]
    return len(set(keys)) == len(keys)

# ---- B: squarefree binary forms of degree bdeg up to PGL2 x scaling (union-find over generators) ----
bdeg = 3 if mode == 'b3' else 4
F = all_forms(bdeg)
codes = encode(F)
pos = {c: i for i, c in enumerate(codes.tolist())}
parent = list(range(len(F)))
def find(i):
    while parent[i] != i:
        parent[i] = parent[parent[i]]; i = parent[i]
    return i
from math import comb
def subst(kind, g=None):
    n = bdeg
    M = np.zeros((n + 1, n + 1), dtype=np.int64)
    for k in range(n + 1):
        if kind == 'shift':
            for j in range(n - k + 1): M[k + j, k] += comb(n - k, j)
        elif kind == 'scale':
            M[k, k] = pow(g, n - k, p)
        else:
            M[n - k, k] = 1
    return M % p
gen = [subst('shift'), subst('swap')] + [subst('scale', g) for g in range(2, p)]
for M in gen:
    img, _ = normalize(F @ M.T)
    ic = encode(img).tolist()
    for i, c in enumerate(ic):
        a, b = find(i), find(pos[c])
        if a != b: parent[a] = b
reps = {}
for i in range(len(F)):
    r_ = find(i)
    if r_ not in reps:
        reps[r_] = F[i]
Breps = [v for v in reps.values() if squarefree4(v)]
t0 = time.time()

def allowed_set(Bv):
    """normalised codes of lambda*O*q^2, O | B over F_p with deg O = d mod 2; dict code -> deg O"""
    fs = factors_binary(Bv)
    divs = {}
    for k in range(len(fs) + 1):
        for sub in itertools.combinations(range(len(fs)), k):
            O = np.array([1], dtype=np.int64)
            for i in sub:
                O = mul(O, fs[i])
            dO = len(O) - 1
            if dO <= d and (d - dO) % 2 == 0:
                divs[tuple(O.tolist())] = O
    A = {}
    for O in divs.values():
        m = (d - (len(O) - 1)) // 2
        Q = all_forms(m) if m > 0 else np.ones((1, 1), dtype=np.int64)
        for lam in range(1, p):
            rows = []
            for q in Q:
                rows.append(mul(mul(q, q), O) * lam % p)
            R, _ = normalize(np.array(rows, dtype=np.int64))
            for c in encode(R).tolist():
                A[c] = len(O) - 1
    return A

def odd_support_degree(forms, Bv):
    """number of roots of B (over F_p-bar) at which some form has odd order = deg lcm of odd parts"""
    fs = factors_binary(Bv)
    used = set()
    for f in forms:
        if not np.any(f % p):
            continue
        ff = factors_binary(f)
        for i, g in enumerate(fs):
            mult = sum(1 for h in ff if tuple(h) == tuple(g))
            if mult % 2 == 1:
                used.add(i)
    return sum(len(fs[i]) - 1 for i in used)

hits = []
for Bv in Breps:
    A = allowed_set(Bv)
    if not A:
        continue
    Acodes = np.array(sorted(A), dtype=np.int64)
    # decode allowed normalised forms
    Aforms = np.zeros((len(Acodes), d + 1), dtype=np.int64)
    c_ = Acodes.copy()
    for k in range(d, -1, -1):
        Aforms[:, k] = c_ % p; c_ //= p
    allG = np.vstack([Aforms * lam % p for lam in range(1, p)])        # all allowed forms (any scaling)
    Es = Aforms if mode != 'E0' else np.zeros((1, d + 1), dtype=np.int64)
    for E in Es:
        H2 = (2 * E[None, :] - allG) % p
        Hn, nz = normalize(H2)
        ok = np.isin(encode(Hn), Acodes) & nz
        L = allG[ok]
        if len(L) == 0:
            continue
        # pairs
        for G1 in L:
            C1 = (G1[None, :] + L - E[None, :]) % p          # E + al + be
            C2 = (G1[None, :] - L + E[None, :]) % p          # E + al - be
            C3 = (-G1[None, :] + L + E[None, :]) % p         # E - al + be
            C4 = (3 * E[None, :] - G1[None, :] - L) % p      # E - al - be
            good = np.ones(len(L), dtype=bool)
            for Cx in (C1, C2, C3, C4):
                Cn, nz = normalize(Cx)
                good &= np.isin(encode(Cn), Acodes) & nz
            for G2 in L[good]:
                al = (G1 - E) % p; be = (G2 - E) % p
                M3 = np.vstack([E, al, be])
                rk = sp.Matrix(M3.tolist()).rank(iszerofunc=lambda x: x % p == 0)
                hits.append((tuple(Bv), tuple(E), tuple(al), tuple(be)))
print('p=%d d=%d mode=%s: %d B classes (deg %d squarefree), raw hits %d, time %.1fs'
      % (p, d, mode, len(Breps), bdeg, len(hits), time.time() - t0))
# classify hits
def rank_mod_p(rows):
    Mx = sp.Matrix(rows)
    # Gaussian elimination mod p
    Mx = [[int(x) % p for x in r] for r in rows]
    r_ = 0; ncol = len(Mx[0])
    for c in range(ncol):
        piv = next((i for i in range(r_, len(Mx)) if Mx[i][c]), None)
        if piv is None: continue
        Mx[r_], Mx[piv] = Mx[piv], Mx[r_]
        iv = pow(Mx[r_][c], p - 2, p)
        Mx[r_] = [x * iv % p for x in Mx[r_]]
        for i in range(len(Mx)):
            if i != r_ and Mx[i][c]:
                f = Mx[i][c]; Mx[i] = [(x - f * y) % p for x, y in zip(Mx[i], Mx[r_])]
        r_ += 1
    return r_
summary = {}
examples = {}
for (Bv, E, al, be) in hits:
    rows = [list(E), list(al), list(be)]
    rk = rank_mod_p(rows)
    if rk < 3:
        key = ('rank%d' % rk, '-', '-')
        summary[key] = summary.get(key, 0) + 1
        examples.setdefault(key, (Bv, E, al, be))
        continue
    polys = [to_poly(r) for r in rows if any(x % p for x in r)]
    g = polys[0]
    for q in polys[1:]:
        g = sp.gcd(g, q)
    gdeg = g.total_degree()
    cells = [np.array(E) + i * np.array(al) + j * np.array(be) for i in (-1, 0, 1) for j in (-1, 0, 1)]
    b = odd_support_degree(cells, np.array(Bv))
    key = ('rank%d' % rk, 'gcd_deg%d' % gdeg, 'b=%d' % b)
    summary[key] = summary.get(key, 0) + 1
    examples.setdefault(key, (Bv, E, al, be))
for k in sorted(summary):
    ex = examples[k]
    ex = tuple(tuple(int(x) for x in v) for v in ex)
    if k[0] == 'rank3':
        print('  ', k, summary[k], ' example B,E,al,be =', ex)
    else:
        print('  ', k, summary[k], ' (image a point or a line: degenerate)')
n3 = sum(v for k, v in summary.items() if k[0] == 'rank3')
print('   genuine curves (rank 3): %d hits; with gcd 0 and b = 4: %d' % (n3, sum(v for k, v in summary.items() if k == ('rank3', 'gcd_deg0', 'b=4'))))
