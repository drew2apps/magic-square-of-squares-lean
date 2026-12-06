# Written by an AI model (ms), not read by a person.
# H_1 of finite covers of the presentation complex of Gamma = pi_1^orb(P^2, 1/2 A) (A real arrangement),
# via cellular chains of the covering complex:  dim H_1(cover; F_p) = (#edges - #vertices + 1) - rank_p(d2)
# (cover connected); b_1 over Q bounded above by the value mod a large prime (rank_p <= rank_Q).
# Covers are given by a finite permutation action of the generators on a set of "sheets".
import sys
sys.path.insert(0, __import__('os').path.join(__import__('os').environ.get('MSS_WORKSPACE', '<workspace>'), 'flintenv/lib/python3.13/site-packages'))   # python-flint of the session's venv; not needed when it is installed
import flint, random
from arr_pi1 import presentation, mul, CELLS

def gamma_rels(L, seed=0, extra_nodes=False):
    n, rels, g, mult = presentation(L, seed=seed)
    R = list(rels) + [[k, k] for k in range(1, n+1)]
    if extra_nodes:
        for S, prod in mult.get(3, []): R.append(mul(prod, prod))
    return n, R, mult

def chain_complex(n, R, act, N):
    """act[i] : list of length N, the permutation of sheets for generator i+1 (right action:
    sheet s --x_i--> act[i][s]). Returns (#vertices, #edges, d2 as list of sparse columns {edge: coef})."""
    inv_act = []
    for i in range(n):
        ia = [0]*N
        for s in range(N): ia[act[i][s]] = s
        inv_act.append(ia)
    edge = lambda s, i: s*n + i          # edge from sheet s along generator i (0-based)
    cols = []
    for s0 in range(N):
        for r in R:
            col = {}
            s = s0
            for g in r:
                if g > 0:
                    e = edge(s, g-1); col[e] = col.get(e, 0) + 1; s = act[g-1][s]
                else:
                    t = inv_act[-g-1][s]; e = edge(t, -g-1); col[e] = col.get(e, 0) - 1; s = t
            assert s == s0, "relator does not close in the cover: not a valid action"
            col = {e: c for e, c in col.items() if c}
            if col: cols.append(col)
    return N, N*n, cols

def rank_mod_p(nrows, cols, p, proj=None, seed=0):
    """rank of the nrows x len(cols) sparse matrix mod p, via a random projection of the columns
    to (nrows + 50) columns (rank-preserving with high probability; never increases the rank)."""
    rng = random.Random(seed)
    k = min(len(cols), nrows + 50)
    import numpy as np
    M = np.zeros((nrows, k), dtype=np.int64)
    for col in cols:
        coefs = np.array([rng.randrange(p) for _ in range(k)], dtype=np.int64)
        for e, c in col.items():
            M[e] = (M[e] + (c % p) * coefs) % p
    A = flint.nmod_mat(M.tolist(), p)
    return A.rank()

def h1_dims(n, R, act, N, primes=(2, 3, 5, 7, 1000003)):
    V, E, cols = chain_complex(n, R, act, N)
    out = {}
    for p in primes:
        r = rank_mod_p(E, cols, p)
        out[p] = E - V + 1 - r
    return out

def abelian2_action(n, N_bits=None):
    """action of x_i on F_2^(n-1) (sheets = bitmasks): x_i -> e_i (i < n), x_n -> sum of all."""
    m = n - 1
    acts = []
    for i in range(n):
        v = (1 << i) if i < m else (1 << m) - 1
        acts.append([s ^ v for s in range(1 << m)])
    return acts, 1 << m
