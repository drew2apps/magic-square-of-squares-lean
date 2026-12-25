# Written with Claude (an AI model) for this project: program of the separate AI review REV_SQ, copied unedited below this line
# except machine paths (now <workspace>/); it ran in the review's own folder, beside files that are not in the repository.
# REV_SQ end-to-end test, free of Lemma I's formula.  For a matrix K, primes (p1,p2,p3) and conjugate choices, the
# integers n_a = Im(alpha_a^2), alpha_a = prod pi_i^(1+K[i][a]) conj(pi_i)^(1-K[i][a]) are computed modulo p_j^l and the
# TRUE relations  n1 + n2 - n3 == 0,  n1 - n2 - n4 == 0  are tested modulo p_j^l for every row j with a zero in the
# relation.  This is a necessary condition for a solution, with no binomial in sight.  Its solution set (ordered triples
# x conjugate choices) is compared, orbit by orbit, with the solution set of the binomials of Lemma I (rq_core).
import sys, json, itertools, collections
import numpy as np
sys.path.insert(0, "<workspace>/rev_sq")
from rq_core import *
PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 700
P = primes1mod4(5, PMAX); n = len(P); gp = [gauss_prime(p) for p in P]
print("primes = 1 mod 4 below", PMAX, ":", n)
def sqrtm1(p, l):
    q = p ** l
    for a in range(2, p):
        r = pow(a, (p - 1) // 4, p)
        if (r * r) % p == p - 1: break
    while (r * r + 1) % q: r = (r - (r * r + 1) * pow(2 * r, -1, q)) % q
    return r
Q = {l: np.array([p ** l for p in P], dtype=np.int64) for l in (1, 2)}
# ---- integer side: G[l][e] = (re, im), arrays [modulus index, prime index]: pi^(1+e) conj(pi)^(1-e) modulo p_mod^l
G = {}
for l in (1, 2):
    G[l] = {}
    for e in (-1, 0, 1):
        re = np.zeros((n, n), dtype=np.int64); im = np.zeros((n, n), dtype=np.int64)
        for i in range(n):
            a = gmul(gpow(gp[i], 1 + e), gpow(gconj(gp[i]), 1 - e))
            re[:, i] = a[0] % Q[l]; im[:, i] = a[1] % Q[l]
        G[l][e] = (re, im)
def place(arr, j, i):
    """arr[modulus index, prime index] -> 3D array over (x0, x1, x2) where the modulus is the prime of row j and the
       prime is that of row i."""
    if i == j:
        d = np.diagonal(arr).copy(); sh = [1, 1, 1]; sh[j] = n; return d.reshape(sh)
    sh = [1, 1, 1]; sh[j] = n; sh[i] = n
    return (arr if j < i else arr.T).reshape(sh)
def n_mod(K, a, j, l, c):
    """n_a modulo p_j^l as a 3D array; c = conjugate choices (flip the sign of the exponents of that row)."""
    q = Q[l]; shq = [1, 1, 1]; shq[j] = n; q3 = q.reshape(shq)
    re = np.ones((1, 1, 1), dtype=np.int64); im = np.zeros((1, 1, 1), dtype=np.int64)
    for i in range(3):
        e = K[i][a] * (-1 if c[i] else 1)
        gr, gi = G[l][e]; r2 = place(gr, j, i); i2 = place(gi, j, i)
        re, im = (re * r2 - im * i2) % q3, (re * i2 + im * r2) % q3
    return (2 * re * im) % q3, q3
idx = np.arange(n)
DIST = ((idx[:, None, None] != idx[None, :, None]) & (idx[:, None, None] != idx[None, None, :]) & (idx[None, :, None] != idx[None, None, :]))
CONJ = [(0, c1, c2) for c1 in (0, 1) for c2 in (0, 1)]
def integer_solutions(K, l):
    out = []
    for c in CONJ:
        acc = DIST.copy(); used = False
        for j in range(3):
            for cols, lam in (E1, E2):
                if not any(K[j][a] == 0 for a in cols): continue
                used = True; tot = 0
                for a, la in zip(cols, lam):
                    v, q3 = n_mod(K, a, j, l, c); tot = tot + la * v
                acc &= (tot % q3 == 0)
        out.append(acc if used else None)
    return out
# ---- binomial side
U = {}
for l in (1, 2):
    u = np.ones((n, n), dtype=np.int64); ui = np.ones((n, n), dtype=np.int64)
    for j in range(n):
        r = sqrtm1(P[j], l); qq = P[j] ** l
        for i in range(n):
            if i == j: continue
            x, y = gp[i]; w = (x + r * y) * pow(x - r * y, -1, qq) % qq
            u[j, i] = w * w % qq; ui[j, i] = pow(u[j, i].item(), -1, qq)
    U[l] = {0: np.ones((n, n), dtype=np.int64), 1: u, -1: ui}
def Upow(l, e):
    if e not in U[l]:
        b = U[l][1 if e > 0 else -1]; r = b.copy()
        for _ in range(abs(e) - 1): r = r * b % Q[l][:, None]
        U[l][e] = r
    return U[l][e]
def cond(l, j, m, s):
    T1 = Upow(l, m[0]); T2 = Upow(l, m[1]); q = Q[l]
    if j == 0:   v = (T1[:, :, None] * T2[:, None, :]) % q[:, None, None]; tgt = (s % q)[:, None, None]
    elif j == 1: v = (T1.T[:, :, None] * T2[None, :, :]) % q[None, :, None]; tgt = (s % q)[None, :, None]
    else:        v = (T1.T[:, None, :] * T2.T[None, :, :]) % q[None, None, :]; tgt = (s % q)[None, None, :]
    return v == tgt
def binomial_solutions(K, l):
    out = []
    for c in CONJ:
        acc = DIST.copy(); used = False
        for j in range(3):
            b, contra = row_binomials(K, j); others = [i for i in range(3) if i != j]
            if contra: acc &= False; used = True
            for (m, s) in b:
                used = True
                acc &= cond(l, j, tuple(-x if c[i] else x for i, x in zip(others, m)), s)
        out.append(acc if used else None)
    return out
orbs = load_orbits(); res = {tuple(map(tuple, r["K"])): r for r in json.load(open("<workspace>/rev_sq/rq_propQ_R3.json"))}
st = collections.Counter()
for o in orbs:
    K = o["K"]
    for l, name in ((1, "Z"), (2, "Zp")):
        A = integer_solutions(K, l); B = binomial_solutions(K, l)
        same = all((a is None and b is None) or (a is not None and b is not None and np.array_equal(a, b)) for a, b in zip(A, B))
        cnt = sum(int(a.sum()) for a in A if a is not None)
        st[("orbits compared", l)] += 1; st[("identical solution sets", l)] += same
        st[("solutions in total", l)] += cnt
        closed = res[K][name].startswith("closed")
        if o["open"]:
            st[("OPEN-154", name, "closed by size" if closed else "not closed", "integer solutions exist" if cnt else "none")] += 1
            if closed and cnt: print("!!! closed orbit with an integer solution of the true congruences", K, l)
        if not same: print("!!! solution sets differ", K, l)
for k in sorted(st, key=str): print(k, st[k])
