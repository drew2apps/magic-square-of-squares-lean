#!/usr/bin/env python3
# Written with Claude (an AI model) for this project.
#
# One checker for THREE_PRIMES_SQUAREFREE.md (tier D).  Python standard library only, exact integer and rational
# arithmetic, no network.  Run from the repository root:
#
#     python3 -I experiments/centre_primes/nine_three_primes_squarefree/check_all.py            (prints the summary)
#     python3 -I experiments/centre_primes/nine_three_primes_squarefree/check_all.py --write    (also writes check_all.txt)
#     ... check_all.py --plant cert2|cert3|cert4|link     (one planted fault; the run must end "REFUSED", exit code 1)
#     ... check_all.py --pari                             (recompute the ranks with cypari2 and compare with the transcript)
#
# Part (i)   enumerates the pattern matrices from their definition and recovers 356 orbits of rank 3 in 39 classes;
# Part (ii)  checks that the four link sets are disjoint and cover the 356 orbits;
# Part (iii) verifies every certificate of links 2, 3 and 4 from K alone;
# Part (iv)  checks the exact identities of link 1 and reads the ranks from data/ranks_transcript.txt;
# Part (v)   planted faults (must be refused) and positive controls (must not be excluded).
# The logic of part (iii) for link 4 follows the authors' standalone checker (last26), re-written; nothing is imported
# from the reviewers' programs.
import itertools, json, math, os, sys
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")


class Refused(Exception):
    pass


def need(cond, what):
    if not cond:
        raise Refused(what)


def load(name):
    with open(os.path.join(DATA, name)) as f:
        return json.load(f)


# --------------------------------------------------------------------------------------------------------------
# Part (i): enumeration.  A row is a vector in {-1,0,1}^4 whose maximum absolute value is attained at least three
# times (row lemma; for entries in {-1,0,1}: at most one zero).  K = three rows; columns non-zero and pairwise
# different up to sign.  Symmetries: sign of a row, permutation of rows, s: (k1,k2,k3,k4) -> (k2,k1,k3,-k4),
# t: (k1,k2,k3,k4) -> (k1,-k2,k4,k3).

def row_ok(r):
    a = sorted(abs(x) for x in r)
    return a[3] > 0 and a[1] == a[3]


def cols_ok(K):
    cols = [tuple(K[j][a] for j in range(3)) for a in range(4)]
    if any(not any(c) for c in cols):
        return False
    for a in range(4):
        for b in range(a + 1, 4):
            if cols[a] == cols[b] or cols[a] == tuple(-x for x in cols[b]):
                return False
    return True


def moves(K):
    out = [tuple((r[1], r[0], r[2], -r[3]) for r in K), tuple((r[0], -r[1], r[3], r[2]) for r in K)]
    for j in range(3):
        out.append(tuple(tuple(-x for x in r) if i == j else r for i, r in enumerate(K)))
    out.append((K[1], K[0], K[2]))
    out.append((K[0], K[2], K[1]))
    return out


def orbit(K):
    K = tuple(tuple(r) for r in K)
    seen = {K}
    st = [K]
    while st:
        X = st.pop()
        for Y in moves(X):
            if Y not in seen:
                seen.add(Y)
                st.append(Y)
    return seen


def det3(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


def relation(K):
    """primitive integer vector mu with sum_a mu_a * column_a = 0 (cofactors), or None if rank < 3."""
    v = []
    for a in range(4):
        cols = [c for c in range(4) if c != a]
        v.append((-1) ** a * det3([[K[i][c] for c in cols] for i in range(3)]))
    g = 0
    for x in v:
        g = math.gcd(g, abs(x))
    if g == 0:
        return None
    return tuple(x // g for x in v)


def rank2_factor(K):
    """for a rank-2 K: integer B (3x2) and C (2x4, entries in {-1,0,1}) with K = B C, or None.  Then
    Z_a = v1^C[0][a] v2^C[1][a] with v_k = prod_j u_j^B[j][k], points of the circle: a two-block system."""
    for flat in itertools.product((-1, 0, 1), repeat=8):
        C = (flat[:4], flat[4:])
        for a, b in itertools.combinations(range(4), 2):
            dt = C[0][a] * C[1][b] - C[0][b] * C[1][a]
            if dt == 0:
                continue
            B = []
            ok = True
            for j in range(3):
                # solve (B0, B1) . (C[.][a], C[.][b]) = (K[j][a], K[j][b])
                x = Fr(K[j][a] * C[1][b] - K[j][b] * C[1][a], dt)
                y = Fr(C[0][a] * K[j][b] - C[0][b] * K[j][a], dt)
                if x.denominator != 1 or y.denominator != 1:
                    ok = False
                    break
                B.append((int(x), int(y)))
            if ok and all(B[j][0] * C[0][c] + B[j][1] * C[1][c] == K[j][c] for j in range(3) for c in range(4)):
                return B, C
            break
    return None


def class_of(mu):
    """class of the relation Z^mu = c: orbit of (mu, c) under the symmetries of the surface
    {Im Z3 = Im Z1 + Im Z2, Im Z4 = Im Z1 - Im Z2}: s, t, global inversion, and Z_a -> -1/Z_a (which multiplies c by
    (-1)^mu_a).  K lies on (mu_K, +1).  Representative: non-negative entries, smallest; coset 0 if both signs occur."""
    def par(x):
        return -1 if x % 2 else 1
    seen = {(mu, 1)}
    st = [(mu, 1)]
    while st:
        m, c = st.pop()
        nb = [((m[1], m[0], m[2], -m[3]), c), ((m[0], -m[1], m[3], m[2]), c), (tuple(-x for x in m), c)]
        for a in range(4):
            mm = list(m)
            mm[a] = -mm[a]
            nb.append((tuple(mm), c * par(m[a])))
        for y in nb:
            if y not in seen:
                seen.add(y)
                st.append(y)
    cands = [(m, c) for (m, c) in seen if all(x >= 0 for x in m)]
    rep = min(cands)[0]
    cs = {c for (m, c) in cands if m == rep}
    return (rep, cs.pop() if len(cs) == 1 else 0)


def part_i():
    rows = [r for r in itertools.product((-1, 0, 1), repeat=4) if row_ok(r)]
    mats = [K for K in itertools.product(rows, repeat=3) if cols_ok(K)]
    seen = set()
    reps = []
    for K in mats:
        if K in seen:
            continue
        o = orbit(K)
        seen |= o
        reps.append(min(o))
    rank3 = [K for K in reps if relation(K) is not None]
    r2 = [K for K in reps if relation(K) is None]
    r2_ok = 0
    for K in r2:
        f = rank2_factor(K)
        if f is not None:
            C = f[1]
            cols = {max((C[0][a], C[1][a]), (-C[0][a], -C[1][a])) for a in range(4)}
            r2_ok += len(cols) == 4
    classes = {}
    for K in rank3:
        classes.setdefault(class_of(relation(K)), []).append(K)
    # supports in the sense of experiments/centre_primes/nine_three_primes: unordered sets of four column vectors
    # taken up to sign
    supports = set()
    for K in mats:
        cols = []
        for a in range(4):
            c = tuple(K[j][a] for j in range(3))
            cols.append(max(c, tuple(-x for x in c)))
        supports.add(tuple(sorted(cols)))
    sup_rank2 = 0
    for s in supports:
        K = tuple(tuple(s[a][j] for a in range(4)) for j in range(3))
        if relation(K) is None:
            sup_rank2 += 1
    return dict(rows=len(rows), matrices=len(mats), orbits=len(reps), rank3=rank3, rank2=len(reps) - len(rank3),
                classes=classes, supports=len(supports), supports_rank2=sup_rank2, rank2_ok=r2_ok)


# --------------------------------------------------------------------------------------------------------------
# Part (iii), link 2 (Proposition Q).  Lemma I: if row j has its zero in column c, then for each relation
# (columns; lambda) = ((1,2,3); (1,1,-1)) or ((1,2,4); (1,-1,-1)) containing c, with a, b its other columns,
# eps = K[j][.], m_i = -eps_a K[i][a] + eps_b K[i][b] (i != j), s = -(lambda_a eps_a)(lambda_b eps_b):
#     prod_{i != j} u_i^{m_i} = s  modulo pi_j^2.
# Lemma Z / Z' (level l = 1 / 2), L = log p:
#     s = +1, some m_i odd:  l L_j <  sum |m_i|/2 L_i
#     s = +1, all m_i even:  l L_j <= (1/2) log 2 + sum |m_i|/4 L_i
#     s = -1:                l L_j <= (1/2) log 2 + sum |m_i|/2 L_i

RELS = (((0, 1, 2), (1, 1, -1)), ((0, 1, 3), (1, -1, -1)))


def binomials(K, j):
    """base binomials of row j (0-based): list of (m as dict row->exp over the other rows, s)."""
    oth = [i for i in range(3) if i != j]
    zeros = [a for a in range(4) if K[j][a] == 0]
    out = []
    if not zeros:
        return out
    c = zeros[0]
    for cols, lam in RELS:
        if c not in cols:
            continue
        (a, la), (b, lb) = [(x, l) for x, l in zip(cols, lam) if x != c]
        ea, eb = K[j][a], K[j][b]
        m = {i: -ea * K[i][a] + eb * K[i][b] for i in oth}
        s = -(la * ea) * (lb * eb)
        out.append((m, s))
    return out


def in_lattice(base, m, s, box=8):
    """is (m, s) an integer combination of the base binomials (exponents add, signs multiply)?"""
    if not base:
        return False
    keys = sorted(m)
    rng = range(-box, box + 1)
    for coef in itertools.product(rng, repeat=len(base)):
        if all(sum(k * b[0][i] for k, b in zip(coef, base)) == m[i] for i in keys):
            sg = 1
            for k, b in zip(coef, base):
                if k % 2:
                    sg *= b[1]
            if sg == s:
                return True
    return False


def ineq_Z(j, m, s, level):
    """returns (coefficient vector c over rows 0..2, constant a2, a3) meaning sum c_i L_i <= a2 log 2 + a3 log 3."""
    c = [Fr(0)] * 3
    c[j] = Fr(level)
    if s == 1 and any(v % 2 for v in m.values()):
        for i, v in m.items():
            c[i] -= Fr(abs(v), 2)
        return c, Fr(0), Fr(0)
    if s == 1:
        for i, v in m.items():
            c[i] -= Fr(abs(v), 4)
        return c, Fr(1, 2), Fr(0)
    for i, v in m.items():
        c[i] -= Fr(abs(v), 2)
    return c, Fr(1, 2), Fr(0)


def farkas(ineqs, weights):
    """sum_k y_k (c_k . L) <= sum y_k (a2_k log2 + a3_k log3) and L_i >= log 5: contradiction iff w = sum y_k c_k >= 0
    and 5^(sum w) > 2^A2 3^A3.  Exact: compare integers after clearing denominators."""
    need(all(y >= 0 for y in weights), "negative weight")
    w = [sum(y * c[i] for y, (c, _, _) in zip(weights, ineqs)) for i in range(3)]
    need(all(x >= 0 for x in w), "combination has a negative coefficient")
    W = sum(w)
    A2 = sum(y * a2 for y, (_, a2, _) in zip(weights, ineqs))
    A3 = sum(y * a3 for y, (_, _, a3) in zip(weights, ineqs))
    D = 1
    for x in (W, A2, A3):
        D = D * x.denominator // math.gcd(D, x.denominator)
    need(W > 0 and 5 ** int(W * D) > 2 ** int(A2 * D) * 3 ** int(A3 * D), "no contradiction")
    return True


def check_link2(cert):
    K = cert["K"]
    level = cert["level"]
    need(level in (1, 2) and cert["lemma"].startswith("Z' " if level == 2 else "Z "), "lemma/level")
    ineqs = []
    ws = []
    for e in cert["chain"]:
        j = e["row"] - 1
        m = {int(k[1:]) - 1: v for k, v in e["exponents"].items()}
        need(set(m) == {i for i in range(3) if i != j} and any(m.values()), "exponents")
        need(in_lattice(binomials(K, j), m, e["sign"]), "binomial not implied by row %d of K" % (j + 1))
        ineqs.append(ineq_Z(j, m, e["sign"], level))
        ws.append(Fr(e["weight"]))
    return farkas(ineqs, ws)


# Part (iii), link 3 (the half relation).  If row j has its zero in an edge column c (3 or 4), d the other edge
# column, then prod_{i != j} u_i^{m'_i} = t/2 modulo pi_j^2, m'_i = -eps_1 K[i][1] + eps_d K[i][d], t = eps_1 eps_d;
# with the binomial (b, s_b) of the row and any integer k, m'' = m' + k b, and p_j < 3 prod p_i^{|m''_i|}:
#     2 L_j - 2 sum |m''_i| L_i <= 2 log 3.

def half(K, j):
    zeros = [a for a in range(4) if K[j][a] == 0]
    if not zeros or zeros[0] not in (2, 3):
        return None
    c = zeros[0]
    d = 5 - c
    e1, ed = K[j][0], K[j][d]
    return {i: -e1 * K[i][0] + ed * K[i][d] for i in range(3) if i != j}, e1 * ed


def check_link3(cert):
    K = cert["K"]
    ineqs = []
    ws = []
    for (kind, row, ex, sg), w in cert["certificate"]:
        j = row - 1
        oth = [i for i in range(3) if i != j]
        m = dict(zip(oth, ex))
        need(any(m.values()), "zero exponent vector")
        if kind == "binomial":
            need(in_lattice(binomials(K, j), m, sg), "binomial not implied by row %d" % row)
            ineqs.append(ineq_Z(j, m, sg, 2))
        else:
            need(kind == "half", "kind")
            h = half(K, j)
            need(h is not None, "half relation needs an edge zero")
            (mp, t), base = h, binomials(K, j)
            need(len(base) == 1, "edge zero has one binomial")
            (b, sb) = base[0]
            ok = False
            for k in range(-8, 9):
                mm = {i: mp[i] + k * b[i] for i in oth}
                tt = t * (sb ** (k % 2))
                if (mm == m and tt == sg) or ({i: -v for i, v in mm.items()} == m and tt == sg):
                    ok = True
            need(ok, "half relation not implied by row %d" % row)
            c = [Fr(0)] * 3
            c[j] = Fr(2)
            for i in oth:
                c[i] -= 2 * abs(m[i])
            ineqs.append((c, Fr(0), Fr(2)))
        ws.append(Fr(w))
    return farkas(ineqs, ws)


# Part (iii), link 4 (Lemmas R, E, V, B, C, S).  At row j (blocks of the other rows: X, Y),
#   F_r(X, Y) = sum over columns a of relation r with eps_a = K[j][a] != 0 of (-lambda_a eps_a) (X^K[i1][a] Y^K[i2][a])^(-eps_a)
# vanishes modulo pi_j^4 (no zero of r in row j) or pi_j^2 (one zero).  An identity X^a Y^b g = A F1 + B F2 gives a
# one-variable g with g(u_i) = 0 modulo pi_j^e; then p_j^(e/2) <= S p_i^d (Lemma V), or the sharper forms of Lemma B
# for g = X^2 - 1, X^2 + 1 at level 2.  Two such inequalities in opposite directions give a finite list (Lemma C).

def padd(P, Q, c=1):
    R = dict(P)
    for m, v in Q.items():
        R[m] = R.get(m, 0) + c * v
        if R[m] == 0:
            del R[m]
    return R


def pmul(P, Q):
    R = {}
    for (a, b), v in P.items():
        for (c, d), w in Q.items():
            R[(a + c, b + d)] = R.get((a + c, b + d), 0) + v * w
    return {m: v for m, v in R.items() if v != 0}


def from_list(L):
    return {(a, b): c for a, b, c in L}


def normalise(P):
    mx = min(m[0] for m in P)
    my = min(m[1] for m in P)
    return {(m[0] - mx, m[1] - my): v for m, v in P.items()}


def row_relations(K, j):
    oth = [i for i in range(3) if i != j]
    out = []
    for cols, lam in RELS:
        P = {}
        zeros = 0
        for a, l in zip(cols, lam):
            eps = K[j][a]
            if eps == 0:
                zeros += 1
                continue
            m = (-eps * K[oth[0]][a], -eps * K[oth[1]][a])
            P[m] = P.get(m, 0) - l * eps
        P = {m: v for m, v in P.items() if v != 0}
        need(zeros <= 1 and len(P) >= 2, "row relation")
        out.append((normalise(P), 4 if zeros == 0 else 2))
    return out, oth


def check_relation(K, R):
    j = R["row_bounded"] - 1
    i = R["row_bounding"] - 1
    (rels, oth) = row_relations(K, j)
    (F1, e1), (F2, e2) = rels
    need(F1 == from_list(R["F1"]) and F2 == from_list(R["F2"]), "F1, F2 differ from K")
    need(R["level"] == min(e1, e2), "level")
    need(R["X_is_block_of_row"] == oth[0] + 1 and R["Y_is_block_of_row"] == oth[1] + 1, "blocks")
    need((R["variable"] == "X") == (i == oth[0]), "variable")
    co = R["g_coeffs_descending"]
    d = len(co) - 1
    g = {((d - k, 0) if R["variable"] == "X" else (0, d - k)): c for k, c in enumerate(co) if c != 0}
    I = R["identity"]
    need(I["D"] == 1 and I["a"] >= 0 and I["b"] >= 0, "identity shape")
    lhs = pmul({(I["a"], I["b"]): 1}, g)
    rhs = padd(pmul(from_list(I["A"]), F1), pmul(from_list(I["B"]), F2))
    need(lhs == rhs, "identity X^a Y^b g = A F1 + B F2 fails")
    need(co[0] != 0 and co[-1] != 0 and (abs(co[0]) < 25 or abs(co[-1]) < 25), "non-vanishing criterion")
    return co, d, R["level"]


def inequality_from(co, d, e):
    if e == 2 and co == [1, 0, -1]:
        return (4, 1, 2)
    if e == 2 and co == [1, 0, 1]:
        return (4, 2, 2)
    need(e % 2 == 0, "level")
    return (e // 2, d, sum(abs(c) for c in co))


def primes_1mod4(N):
    return [n for n in range(5, N + 1, 4) if all(n % q for q in range(3, math.isqrt(n) + 1, 2))]


def iroot(n, k):
    x = math.isqrt(n) if k == 2 else int(round(n ** (1.0 / k)))
    while x ** k > n:
        x -= 1
    while (x + 1) ** k <= n:
        x += 1
    return x


def gmul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def gpow(x, n):
    r = (1, 0)
    for _ in range(n):
        r = gmul(r, x)
    return r


def conj(x):
    return (x[0], -x[1])


def divides_pow(pi, e, z):
    t = gmul(z, gpow(conj(pi), e))
    n = (pi[0] ** 2 + pi[1] ** 2) ** e
    return t[0] % n == 0 and t[1] % n == 0


def two_squares(p):
    for a in range(1, math.isqrt(p) + 1):
        b = math.isqrt(p - a * a)
        if a * a + b * b == p:
            return (a, b)


def Ghom(co, pi):
    """c^(2d) g(u) for u = (pi/c)^2: sum_k co_k pi^(2(d-k)) c^(2k)  (co in descending order)."""
    d = len(co) - 1
    a = gmul(pi, pi)
    b = gmul(conj(pi), conj(pi))
    r = (0, 0)
    for k, c in enumerate(co):
        t = gmul(gpow(a, d - k), gpow(b, k))
        r = (r[0] + c * t[0], r[1] + c * t[1])
    return r


def check_link4(c):
    K = [list(r) for r in c["K"]]
    if c["type"] == "cycle":
        r1, r2 = c["relation_1"], c["relation_2"]
        need(r1["row_bounded"] == r2["row_bounding"] and r1["row_bounding"] == r2["row_bounded"], "cycle rows")
        q1 = inequality_from(*check_relation(K, r1))
        q2 = inequality_from(*check_relation(K, r2))
        (a, b, C1), (cc, d, C2) = q1, q2
        # the numbers the certificate states are compared with the recomputed ones (they are never used as input)
        for R, q in ((r1, q1), (r2, q2)):
            need((R["inequality"]["a"], R["inequality"]["b"], R["inequality"]["C"]) == q, "stated inequality")
        need(a * cc - b * d > 0, "no contraction")
        N = iroot(C1 ** cc * C2 ** b, a * cc - b * d)
        need(c["bound_p_j"] == N, "stated bound")
        npairs = 0
        for p in primes_1mod4(N):
            for q in primes_1mod4(iroot(C2 * p ** d, cc)):
                npairs += (q != p)
                need(q == p or p ** a > C1 * q ** b, "a pair of primes satisfies both inequalities")
        need(c["pairs_of_primes_passing_inequality_2"] == npairs and c["pairs_passing_both"] == 0, "stated pair counts")
        return "cycle"
    need(c["type"] == "substitution", "type")
    rA, rB = c["relation_A"], c["relation_B"]
    al, be = c["alpha"], c["beta"]
    coA, dA, eA = check_relation(K, rA)
    coB, dB, eB = check_relation(K, rB)
    need(coA == [1, 0, 1] and eA == 2 and coB == [al, 0, be] and eB == 2 and sorted((abs(al), abs(be))) == [1, 2],
         "substitution shape")
    need(rA["row_bounded"] == rB["row_bounding"] and rA["row_bounding"] == rB["row_bounded"], "substitution rows")
    bound = 2 * (al * al + be * be) * (abs(al) + abs(be)) ** 2
    tested = 0
    for pj in primes_1mod4(bound):
        gj = two_squares(pj)
        for pi_ in primes_1mod4((abs(al) + abs(be)) * pj * pj):
            if pi_ == pj:
                continue
            gi = two_squares(pi_)
            for x in (gj, conj(gj)):
                for y in (gi, conj(gi)):
                    tested += 1
                    need(not (divides_pow(x, 2, Ghom([1, 0, 1], y)) and divides_pow(y, 2, Ghom([al, 0, be], x))),
                         "a pair passes (A) and (B)")
    need(c["bound_p_j"] == bound and c["pairs_tested"] == tested and c["pairs_passing"] == 0, "stated substitution data")
    return tested


# --------------------------------------------------------------------------------------------------------------
# Part (iv), link 1: exact identities.  Polynomials in one variable as lists of Fractions, constant term at index 0.

def P(*c):
    return [Fr(x) for x in c]


def pm(a, b):
    r = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def pa(a, b, k=1):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + k * (b[i] if i < len(b) else 0) for i in range(n)]


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def jacobian_c4c6(f):
    """c4, c6 of the Jacobian of y^2 = f(x), f of degree 3 or 4 (Cremona's I, J: E: y^2 = x^3 - 27 I x - 27 J)."""
    g = trim(f)
    f = g + [Fr(0)] * 5
    if len(g) == 4:
        d, c, b, a = f[0], f[1], f[2], f[3]          # a x^3 + b x^2 + c x + d -> (a y)^2 = X^3 + b X^2 + a c X + a^2 d
        a1, a2, a3, a4, a6 = 0, b, 0, a * c, a * a * d
        b2 = a1 * a1 + 4 * a2
        b4 = 2 * a4 + a1 * a3
        b6 = a3 * a3 + 4 * a6
        return b2 * b2 - 24 * b4, -b2 ** 3 + 36 * b2 * b4 - 216 * b6
    e, d, c, b, a = f[0], f[1], f[2], f[3], f[4]
    I = 12 * a * e - 3 * b * d + c * c
    J = 72 * a * c * e + 9 * b * c * d - 27 * a * d * d - 27 * e * b * b - 2 * c ** 3
    A4, A6 = -27 * I, -27 * J
    return -48 * A4, -864 * A6


def ainv_c4c6(ai):
    a1, a2, a3, a4, a6 = [Fr(x) for x in ai]
    b2 = a1 * a1 + 4 * a2
    b4 = 2 * a4 + a1 * a3
    b6 = a3 * a3 + 4 * a6
    return b2 * b2 - 24 * b4, -b2 ** 3 + 36 * b2 * b4 - 216 * b6


def is_qpower(x, k):
    if x <= 0 and k % 2 == 0:
        return x == 0
    s = -1 if x < 0 else 1
    n, d = abs(x.numerator), x.denominator
    rn, rd = iroot(n, k), iroot(d, k)
    return rn ** k == n and rd ** k == d


def isomorphic(cc1, cc2):
    (c4, c6), (d4, d6) = cc1, cc2
    if c4 * d4 == 0 or c6 * d6 == 0:
        if c4 == 0 and d4 == 0:
            return c6 * d6 != 0 and is_qpower(d6 / c6, 6)
        if c6 == 0 and d6 == 0:
            return c4 * d4 != 0 and is_qpower(d4 / c4, 4)
        return False
    if c4 ** 3 * d6 ** 2 != d4 ** 3 * c6 ** 2:               # j-invariants
        return False
    u2 = (d6 * c4) / (c6 * d4)
    return is_qpower(u2, 2) and d4 == u2 * u2 * c4 and d6 == u2 ** 3 * c6


CURVES = [  # (model y^2 = f, constant term at index 0; Weierstrass ainvs from the transcript; where it is used)
    ("y^2 = (s+2)(s^3+6s^2-52s+136)", pm(P(2, 1), P(136, -52, 6, 1)), (0, -1, 1, 0, 0), "class (2,2,1,1)"),
    ("y^2 = t^4-6t^2+1", P(1, 0, -6, 0, 1), (0, 0, 0, -1, 0), "class (0,2,1,1)+"),
    ("y^2 = t^4+t^2+1", P(1, 0, 1, 0, 1), (0, 1, 0, -4, -4), "class (0,1,1,1)"),
    ("y^2 = t^4-14t^2+1", P(1, 0, -14, 0, 1), (0, 1, 0, -4, -4), "class (0,1,1,1)"),
    ("y^2 = t^4+30t^2+1", P(1, 0, 30, 0, 1), (0, 0, 0, -19, 30), "class (0,1,1,2)-"),
    ("y^2 = t^4-3t^2+1", P(1, 0, -3, 0, 1), (0, 0, 0, -7, 6), "classes (1,2,0,1)+, (1,1,0,2)+, (1,1,1,1)"),
    ("y^2 = k(1-k)(32k^2-8k+1)", pm(pm(P(0, 1), P(1, -1)), P(1, -8, 32)), (0, 0, 0, 13, 34), "class (1,1,1,1)"),
    ("y^2 = k(1-k)(-16k^2+16k+1)", pm(pm(P(0, 1), P(1, -1)), P(1, 16, -16)), (0, 0, 0, -107, 426), "class (1,1,1,1)"),
    ("y^2 = (1-k)(16k^2-15k+3)", pm(P(1, -1), P(3, -15, 16)), (0, 1, 0, -32, -12), "class (1,1,2,2)"),
]

THREE_TERM = {  # (A0, A2): Disc = A0 + A2 s^2 must be a square, with 1 - s^2 a square; quartic after s = 2t/(1+t^2)
    (4, -5): (P(1, 0, -3, 0, 1), 4), (1, 7): (P(1, 0, 30, 0, 1), 1), (4, -8): (P(1, 0, -6, 0, 1), 4),
    (1, -4): (P(1, 0, -14, 0, 1), 1), (4, -1): (P(1, 0, 1, 0, 1), 4)}


def part_iv(orbits):
    out = {}
    # (a) each model's Jacobian is the stated Weierstrass curve (c4, c6 equal up to u^4, u^6, u rational)
    out["jac"] = sum(1 for name, f, ai, _ in CURVES if isomorphic(jacobian_c4c6(f), ainv_c4c6(ai)))
    # (b) A0 (1+t^2)^2 + 4 A2 t^2 = (square) * quartic, i.e. the condition "A0 + A2 s^2 square", s = 2t/(1+t^2);
    #     and 1 - s^2 = ((1-t^2)/(1+t^2))^2
    ok = 0
    for (A0, A2), (q, sq) in THREE_TERM.items():
        lhs = pa(pm(P(A0), pm(P(1, 0, 1), P(1, 0, 1))), P(0, 0, 4 * A2))
        ok += trim(lhs) == trim(pm(P(sq), q))
    one = pa(pm(P(1, 0, 1), P(1, 0, 1)), P(0, 0, -4))
    ok += trim(one) == trim(pm(P(1, 0, -1), P(1, 0, -1)))
    out["quartics"] = ok
    # (c) the three-term discriminant: for S_c = sin(2A + sigma B), lambda_a sin A + lambda_b sin B + lambda_c S_c = 0
    #     reads P cos B + Q sin B = R with P = lambda_c sin 2A, Q = lambda_b + sigma lambda_c cos 2A,
    #     R = -lambda_a sin A, and P^2 + Q^2 - R^2 = (lambda_b + sigma lambda_c)^2 - (4 sigma lambda_b lambda_c +
    #     lambda_a^2) s^2 with s = sin A.  Checked as a polynomial identity in s after cos^2 A = 1 - s^2, for all
    #     lambda in {-2..2}^3 and sigma = +-1.
    cnt = 0
    for la, lb, lc, sg in itertools.product(range(-2, 3), range(-2, 3), range(-2, 3), (1, -1)):
        # sin^2 2A = 4 s^2 (1 - s^2); cos 2A = 1 - 2 s^2; sin^2 A = s^2   (polynomials in s)
        Psq = pm(P(lc * lc), pm(P(0, 0, 4), P(1, 0, -1)))
        Q = pa(P(lb), pm(P(sg * lc), P(1, 0, -2)))
        Rsq = P(0, 0, la * la)
        lhs = trim(pa(pa(Psq, pm(Q, Q)), Rsq, -1))
        rhs = trim(P((lb + sg * lc) ** 2, 0, -(4 * sg * lb * lc + la * la)))
        cnt += lhs == rhs
    out["disc"] = cnt
    # (d) class (2,2,1,1): P12(t) = t^6 h(s), s = t^2 + 1/t^2, h = s^3 + 6 s^2 - 52 s + 136, and s + 2 = (t + 1/t)^2
    P12 = P(1, 0, 6, 0, -49, 0, 148, 0, -49, 0, 6, 0, 1)
    S = P(1, 0, 0, 0, 1)        # t^2 * s = t^4 + 1
    h = [Fr(0)]
    for k, c in enumerate((136, -52, 6, 1)):   # t^6 h(s) = sum c_k (t^4+1)^k t^(2(3-k))
        term = P(c)
        for _ in range(k):
            term = pm(term, S)
        term = pm(term, [Fr(0)] * (2 * (3 - k)) + [Fr(1)])
        h = pa(h, term)
    out["p12"] = int(trim(h) == trim(P12)) + int(trim(pa(P(1, 0, 0, 0, 1), P(0, 0, 2))) == trim(pm(P(1, 0, 1), P(1, 0, 1))))
    # (e) the rule that assigns each closed three-term orbit its condition: relation with one zero exponent,
    #     linear relation avoiding that index (LAM), sigma' = -sign(mu_b mu_c), (A0, A2) as in (c)
    LAM = {0: (0, 2, -1, 1), 1: (2, 0, -1, -1), 2: (1, -1, 0, -1), 3: (1, 1, -1, 0)}
    tally = {}
    for o in orbits:
        if o["link"] != 1:
            continue
        mu = relation(o["K"])
        am = [abs(x) for x in mu]
        zeros = [i for i in range(4) if mu[i] == 0]
        if not zeros:
            key = "full support " + str(class_of(mu))
        else:
            dz = zeros[0]
            rest = [i for i in range(4) if i != dz]
            if sorted(am[i] for i in rest) == [1, 1, 1]:
                key = "addition formula" if dz in (2, 3) else "(1 - s^2, 1 - 4 s^2) or (1 - s^2, 4 - s^2): conductor 48"
            else:
                a = [i for i in rest if am[i] == 2][0]
                b, c = [i for i in rest if am[i] == 1]
                lam = LAM[dz]
                sg = -1 if mu[b] * mu[c] > 0 else 1
                A0 = (lam[b] + sg * lam[c]) ** 2
                A2 = -(4 * sg * lam[b] * lam[c] + lam[a] ** 2)
                key = "Disc = %d %s %d s^2" % (A0, "-" if A2 < 0 else "+", abs(A2))
        tally[key] = tally.get(key, 0) + 1
    out["rule"] = tally
    out["lemma_d"] = lemma_d_checks(orbits)
    return out


# Part (iv)(f), Lemma D: Laurent polynomials in two blocks x, y with Gaussian-rational coefficients,
# dict (ex, ey) -> (re, im); on the circle conj(x) = 1/x.

def gl_add(P, Q, s=1):
    R = dict(P)
    for m, (a, b) in Q.items():
        r = R.get(m, (0, 0))
        R[m] = (r[0] + s * a, r[1] + s * b)
        if R[m] == (0, 0):
            del R[m]
    return R


def gl_mul(P, Q):
    R = {}
    for (a1, b1), (p, q) in P.items():
        for (a2, b2), (r, s) in Q.items():
            m = (a1 + a2, b1 + b2)
            o = R.get(m, (0, 0))
            R[m] = (o[0] + p * r - q * s, o[1] + p * s + q * r)
    return {m: v for m, v in R.items() if v != (0, 0)}


def gl_conj(P):
    return {(-a, -b): (r, -i) for (a, b), (r, i) in P.items()}


def gl_im(P):
    D = gl_add(P, gl_conj(P), -1)
    return {m: (Fr(i) / 2, -Fr(r) / 2) for m, (r, i) in D.items()}


def discriminants(K, j):
    """Lemma D at a full row j: E1, E2 read Im(w V1) = Im(w V2) = 0 for the block w of row j, so
    G = Im(V1 conj V2) = 0.  For each other block x entering G through one frequency f:
    D = A^2 + B^2 - c0^2 = 4 c_f c_(-f) - c0^2, returned as a polynomial in k = cos^2 of the angle of the remaining
    block (constant term at index 0), with the rows (x, y) and f."""
    oth = [i for i in range(3) if i != j]
    X = [{(K[oth[0]][a], K[oth[1]][a]): (Fr(1), Fr(0))} for a in range(4)]
    T = [X[a] if K[j][a] == 1 else {m: (-r, -i) for m, (r, i) in gl_conj(X[a]).items()} for a in range(4)]
    V1 = gl_add(gl_add(T[0], T[1]), T[2], -1)
    V2 = gl_add(gl_add(T[0], T[1], -1), T[3], -1)
    G = gl_im(gl_mul(V1, gl_conj(V2)))
    out = []
    for var in (0, 1):
        nz = {abs(m[var]) for m in G if m[var] != 0}
        if len(nz) != 1:
            continue
        f = nz.pop()
        part = lambda e: {(0, m[1 - var]): v for m, v in G.items() if m[var] == e}
        D = gl_add(gl_mul({(0, 0): (Fr(4), Fr(0))}, gl_mul(part(f), part(-f))), gl_mul(part(0), part(0)), -1)
        terms = {m[1]: v for m, v in D.items()}
        need(all(v[1] == 0 for v in terms.values()) and all(e % 2 == 0 and terms.get(-e) == terms[e] for e in terms),
             "D is not a polynomial in cos^2")
        u = P(-1, 2)                       # cos 2theta = 2k - 1; y^(2m) + y^(-2m) = 2 T_m(2k - 1)
        Ts = [P(1), u]
        while len(Ts) <= max(terms) // 2 + 1:
            Ts.append(pa(pm(pm(P(2), u), Ts[-1]), Ts[-2], -1))
        res = [Fr(0)]
        for e, (r, _) in terms.items():
            if e > 0:
                res = pa(res, pm(P(2 * r), Ts[e // 2]))
            elif e == 0:
                res = pa(res, [r])
        out.append((oth[var], oth[1 - var], f, trim(res)))
    return out


def lemma_d_checks(orbits):
    """K~ of Lemma X lies in its class and has index 1; (1,1,2,2) at class level: D = 16k^2 - 15k + 3; (2,2,1,1) at class level: D = 4k^2, a square identically;
    each orbit of (1,1,1,1) has a full row and a block with D = 32k^2 - 8k + 1 (or its mirror 32k^2 - 56k + 25 under
    k -> 1 - k) or D = -16k^2 + 16k + 1, the quadratics of the two conductor-80 curves y^2 = k(1-k)D(k)."""
    ok = 0
    for Kt, cl in (([[1, 1, 1, 1], [1, 1, 0, 0], [1, -1, 1, 0]], ((1, 1, 2, 2), 0)),
                   ([[1, 1, 1, -1], [1, 1, 0, 0], [-1, 0, 0, 2]], ((2, 2, 1, 1), 0))):
        mu = relation(Kt)       # primitive cofactor vector; index 1 means gcd of the 3x3 minors is 1 (Lemma X)
        g = 0
        for a in range(4):
            g = math.gcd(g, det3([[Kt[i][c] for c in range(4) if c != a] for i in range(3)]))
        need(class_of(mu) == cl and g == 1, "class-level matrix")
    d1122 = [x[3] for x in discriminants([[1, 1, 1, 1], [1, 1, 0, 0], [1, -1, 1, 0]], 0)]
    ok += P(3, -15, 16) in d1122
    d2211 = [x[3] for x in discriminants([[1, 1, 1, -1], [1, 1, 0, 0], [-1, 0, 0, 2]], 0)]
    ok += P(0, 0, 4) in d2211
    good = (P(1, -8, 32), P(25, -56, 32), P(1, 16, -16))
    for o in orbits:
        if tuple(o["mu"]) == (1, 1, 1, 1):
            ds = [x[3] for j in range(3) if all(o["K"][j]) for x in discriminants(o["K"], j)]
            ok += any(d in ds for d in good)
    return ok


def read_transcript():
    rows = {}
    with open(os.path.join(DATA, "ranks_transcript.txt")) as f:
        for line in f:
            if line.startswith("curve "):
                parts = dict(x.split("=", 1) for x in line.split()[1:])
                rows[parts["ainvs"]] = parts
    return rows


def pari_ranks():
    import cypari2
    pari = cypari2.Pari()
    lines = ["# PARI/GP %s via cypari2: ellinit, ellglobalred (conductor), ellrank (2-descent; [r, R, s, L] with lower bound r,"
             " upper bound R), elltors" % ".".join(str(x) for x in pari("version()"))]
    for name, f, ai, use in CURVES:
        E = pari.ellinit(pari(str(list(ai))))
        N = pari.ellglobalred(E)[0]
        r = pari.ellrank(E)
        t = pari.elltors(E)
        lines.append("curve ainvs=%s conductor=%s ellrank_lower=%s ellrank_upper=%s torsion=%s"
                     % (str(list(ai)).replace(" ", ""), N, r[0], r[1], t[0]))
    return lines


# --------------------------------------------------------------------------------------------------------------
# Part (v): controls.

def positive_controls():
    """(a) dictionary: for M = 1105 = 5*13*17 and M = 1885 = 5*13*29, the 13 values |Im w_k| (k in {-1,0,1}^3 up to
    sign) are exactly C(M) = {n > 0 : M^2 - n and M^2 + n squares}, by brute force.
    (b) explicit pairs of Gaussian primes (norms below 1500) satisfying both one-variable relations of a link-4 cycle
    at level 1 (modulo pi_j, not pi_j^e): they exist, and the level-1 inequalities p_j^(1/2) <= S p_i^d hold on every
    one of them, so the size test does not exclude configurations that do exist."""
    dic = 0
    for ps in ((5, 13, 17), (5, 13, 29)):
        M = ps[0] * ps[1] * ps[2]
        C = set()
        for x in range(1, M):
            y2 = M * M - x * x
            y = math.isqrt(y2)
            if y * y == y2 and y > 0:
                C.add(2 * x * y)
        pis = [two_squares(p) for p in ps]
        V = set()
        for k in itertools.product((-1, 0, 1), repeat=3):
            if not any(k):
                continue
            w = (1, 0)
            for pi, kk in zip(pis, k):
                w = gmul(w, gpow(gmul(gpow(pi, 1 + kk), gpow(conj(pi), 1 - kk)), 2))
            V.add(abs(w[1]))
        dic += (V == C and len(C) == 13)
    certs = load("link4_certificates_26.json")
    prs = [two_squares(p) for p in primes_1mod4(1500)]
    gps = prs + [conj(x) for x in prs]
    found = 0
    viol = 0
    for c in certs:
        if c["type"] != "cycle":
            continue
        r1, r2 = c["relation_1"], c["relation_2"]
        co1, co2 = r1["g_coeffs_descending"], r2["g_coeffs_descending"]
        for x in gps:                    # x above the prime of r1's row (bounded), y above the other
            px = x[0] ** 2 + x[1] ** 2
            for y in gps:
                py = y[0] ** 2 + y[1] ** 2
                if px == py:
                    continue
                if divides_pow(x, 1, Ghom(co1, y)) and divides_pow(y, 1, Ghom(co2, x)):
                    found += 1
                    for (bounded, bounding, co) in ((px, py, co1), (py, px, co2)):
                        S, d = sum(abs(t) for t in co), len(co) - 1
                        if bounded > (S * bounding ** d) ** 2:
                            viol += 1
    return dic, found, viol


def planted(kind):
    """returns the planted data; each must be refused."""
    if kind == "cert2":
        c = json.loads(json.dumps(load("link2_certificates_74.json")[0]))
        c["chain"][0]["sign"] = -c["chain"][0]["sign"]
        return lambda: check_link2(c)
    if kind == "cert3":
        c = json.loads(json.dumps(load("link3_certificates_54.json")[0]))
        c["certificate"][1][0][2][1] += 1
        return lambda: check_link3(c)
    if kind == "cert4":
        c = json.loads(json.dumps(load("link4_certificates_26.json")[6]))
        c["relation_2"]["g_coeffs_descending"][-1] += 1
        return lambda: check_link4(c)
    if kind == "link":
        orbs = json.loads(json.dumps(load("orbits_356.json")))
        k3 = {json.dumps(c["K"]) for c in load("link3_certificates_54.json")}
        for o in orbs:                    # move one orbit of link 1 into link 3, where it has no certificate
            if o["link"] == 1:
                o["link"] = 3
                break
        return lambda: part_ii(orbs)
    raise SystemExit("unknown fault " + kind)


def canon(K):
    return min(orbit(K))


def part_ii(orbs):
    c2 = load("link2_certificates_74.json")
    c3 = load("link3_certificates_54.json")
    c4 = load("link4_certificates_26.json")
    by = {l: {canon(o["K"]) for o in orbs if o["link"] == l} for l in (1, 2, 3, 4)}
    need(len(orbs) == 356 and sum(len(v) for v in by.values()) == 356, "356 distinct orbits")
    for l, cs in ((2, c2), (3, c3), (4, c4)):
        need(by[l] == {canon(c["K"]) for c in cs} and len(cs) == len(by[l]),
             "link %d: orbit list differs from its certificates" % l)
    need(not any(by[a] & by[b] for a in by for b in by if a < b), "links overlap")
    return {l: len(v) for l, v in by.items()}


def main():
    args = sys.argv[1:]
    if "--plant" in args:
        kind = args[args.index("--plant") + 1]
        try:
            planted(kind)()
        except Refused as e:
            print("planted fault %s: REFUSED (%s)" % (kind, e))
            sys.exit(1)
        print("planted fault %s: NOT REFUSED" % kind)
        sys.exit(2)
    lines = []

    def say(s):
        print(s)
        lines.append(s)

    say("check_all.py: three distinct primes 1 mod 4 in the centre root (tier D)")
    E = part_i()
    say("(i) rows allowed: %d; matrices K: %d; orbits: %d (rank 3: %d, rank 2: %d); classes of the rank-3 orbits: %d"
        % (E["rows"], E["matrices"], E["orbits"], len(E["rank3"]), E["rank2"], len(E["classes"])))
    say("    supports (unordered sets of four columns up to sign): %d, of rank 2: %d; matrices = supports x 4! x 2^4: %s"
        % (E["supports"], E["supports_rank2"], E["matrices"] == E["supports"] * 24 * 16))
    say("    rank-2 orbits written as two-block systems K = B C, C with entries in {-1,0,1} and the four columns of the"
        " p q system: %d of %d" % (E["rank2_ok"], E["rank2"]))
    need(E["rank2_ok"] == E["rank2"] == 28, "rank-2 orbits")
    orbs = load("orbits_356.json")
    enum = {canon(K) for K in E["rank3"]}
    listed = {canon(o["K"]) for o in orbs}
    cls_ok = all(class_of(relation(o["K"])) == (tuple(o["mu"]), o["coset"]) for o in orbs)
    say("    committed list orbits_356.json equals the enumerated rank-3 orbits: %s; class labels agree: %s"
        % (enum == listed, cls_ok))
    need(E["matrices"] == 67968 and len(E["rank3"]) == 356 and len(E["classes"]) == 39 and enum == listed and cls_ok,
         "enumeration")
    cnt = part_ii(orbs)
    l1cls = {class_of(relation(o["K"])) for o in orbs if o["link"] == 1}
    rest = {class_of(relation(o["K"])) for o in orbs if o["link"] != 1}
    say("(ii) orbits per link: 1: %d, 2: %d, 3: %d, 4: %d; disjoint, union = the 356; link 1 = %d whole classes, "
        "links 2-4 = %d orbits in %d classes, no class shared: %s"
        % (cnt[1], cnt[2], cnt[3], cnt[4], len(l1cls), cnt[2] + cnt[3] + cnt[4], len(rest), not (l1cls & rest)))
    need(not (l1cls & rest) and len(l1cls) == 12 and len(rest) == 27, "class split")
    n2 = sum(check_link2(c) for c in load("link2_certificates_74.json"))
    n3 = sum(check_link3(c) for c in load("link3_certificates_54.json"))
    r4 = [check_link4(c) for c in load("link4_certificates_26.json")]
    ncyc = sum(1 for x in r4 if x == "cycle")
    pairs = [x for x in r4 if x != "cycle"]
    say("(iii) certificates checked: link 2: %d of 74; link 3: %d of 54; link 4: %d of 26 (%d cycles; %d substitutions,"
        " pairs of Gaussian primes tested: %s, passing (A) and (B): 0)"
        % (n2, n3, ncyc + len(pairs), ncyc, len(pairs), " + ".join(str(x) for x in pairs)))
    iv = part_iv(orbs)
    tr = read_transcript()
    say("(iv) link 1: Jacobians equal to the stated curves: %d of %d; quartic substitutions: %d of 6; discriminant"
        " identity: %d of 250; P12 = t^6 h(s) and s + 2 = (t + 1/t)^2: %d of 2"
        % (iv["jac"], len(CURVES), iv["quartics"], iv["disc"], iv["p12"]))
    say("     Lemma D recomputed from K: (1,1,2,2) D = 16k^2 - 15k + 3 and (2,2,1,1) D = 4k^2 at class level, and the two"
        " orbits of (1,1,1,1): %d of 4" % iv["lemma_d"])
    for k in sorted(iv["rule"]):
        say("     link-1 orbits by condition: %-62s %d" % (k, iv["rule"][k]))
    rk = []
    for name, f, ai, use in CURVES:
        t = tr[str(list(ai)).replace(" ", "")]
        rk.append("%s N=%s rank %s..%s" % (str(list(ai)).replace(" ", ""), t["conductor"], t["ellrank_lower"],
                                         t["ellrank_upper"]))
    say("     ranks read from data/ranks_transcript.txt (PARI ellrank): " + "; ".join(rk))
    need(iv["jac"] == len(CURVES) and iv["quartics"] == 6 and iv["disc"] == 250 and iv["p12"] == 2 and iv["lemma_d"] == 4,
         "link 1 identities")
    need(all(tr[str(list(ai)).replace(" ", "")]["ellrank_upper"] == "0" for _, _, ai, _ in CURVES), "a rank bound is not 0")
    if "--pari" in args:
        fresh = pari_ranks()
        with open(os.path.join(DATA, "ranks_transcript.txt")) as f:
            old = [l.rstrip("\n") for l in f if l.startswith("curve ")]
        same = [l for l in fresh if l.startswith("curve ")] == old
        if "--write-transcript" in args:
            with open(os.path.join(DATA, "ranks_transcript.txt"), "w") as f:
                f.write("\n".join(fresh) + "\n")
        print("     --pari: recomputed ranks equal the transcript: %s" % same)
    refused = 0
    for kind in ("cert2", "cert3", "cert4", "link"):
        try:
            planted(kind)()
        except Refused:
            refused += 1
    dic, found, viol = positive_controls()
    say("(v) planted faults refused: %d of 4 (corrupted certificate of links 2, 3, 4; wrong link assignment)" % refused)
    say("    positive controls: dictionary C(M) = pattern values for %d of 2 values of M; level-1 pairs of Gaussian primes"
        " found for the link-4 cycles: %d, size inequalities violated on them: %d" % (dic, found, viol))
    need(refused == 4 and dic == 2 and found > 0 and viol == 0, "controls")
    say("ALL CHECKS PASS")
    if "--write" in args:
        with open(os.path.join(HERE, "check_all.txt"), "w") as f:
            f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    try:
        main()
    except Refused as e:
        print("REFUSED: %s" % e)
        sys.exit(1)
