# Written by an AI model (ms), not read by a person.
# Quasi-etale double covers of the Kummer cover V_A (A real arrangement, weight 2 on every line):
# (1) explicit F_2-cocycles on the covering complex X_A, normalised to vanish on a spanning tree
#     (a basis of H^1(X_A; F_2) = H^1(pi_1(V_A^o); F_2));
# (2) for each nonzero class chi, b_1^chi = dim H_1(X_A; Q_chi) (twisted by the sign character), so that
#     b_1(Y_chi) = b_1(V_A^o) + b_1^chi, Y_chi the double cover; computed mod a large prime p after a random
#     column projection: the value is an UPPER bound for the dimension over Q (rank mod p <= rank over Q,
#     projection never raises the rank).
import sys, random, itertools, time
sys.path.insert(0, __import__('os').path.join(__import__('os').environ.get('MSS_WORKSPACE', '<workspace>'), 'flintenv/lib/python3.13/site-packages'))   # python-flint of the session's venv; not needed when it is installed
import flint, numpy as np
import scipy.sparse as sp
from cover_h1 import gamma_rels, abelian2_action
from arr_pi1 import CELLS

def complex_data(n, R, act, N):
    inv_act = []
    for i in range(n):
        ia = [0]*N
        for s in range(N): ia[act[i][s]] = s
        inv_act.append(ia)
    # 2-cells as lists of (edge, sign) in path order (edge = s*n + i), with start sheet
    cells = []
    for s0 in range(N):
        for r in R:
            path = []; s = s0
            for g in r:
                if g > 0: path.append((s*n + g-1, +1)); s = act[g-1][s]
                else:
                    t = inv_act[-g-1][s]; path.append((t*n + (-g-1), -1)); s = t
            assert s == s0
            cells.append(path)
    return inv_act, cells

def spanning_tree_edges(n, act, N):
    seen = {0}; tree = set(); stack = [0]
    while stack:
        s = stack.pop()
        for i in range(n):
            t = act[i][s]
            if t not in seen: seen.add(t); tree.add(s*n + i); stack.append(t)
        # also reverse edges into s are fine to ignore: BFS over forward edges reaches all (finite group action)
    assert len(seen) == N
    return tree

def cocycle_basis_F2(n, act, N, cells):
    E = N*n
    tree = spanning_tree_edges(n, act, N)
    free = [e for e in range(E) if e not in tree]
    idx = {e: k for k, e in enumerate(free)}
    # rows: cells (mod 2 incidence on free edges)
    rows = []
    for path in cells:
        v = {}
        for e, sg in path:
            if e in idx: v[idx[e]] = v.get(idx[e], 0) ^ 1
        rows.append([k for k, b in v.items() if b])
    # nullspace over F_2 of the (#cells x #free) matrix: Gaussian elimination with python ints as bitsets
    m = len(free)
    pivots = {}   # pivot column -> row bitmask
    for r in rows:
        x = 0
        for k in r: x ^= (1 << k)
        while x:
            hb = x.bit_length() - 1
            if hb in pivots: x ^= pivots[hb]
            else: pivots[hb] = x; break
    # reduce to RREF
    cols_piv = sorted(pivots)
    for c in cols_piv:
        for c2 in cols_piv:
            if c2 != c and (pivots[c2] >> c) & 1: pivots[c2] ^= pivots[c]
    nonpiv = [c for c in range(m) if c not in pivots]
    basis = []
    for f in nonpiv:
        vec = 1 << f
        for c in cols_piv:
            if (pivots[c] >> f) & 1: vec |= (1 << c)
        basis.append({free[k] for k in range(m) if (vec >> k) & 1})
    return basis, free

def twisted_dim(n, act, N, cells, chi_edges, p=1000003, seed=0):
    """dim H_1(X; F_p twisted by chi) where chi = set of edges with value 1 (sign -1).
    Twisted chain maps: lift to the double cover; the anti-invariant part. Edge e from sheet s:
    d1(e) = (-1)^chi(e) [act(s)] - [s]. A 2-cell path gives sum over edges of sign * (-1)^(chi of edges before) e."""
    E = N*n
    rowsI, colsI, vals = [], [], []
    for c, path in enumerate(cells):
        par = 0
        acc = {}
        for e, sg in path:
            if sg > 0:
                coef = -1 if par else 1
                acc[e] = acc.get(e, 0) + coef
                par ^= (1 if e in chi_edges else 0)
            else:
                par ^= (1 if e in chi_edges else 0)
                coef = -1 if par else 1
                acc[e] = acc.get(e, 0) - coef
        assert par == 0, "chi is not a cocycle on this cell"
        for e, v in acc.items():
            if v: rowsI.append(e); colsI.append(c); vals.append(v % p)
    S = sp.csr_matrix((np.array(vals, dtype=np.int64), (np.array(rowsI), np.array(colsI))), shape=(E, len(cells)))
    rng = np.random.default_rng(seed)
    k = E - N + 60
    P = rng.integers(0, p, size=(len(cells), k), dtype=np.int64)
    M = (S @ P) % p
    r2 = flint.nmod_mat(M.tolist(), p).rank()
    # d1 twisted has rank N when chi nontrivial on the cover (H_0 twisted = 0); compute it anyway
    rows1, cols1, v1 = [], [], []
    for s in range(N):
        for i in range(n):
            e = s*n + i
            rows1 += [act[i][s], s]; cols1 += [e, e]; v1 += [(-1 if e in chi_edges else 1) % p, p-1]
    D1 = sp.csr_matrix((np.array(v1, dtype=np.int64), (np.array(rows1), np.array(cols1))), shape=(N, E))
    D1d = (D1.toarray() % p)
    r1 = flint.nmod_mat(D1d.tolist(), p).rank()
    return E - r1 - r2

if __name__ == "__main__":
    name = sys.argv[1]
    L = {"A3": [(1,0,0),(0,1,0),(0,0,1),(1,-1,0),(0,1,-1),(1,0,-1)], "cells9": CELLS}[name]
    n, R, mult = gamma_rels(L)
    act, N = abelian2_action(n)
    inv_act, cells = complex_data(n, R, act, N)
    basis, free = cocycle_basis_F2(n, act, N, cells)
    print(name, "dim H^1(V^o; F_2) (tree-normalised cocycles):", len(basis), flush=True)
    d = len(basis)
    res = {}
    t0 = time.time()
    for mask in range(1, 1 << d):
        chi = set()
        for k in range(d):
            if (mask >> k) & 1: chi ^= basis[k]
        b = twisted_dim(n, act, N, cells, chi)
        res[mask] = b
        print("chi mask %3d  b1^chi (upper bound, mod 1000003) = %d   [%.0fs]" % (mask, b, time.time()-t0), flush=True)
    print("SUMMARY", name, "nonzero b1^chi:", {m: b for m, b in res.items() if b}, " total b1 of max elem. ab. cover:", sum(res.values()))
