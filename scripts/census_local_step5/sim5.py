#!/usr/bin/env python3
"""Written by an AI model (k5), not read by a person.

sim5.py: an exact transcription, in Python integers, of the Lean five-class local step of
`MagicSquareOfSquares/CensusLocalStep5.lean` (k5, run 17): `rec5`, `recs5`, `step5`, `line5`, the
fold from the box of all candidates, and the final check `boxesCls5`.  Used by `gen5.py` to search a
certificate and by the controls.  Everything is exact integer arithmetic; no floating point.
"""
from math import gcd
from itertools import product

def res(M, z):
    return z % M

def smask(M):
    acc = 0
    for r in range(M):
        acc |= 1 << res(M, r * r)
    return acc

def gidx(M, x, y):
    return M * res(M, x) + res(M, y)

def gmask(M):
    acc = 0
    for k in range(M * M):
        a, b = k // M, k % M
        acc |= 1 << gidx(M, a * a - b * b, 2 * a * b)
    return acc

def testbit(N, i):
    return (N >> i) & 1 == 1

def sqok(M, S, z):
    return testbit(S, res(M, z))

def nrm(p):
    return p[0] ** 2 + p[1] ** 2

def P0(m, n, u, v): return (m * v, n * u)
def P8(m, n, u, v): return (n * v, m * u)
def P4(u, v): return (u, v)
def PL(m, n, u, v): return ((m + n) * (u - v), (m - n) * (u + v))
def PU(m, n, u, v): return ((m - n) * (u - v), (m + n) * (u + v))

def formsok5(m, n, M, S, u, v):
    return (sqok(M, S, nrm(P0(m, n, u, v))) and sqok(M, S, nrm(P8(m, n, u, v)))
            and sqok(M, S, nrm(P4(u, v))) and sqok(M, S, nrm(PL(m, n, u, v)))
            and sqok(M, S, nrm(PU(m, n, u, v))))

def resq(M, q):
    return (res(M, q[0]), res(M, q[1]))

def gokn(M, G, d, q):
    return testbit(G, M * (d * q[0] % M) + d * q[1] % M)

def rec5(m, n, M, G, A, B, C4, u, v):
    return (tuple(d for d in A if gokn(M, G, d, resq(M, P0(m, n, u, v)))),
            tuple(d for d in A if gokn(M, G, d, resq(M, P8(m, n, u, v)))),
            tuple(d for d in C4 if gokn(M, G, d, resq(M, P4(u, v)))),
            tuple(d for d in B if gokn(M, G, d, resq(M, PL(m, n, u, v)))),
            tuple(d for d in B if gokn(M, G, d, resq(M, PU(m, n, u, v)))))

def dedup(l):
    # Lean's dedupL keeps the LAST occurrence of each element, order of last occurrences
    out = []
    for x in reversed(l):
        if x not in out:
            out.append(x)
    out.reverse()
    return out

def recs5(m, n, M, p, S, G, A, B, C4):
    l = []
    for u in range(M):
        for v in range(M):
            if not (u % p == 0 and v % p == 0) and formsok5(m, n, M, S, u, v):
                l.append(rec5(m, n, M, G, A, B, C4, u, v))
    return dedup(l)

def inter(l, l2):
    return tuple(x for x in l if x in l2)

def inter5(b, r):
    return tuple(inter(b[i], r[i]) for i in range(5))

def nonempty5(b):
    return all(len(x) > 0 for x in b)

def step5(boxes, rs):
    out = []
    for b in boxes:
        for r in rs:
            c = inter5(b, r)
            if nonempty5(c):
                out.append(c)
    return out

def isprime(p):
    if p < 2: return False
    return all(p % k for k in range(2, p))

def keep8(p):
    return p == 2 or p % 8 == 1 or p % 8 == 7

def prods(ps):
    # Lean: prods [] = [1]; prods (p :: l) = prods l ++ (prods l).map (p * ·)
    if not ps:
        return [1]
    rest = prods(ps[1:])
    return rest + [ps[0] * x for x in rest]

def candA(m, n, ps):
    return prods([p for p in ps if keep8(p) and (2 * (m * n)) % p == 0])

def candB(m, n, ps):
    return prods([p for p in ps if keep8(p) and (2 * ((m + n) * (m - n))) % p == 0])

CAND4 = [1, 2]

class Masks:
    def __init__(self):
        self.cache = {}
    def get(self, M):
        if M not in self.cache:
            self.cache[M] = (smask(M), gmask(M))
        return self.cache[M]

MASKS = Masks()

def line5(m, n, A, B, boxes, c, allowed=None):
    p, k = c
    M = p ** k
    if allowed is not None and M not in allowed:
        return boxes
    if not (isprime(p) and k > 0):
        return boxes
    S, G = MASKS.get(M)
    return step5(boxes, recs5(m, n, M, p, S, G, A, B, CAND4))

def fold(m, n, ps, lines, allowed=None):
    A, B = candA(m, n, ps), candB(m, n, ps)
    boxes = [(tuple(A), tuple(A), tuple(CAND4), tuple(B), tuple(B))]
    for c in lines:
        boxes = line5(m, n, A, B, boxes, c, allowed)
    return boxes

def sel5(f, t):
    r = 1
    for fi, ti in zip(f, t):
        if fi:
            r *= ti
    return r

def tuples_of(boxes):
    for b in boxes:
        for t in product(*b):
            yield t

def needed_roots(rules, boxes):
    """the square roots the final check needs, or None if some product is not a square"""
    from math import isqrt
    roots = set()
    for t in tuples_of(boxes):
        for (c4, f, C) in rules:
            if c4 == t[2]:
                x = C * sel5(f, t)
                r = isqrt(x)
                if r * r != x:
                    return None
                roots.add(r)
    return sorted(roots)

def boxescls5(rules, roots, boxes):
    """the Lean `boxesCls5`, literally"""
    for b in boxes:
        for a in b[0]:
            for b8 in b[1]:
                for c in b[2]:
                    for l in b[3]:
                        for w in b[4]:
                            for (c4, f, C) in rules:
                                if c4 == c:
                                    x = C * sel5(f, (a, b8, c, l, w))
                                    if not any(r * r == x for r in roots):
                                        return False
    return True

def coprime(a, b):
    return gcd(a, b) == 1

def entrycls5(e, rules, roots, allowed=None):
    m, n, ps, lines = e
    if not (0 < n < m and coprime(m, n)):
        return False
    if not all(isprime(p) for p in ps):
        return False
    prod = 1
    for p in ps:
        prod *= p
    if (prod ** 64) % (2 * m * n * (m - n) * (m + n)) != 0:
        return False
    return boxescls5(rules, roots, fold(m, n, ps, lines, allowed))
