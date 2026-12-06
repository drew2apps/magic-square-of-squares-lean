"""Written by an AI model, not read by a person.

classify_lib.py -- the functions of classify.py (vector classes, Step U, supports, relations), importable.
"""
import itertools
from math import gcd
from fractions import Fraction

def norm(v):
    for x in v:
        if x > 0: return tuple(v)
        if x < 0: return tuple(-y for y in v)
    return None

def classes(k):
    out = set()
    for v in itertools.product(*[range(-ki, ki + 1) for ki in k]):
        n = norm(v)
        if n: out.add(n)
    return sorted(out)

def stepU_literal(S, k):
    # S: 4 vectors
    for i in range(3):
        if max(abs(v[i]) for v in S) != k[i]: return False
        for T in itertools.combinations(S, 3):
            m = max(abs(v[i]) for v in T)
            if sum(1 for v in T if abs(v[i]) == m) < 2: return False
    return True

def structural(S, k):
    return all(sum(1 for v in S if abs(v[i]) < k[i]) <= 1 for i in range(3))

def exc(v, k):
    return frozenset(i for i in range(3) if abs(v[i]) < k[i])

def supports(k):
    cl = classes(k)
    by = {}
    for v in cl:
        by.setdefault(exc(v, k), []).append(v)
    verts = by.get(frozenset(), [])
    assert len(verts) == 4
    nonv = [v for v in cl if exc(v, k)]
    out = []
    for j in range(0, 4):
        for N in itertools.combinations(nonv, j):
            es = [exc(v, k) for v in N]
            if any(es[x] & es[y] for x in range(j) for y in range(x + 1, j)): continue
            for V in itertools.combinations(verts, 4 - j):
                out.append(tuple(sorted(V + N)))
    return out

def box_syms(k):
    perms = [p for p in itertools.permutations(range(3)) if all(k[p[i]] == k[i] for i in range(3))]
    return [(p, s) for p in perms for s in itertools.product([1, -1], repeat=3)]

def act(g, v):
    p, s = g
    return norm(tuple(s[i] * v[p[i]] for i in range(3)))

def rank_and_relation(S):
    # rank of 4 vectors in Z^3; if 3, primitive integer relation n with n.S = 0
    M = [[Fraction(x) for x in v] for v in S]          # 4 x 3
    # solve sum n_x v_x = 0: nullspace of the 3 x 4 transpose
    A = [[M[r][c] for r in range(4)] for c in range(3)]
    piv = []; r = 0
    for c in range(4):
        pr = next((i for i in range(r, 3) if A[i][c] != 0), None)
        if pr is None: continue
        A[r], A[pr] = A[pr], A[r]
        A[r] = [x / A[r][c] for x in A[r]]
        for i in range(3):
            if i != r and A[i][c] != 0:
                A[i] = [x - A[i][c] * y for x, y in zip(A[i], A[r])]
        piv.append(c); r += 1
        if r == 3: break
    rk = len(piv)
    if rk != 3: return rk, None
    free = [c for c in range(4) if c not in piv][0]
    n = [Fraction(0)] * 4; n[free] = Fraction(1)
    for i, c in enumerate(piv): n[c] = -A[i][free]
    den = 1
    for x in n: den = den * x.denominator // gcd(den, x.denominator)
    n = [int(x * den) for x in n]
    g = 0
    for x in n: g = gcd(g, abs(x))
    n = [x // g for x in n]
    return 3, tuple(n)

def pm_relation(S):
    for e in itertools.product([1, -1], repeat=3):
        if all(S[0][i] + e[0] * S[1][i] + e[1] * S[2][i] + e[2] * S[3][i] == 0 for i in range(3)): return True
    return False

def triple_relation(T):
    """primitive relation among three vectors of rank 2, as a sorted tuple of absolute values; None if rank 3"""
    a, b, c = T
    cr = lambda u, v: (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    det = sum(x * y for x, y in zip(a, cr(b, c)))
    if det != 0: return None
    for n in itertools.product(range(-6, 7), repeat=3):
        if n == (0, 0, 0) or gcd(gcd(abs(n[0]), abs(n[1])), abs(n[2])) != 1: continue
        if all(n[0] * a[i] + n[1] * b[i] + n[2] * c[i] == 0 for i in range(3)):
            return tuple(sorted(abs(x) for x in n))
    return 'big'

def excluded_PQ(S):
    if pm_relation(S): return True
    return any(triple_relation(T) in ((1, 1, 1), (1, 1, 2)) for T in itertools.combinations(S, 3))

def shape(S, k):
    names = {0: 'V', 1: 'E', 2: 'F', 3: 'I'}
    return ''.join(sorted(names[len(exc(v, k))] for v in S))

