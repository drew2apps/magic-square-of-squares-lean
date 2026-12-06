"""z42: the local test at odd p by exhaustive enumeration over residues (own code, numpy for speed).  Written by an AI
model (z42), not read by a person.  Experiment.

For p = 1 mod 4: labels (v mod 2, chi) coded 0..3 = 2*(v mod 2) + (chi == -1), 4 = undecided; two components per form.
For p = 3 mod 4: labels 0 (v even), 2 (v odd), 5 = not a rational class, 4 = undecided; one observation per form.
Ratio classes: projective representatives of P^1(Z/p^N).  Discs: either every primitive (u, v) mod p^N ("full"), or
(t, 1), t mod p^N, and (1, p t), t mod p^(N-1) ("reduced"), closed under a unit c of Z_p (labels times [c]: chi
flipped when p = 1 mod 4 and chi(c) = -1; nothing when p = 3 mod 4)."""
import sys
import numpy as np
from itertools import product
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import z42_local as Z

def chi_table(p):
    t = np.full(p, 1, dtype=np.int64)          # 1 = non-square (code bit), 0 = square
    for x in range(1, p): t[(x * x) % p] = 0
    return t

def disc_arrays(p, N, full):
    M = p**N
    if full:
        U, V = np.meshgrid(np.arange(M, dtype=np.int64), np.arange(M, dtype=np.int64), indexing='ij')
        U, V = U.ravel(), V.ravel(); keep = (U % p != 0) | (V % p != 0)
        return U[keep], V[keep]
    t1 = np.arange(M, dtype=np.int64); t2 = np.arange(M // p, dtype=np.int64)
    return np.concatenate([t1, np.ones_like(t2)]), np.concatenate([np.ones_like(t1), p * t2])

def codes(p, N, m0, n0, U, V, iota=None, sq=None):
    """Array (discs, observations) of codes."""
    M = p**N; ct = chi_table(p)
    res = [((m0 * V) % M, (n0 * U) % M), ((n0 * V) % M, (-m0 * U) % M),
           (((m0 + n0) * (U - V)) % M, ((m0 - n0) * (U + V)) % M), (((m0 - n0) * (U - V)) % M, ((m0 + n0) * (U + V)) % M)]
    cols = []
    for re, im in res:
        if p % 4 == 1:
            for s in (1, -1):
                c = (re + s * iota * im) % M
                v = np.zeros_like(c); w = c.copy()
                for _ in range(N):
                    z = (w % p == 0) & (w != 0); v += z; w = np.where(z, w // p, w)
                undec = (c == 0) | (v >= N)
                code = 2 * (v % 2) + ct[w % p]
                cols.append(np.where(undec, 4, code))
        else:
            v = np.zeros_like(re); a, b = re.copy(), im.copy()
            for _ in range(N):
                z = (a % p == 0) & (b % p == 0) & ((a != 0) | (b != 0)); v += z
                a = np.where(z, a // p, a); b = np.where(z, b // p, b)
            undec = ((re == 0) & (im == 0)) | (v >= N)
            key = (a % p) * p + (b % p)
            rat = np.isin(key, sq)
            cols.append(np.where(undec, 4, np.where(rat, 2 * (v % 2), 5)))
    return np.stack(cols, axis=1)

def labels(p): return [0, 1, 2, 3] if p % 4 == 1 else [0, 2]

def analyse(p, C, closure):
    """C: unique code rows.  Returns dict target -> 'pass'/'fail'/'?' for all label tuples."""
    nobs = 2 if p % 4 == 1 else 1
    labs = labels(p); out = {}
    # per form j, label l: dead_j_l, full_j
    dead = {}; fullj = {}
    for j in range(4):
        cj = C[:, nobs * j: nobs * (j + 1)]
        fullj[j] = np.all(cj != 4, axis=1)
        for l in labs: dead[(j, l)] = np.any((cj != 4) & (cj != l), axis=1)
    def st(T):
        d = dead[(0, T[0])] | dead[(1, T[1])] | dead[(2, T[2])] | dead[(3, T[3])]
        w = (~d) & fullj[0] & fullj[1] & fullj[2] & fullj[3]
        return 'pass' if w.any() else ('fail' if d.all() else '?')
    for T in product(labs, repeat=4):
        s = st(T)
        if closure and p % 4 == 1:
            s2 = st(tuple(l ^ 1 for l in T))
            s = 'pass' if 'pass' in (s, s2) else ('fail' if (s, s2) == ('fail', 'fail') else '?')
        out[T] = s
    return out

def run(p, N, full, reps=None):
    M = p**N; U, V = disc_arrays(p, N, full)
    iota = Z.sqrt_m1(p, N) if p % 4 == 1 else None
    sq = None
    if p % 4 == 3:
        sq = np.array(sorted({((x * x - y * y) % p) * p + (2 * x * y) % p for x in range(p) for y in range(p) if (x, y) != (0, 0)}))
    reps = reps if reps is not None else Z.proj_reps(p, N)
    res = {}
    for m0, n0 in reps:
        C = np.unique(codes(p, N, m0, n0, U, V, iota, sq), axis=0)
        res[(m0, n0)] = analyse(p, C, closure=not full)
    return res

def lab_of(p, d):
    v = Z.vp(d, p); u = d // p**v
    if p % 4 == 1: return 2 * (v % 2) + (Z.chi(u, p) == -1)
    return 2 * (v % 2)

def classkey(p, k, m0, n0):
    """The class of (m0 : n0) in P^1(Z/p^k)."""
    M = p**k
    if n0 % p: return ('r', m0 * pow(n0, -1, M) % M)
    return ('s', n0 * pow(m0, -1, M) % M)
