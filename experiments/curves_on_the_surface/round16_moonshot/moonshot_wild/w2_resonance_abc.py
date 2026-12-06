"""Written by an AI model, not read by a person.

W-2: which three-term identities exist among monomials in the nine cells of a 3x3 magic square, and what the abc
conjecture can therefore see.

The nine cells are the linear forms L_(i,j) = E + i*alpha + j*beta, (i, j) in {-1,0,1}^2, on the plane P^2 with
coordinates (E : alpha : beta).  An identity c1*M1 + c2*M2 = c3*M3 between monomials (integer exponents) in the L's
gives a unit u = c1*M1/(c3*M3) of the complement U of the nine lines with 1 - u a unit, hence a pair of logarithmic
1-forms a = sum a_i dlog L_i, b = sum b_i dlog L_i with a ^ b = 0 (a resonant pair).  By the Brieskorn decomposition
(checked in the docstring of MOONSHOT_WILD.md, W-2) a ^ b = 0 iff, with c_i = (a_i, b_i) in Q^2,
  (D) c_i, c_j are parallel for every double point {i, j} of the arrangement, and
  (T) for every triple point X: sum_{i in X} c_i = 0, or the c_i (i in X) are pairwise parallel.
Part 1 enumerates every support S and every partition of S into direction classes (at least two classes) and
decides whether a non-proportional resonant pair with that pattern exists.  Expected: only the 8 local patterns
(S = a triple point, three classes of one line each).
Part 2 computes abc qualities of the triples (x^2, y^2, 2e^2) of the lines of squares in two near misses and in a
random sample of three squares in arithmetic progression.

Run from the repository root:  python3 -I experiments/research-pairing/moonshot_wild/w2_resonance_abc.py
Needs sympy.  Run time: under 1 minute.  Deterministic (fixed seed).  Last line "# matches" or "# DIFFERS".
"""
import math
import random
from itertools import combinations
import sympy as sp

PTS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
IDX = {p: n for n, p in enumerate(PTS)}


def collinear(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0]) == 0


TRIPLES = [frozenset((a, b, c)) for a, b, c in combinations(range(9), 3) if collinear(PTS[a], PTS[b], PTS[c])]
THIRD = {}
for X in TRIPLES:
    for a, b in combinations(sorted(X), 2):
        THIRD[frozenset((a, b))] = next(iter(X - {a, b}))
DOUBLES = [frozenset(p) for p in combinations(range(9), 2) if frozenset(p) not in THIRD]


def set_partitions(lst):
    if not lst:
        yield []
        return
    first, rest = lst[0], lst[1:]
    for part in set_partitions(rest):
        for n in range(len(part)):
            yield part[:n] + [[first] + part[n]] + part[n + 1:]
        yield [[first]] + part


def pattern_ok(S, blocks):
    """combinatorial necessary conditions for a resonant pair with support S and direction classes = blocks"""
    cls = {}
    for n, B in enumerate(blocks):
        for i in B:
            cls[i] = n
    mixed = set()
    for a, b in combinations(S, 2):
        if cls[a] == cls[b]:
            continue
        key = frozenset((a, b))
        if key not in THIRD:
            return None          # a double point between different directions
        m = THIRD[key]
        if m not in cls or cls[m] in (cls[a], cls[b]):
            return None          # the three vectors could not sum to zero
        mixed.add(frozenset((a, b, m)))
    return cls, mixed


def solvable(S, blocks, cls, mixed):
    """exact test: are there non-zero lambdas and pairwise non-parallel directions with the sums zero on the
    mixed triple points and total sum zero (degree zero)?"""
    k = len(blocks)
    lam = {i: sp.Symbol('l%d' % i) for i in S}
    dirs = [sp.Matrix([1, 0]), sp.Matrix([0, 1]), sp.Matrix([-1, -1])]
    params = []
    for n in range(3, k):
        s_ = sp.Symbol('s%d' % n)
        params.append(s_)
        dirs.append(sp.Matrix([1, s_]))
    eqs = []
    for X in mixed:
        v = sp.zeros(2, 1)
        for i in X:
            v += lam[i] * dirs[cls[i]]
        eqs += list(v)
    tot = sp.zeros(2, 1)
    for i in S:
        tot += lam[i] * dirs[cls[i]]
    eqs += list(tot)
    # non-vanishing by Rabinowitsch
    w = sp.Symbol('w')
    prod = sp.Integer(1)
    for i in S:
        prod *= lam[i]
    for s_ in params:
        prod *= s_ * (s_ - 1)     # direction (1,s): s != 0 (not parallel to d0), s != 1 (not parallel to d2)
    for a, b in combinations(params, 2):
        prod *= (a - b)
    eqs.append(w * prod - 1)
    G = sp.groebner(eqs, *lam.values(), *params, w, order='grevlex', domain=sp.QQ)
    return list(G.exprs) != [1]


def rad(n):
    r = 1
    for p in sp.factorint(abs(n)):
        r *= p
    return r


def quality(a, b, c):
    g = math.gcd(math.gcd(a, b), c)
    a, b, c = a // g, b // g, c // g
    assert a + b == c
    return math.log(c) / math.log(rad(a * b * c))


def main():
    out = []
    P = out.append
    P("arrangement: 9 lines, %d triple points, %d double points" % (len(TRIPLES), len(DOUBLES)))
    found = []
    examined = 0
    passed_comb = 0
    for size in range(2, 10):
        for S in combinations(range(9), size):
            for blocks in set_partitions(list(S)):
                if len(blocks) < 2:
                    continue
                examined += 1
                r = pattern_ok(S, blocks)
                if r is None:
                    continue
                passed_comb += 1
                cls, mixed = r
                if solvable(S, blocks, cls, mixed):
                    found.append((S, sorted(map(sorted, blocks))))
    P("patterns (support, partition into >= 2 direction classes) examined: %d" % examined)
    P("patterns passing the combinatorial conditions (D), (T): %d" % passed_comb)
    P("patterns with a non-proportional resonant pair: %d" % len(found))
    local = 0
    for S, blocks in found:
        is_local = frozenset(S) in TRIPLES and len(blocks) == 3
        local += is_local
        P("  support %s classes %s %s" % ([PTS[i] for i in S], blocks, "(local: a triple point)" if is_local
                                          else "(NOT LOCAL)"))
    ok = (len(found) == 8 and local == 8 and len(TRIPLES) == 8 and len(DOUBLES) == 12)

    P("")
    P("abc qualities q = log c / log rad(abc) of the triples x^2 + y^2 = 2 e^2 (after removing the gcd)")
    bremner = [[373**2, 289**2, 565**2], [360721, 425**2, 23**2], [205**2, 527**2, 222121]]
    sallows = [[127**2, 46**2, 58**2], [2**2, 113**2, 94**2], [74**2, 82**2, 97**2]]
    qs = []
    for name, sq in (("Bremner (seven squares)", bremner), ("Sallows (nine squares, one diagonal wrong)", sallows)):
        flat = [sq[r][c] for r in range(3) for c in range(3)]
        # all triples of distinct cells (x, m, y) with x + y = 2m and x, m, y squares
        cnt = 0
        for x, y in combinations(flat, 2):
            if (x + y) % 2:
                continue
            m = (x + y) // 2
            if m in flat and all(sp.integer_nthroot(v, 2)[1] for v in (x, y, m)):
                q = quality(x, y, 2 * m)
                qs.append(q)
                cnt += 1
                P("  %s: %d + %d = 2*%d  quality %.4f" % (name, x, y, m, q))
        P("  %s: %d lines of three squares in arithmetic progression among the cells" % (name, cnt))
    rng = random.Random(20261129)
    samp = []
    for _ in range(300):
        while True:
            p, q_ = rng.randrange(2, 2000), rng.randrange(1, 2000)
            if p > q_ and math.gcd(p, q_) == 1 and (p - q_) % 2 == 1:
                break
        x, y, e = abs(p * p - 2 * p * q_ - q_ * q_), p * p + 2 * p * q_ - q_ * q_, p * p + q_ * q_
        assert x * x + y * y == 2 * e * e
        samp.append(quality(x * x, y * y, 2 * e * e))
    P("  300 random primitive three squares in arithmetic progression (p, q < 2000): quality min %.4f mean %.4f "
      "max %.4f" % (min(samp), sum(samp) / len(samp), max(samp)))
    ok = ok and max(samp) < 1 and max(qs) < 1
    P("  largest quality seen: %.4f (near misses), %.4f (sample); all below 1: %s"
      % (max(qs), max(samp), max(samp) < 1 and max(qs) < 1))
    P("# matches" if ok else "# DIFFERS")
    print("\n".join(out))


if __name__ == "__main__":
    main()
