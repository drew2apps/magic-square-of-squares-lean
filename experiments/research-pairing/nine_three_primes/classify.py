"""Written by an AI model, not read by a person.

classify.py -- Step U with three primes: the supports of a 3x3 magic square of nine distinct squares whose centre
root is p1^k1 p2^k2 p3^k3.

A deviation has a vector v = (a1, a2, a3), |ai| <= ki, v != 0, taken up to sign.  Step U (NINE_THREE_PRIMES.md
section 2): for each prime i and each of the four triples of {a, b, c, d}, the largest |ai| in the triple is attained
at least twice; primitivity: the largest |ai| over the four vectors is ki.

What the script does, for every exponent vector k1 <= k2 <= k3 <= KMAX (default 3):
 (1) for max(k) <= 2: brute force over all 4-subsets of vector classes, test Step U literally (all four triples, all
     three primes) plus primitivity plus distinctness, and compare with the structural description
     "in each coordinate at most one of the four vectors has |ai| < ki";
 (2) enumerate the supports from the structural description, count them, count the orbits under the box symmetries
     (sign of each coordinate, permutations of the primes that preserve k), the coarse shapes (how many of the four
     vectors are vertices / edge points / face points / interior points of the box), the orbits of
     (support, assignment of the roles a, b, c, d) under box symmetries times the role symmetries
     {id, (a b), (c d), (a b)(c d)}, the rank of the four vectors, the primitive relation n (when the rank is 3),
     and how many supports satisfy a relation  +-va +-vb +-vc +-vd = 0  (excluded by Theorem P).

Run from the repository root:  python3 -I experiments/research-pairing/nine_three_primes/classify.py [KMAX]
"""
import sys, itertools
from math import gcd
from fractions import Fraction

KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 3
ok = True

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

KLEIN = [(0, 1, 2, 3), (1, 0, 2, 3), (0, 1, 3, 2), (1, 0, 3, 2)]

print("# classify.py KMAX = %d" % KMAX)
print("(1) literal Step U versus the structural description, all 4-subsets of classes, max(k) <= 2")
for k in [(1, 1, 1), (1, 1, 2), (1, 2, 2), (2, 2, 2)]:
    cl = classes(k); nsub = 0; nlit = 0; bad = 0
    for S in itertools.combinations(cl, 4):
        nsub += 1
        a = stepU_literal(S, k); b = structural(S, k)
        nlit += a
        if a != b: bad += 1
    ns = len(supports(k))
    print("k=%s classes=%d subsets=%d pass_literal=%d disagreements=%d structural_enumeration=%d"
          % (k, len(cl), nsub, nlit, bad, ns))
    if bad or ns != nlit: ok = False

print("(2) supports from the structural description")
allshapes = set()
for k in itertools.combinations_with_replacement(range(1, KMAX + 1), 3):
    sup = supports(k)
    G = box_syms(k)
    seen = set(); orbits = []
    for S in sup:
        if S in seen: continue
        orb = set(tuple(sorted(act(g, v) for v in S)) for g in G)
        for T in orb: assert len(set(T)) == 4
        seen |= orb; orbits.append(S)
    shp = {}
    for S in sup: shp[shape(S, k)] = shp.get(shape(S, k), 0) + 1
    shp_orb = {}
    for S in orbits: shp_orb[shape(S, k)] = shp_orb.get(shape(S, k), 0) + 1
    allshapes |= set(shp)
    rk = {}; npm = 0; npm_orb = 0; nvecs = set()
    for S in sup:
        r, n = rank_and_relation(S)
        rk[r] = rk.get(r, 0) + 1
        if pm_relation(S): npm += 1
        if n: nvecs.add(tuple(sorted(abs(x) for x in n)))
    for S in orbits:
        if pm_relation(S): npm_orb += 1
    # role-assigned orbits
    seenr = set(); nrole = 0; nrole_open = 0
    for S in orbits:
        for P in itertools.permutations(S):
            if P in seenr: continue
            orb = set()
            for g in G:
                Q = tuple(act(g, v) for v in P)
                for kl in KLEIN: orb.add(tuple(Q[i] for i in kl))
            # only keep those whose underlying set is in the orbit of S (always true)
            seenr |= orb; nrole += 1
            if not pm_relation(S): nrole_open += 1
    print("k=%s supports=%d orbits=%d  shapes(all)=%s  shapes(orbits)=%s" % (k, len(sup), len(orbits),
          dict(sorted(shp.items())), dict(sorted(shp_orb.items()))))
    print("    rank=%s  with_pm1_relation: supports=%d orbits=%d  role_assigned_orbits=%d (not excluded by Theorem P: %d)"
          "  distinct |n| multisets=%d max|n|=%d" % (dict(sorted(rk.items())), npm, npm_orb, nrole, nrole_open,
          len(nvecs), max(max(x) for x in nvecs) if nvecs else 0))
    nPQ = sum(1 for S in sup if excluded_PQ(S)); nPQo = sum(1 for S in orbits if excluded_PQ(S))
    nplanar = sum(1 for S in sup if any(triple_relation(T) is not None for T in itertools.combinations(S, 3)))
    print("    excluded by Theorem P or Theorem Q: supports=%d orbits=%d; open: supports=%d orbits=%d;"
          " supports with some dependent triple: %d" % (nPQ, nPQo, len(sup) - nPQ, len(orbits) - nPQo, nplanar))
    if k == (1, 1, 1):
        print("    orbit representatives for k=(1,1,1):")
        for S in orbits:
            r, n = rank_and_relation(S)
            print("      %s shape=%s rank=%d n=%s pm1=%s" % (S, shape(S, k), r, n, pm_relation(S)))
print("coarse shapes that occur:", sorted(allshapes))
expected = ['EEEV', 'EEVV', 'EFVV', 'EVVV', 'FVVV', 'IVVV', 'VVVV']
if sorted(allshapes) != expected and KMAX >= 2: ok = False
print("# matches" if ok else "# DIFFERS")
