#!/usr/bin/env python3
"""
conics_d2.py -- PROOF.md, Proposition 4.2, step (iii): every smooth plane conic tangent to at least five of the
nine cell lines, with its Kummer data (b, r) and the genus g = 1 + 2^(r-2) (b - 4) of the curves over it.

Written by an AI model (Claude, session w3), not read by a person.  Exact rational arithmetic (fractions) only.

Method.  The tangent cell lines of a smooth conic contain no three concurrent ones (PROOF.md), i.e. their cells
contain no progression; five of them determine the conic: the dual conic is the unique conic through the five
dual points (1, i, j), which has no three collinear.  For each 5-subset of cells without a progression the program
computes that conic, its matrix M (the adjugate of the dual matrix), all tangent cells, the special points on it,
and the graph of PROOF.md: one edge for each non-tangent cell, joining its two intersection points with the conic;
two non-tangent cells share a vertex iff their common point lies on the conic.  b = number of vertices,
r = affine F_2-rank of the vectors u_c (u_c = {} for tangent cells, the two end points otherwise).

Usage: python3 conics_d2.py
"""
import itertools
from fractions import Fraction

CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
PROGS = [frozenset((i, j) for j in (-1, 0, 1)) for i in (-1, 0, 1)]
PROGS += [frozenset((i, j) for i in (-1, 0, 1)) for j in (-1, 0, 1)]
PROGS += [frozenset((t, t) for t in (-1, 0, 1)), frozenset((t, -t) for t in (-1, 0, 1))]


def lvec(c):
    return (1, c[0], c[1])


def cross(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def quad(M, x):
    return sum(M[a][b] * x[a] * x[b] for a in range(3) for b in range(3))


def nullspace(rows, n):
    """basis of the kernel of a rational matrix (list of rows of length n)."""
    A = [[Fraction(x) for x in r] for r in rows]
    piv = []
    rr = 0
    for col in range(n):
        p = next((k for k in range(rr, len(A)) if A[k][col] != 0), None)
        if p is None:
            continue
        A[rr], A[p] = A[p], A[rr]
        inv = 1 / A[rr][col]
        A[rr] = [x * inv for x in A[rr]]
        for k in range(len(A)):
            if k != rr and A[k][col] != 0:
                f = A[k][col]
                A[k] = [x - f * y for x, y in zip(A[k], A[rr])]
        piv.append(col)
        rr += 1
    free = [c for c in range(n) if c not in piv]
    basis = []
    for fcol in free:
        v = [Fraction(0)] * n
        v[fcol] = Fraction(1)
        for k, pc in enumerate(piv):
            v[pc] = -A[k][fcol]
        basis.append(v)
    return basis


MONO = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]


def sym_from(coeffs):
    M = [[Fraction(0)] * 3 for _ in range(3)]
    for (a, b), x in zip(MONO, coeffs):
        if a == b:
            M[a][a] = x
        else:
            M[a][b] = M[b][a] = x / 2
    return M


def adj(M):
    C = [[None] * 3 for _ in range(3)]
    for a in range(3):
        for b in range(3):
            rows = [r for r in range(3) if r != a]
            cols = [c for c in range(3) if c != b]
            minor = M[rows[0]][cols[0]] * M[rows[1]][cols[1]] - M[rows[0]][cols[1]] * M[rows[1]][cols[0]]
            C[b][a] = (-1) ** (a + b) * minor
    return C


def det(M):
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))


def normalise(M):
    flat = [M[a][b] for a in range(3) for b in range(3)]
    lead = next(x for x in flat if x != 0)
    return tuple(x / lead for x in flat)


def f2rank(vecs):
    basis = []
    for v in vecs:
        for bv in basis:
            v = min(v, v ^ bv)
        if v:
            basis.append(v)
    return len(basis)


def main():
    print("Written by an AI model (Claude, w3), not read by a person. conics_d2.py")
    special = {}
    for a, b in itertools.combinations(CELLS, 2):
        P = cross(lvec(a), lvec(b))
        key = tuple(Fraction(x) / next(y for y in P if y != 0) for x in P)
        special.setdefault(key, set()).update([a, b])
    assert len(special) == 20
    conics = {}
    for S in itertools.combinations(CELLS, 5):
        if any(pr <= set(S) for pr in PROGS):
            continue
        rows = [[lvec(c)[a] * lvec(c)[b] for (a, b) in MONO] for c in S]
        ns = nullspace(rows, 6)
        assert len(ns) == 1, "five dual points without three collinear lie on a unique conic"
        Mstar = sym_from(ns[0])
        assert det(Mstar) != 0, "and that conic is smooth"
        M = adj(Mstar)
        conics.setdefault(normalise(M), (M, Mstar, S))
    print("5-subsets of cells without a progression give %d distinct smooth conics" % len(conics))
    bad = 0
    results = []
    for key, (M, Mstar, S) in sorted(conics.items()):
        tangent = [c for c in CELLS if quad(Mstar, lvec(c)) == 0]
        assert not any(pr <= set(tangent) for pr in PROGS)
        nontan = [c for c in CELLS if c not in tangent]
        on = [P for P in special if quad(M, P) == 0]
        # vertices: special points on the conic lying on a non-tangent cell line, plus private points
        verts = {}
        u = {}
        for c in nontan:
            pts = [P for P in on if sum(x * y for x, y in zip(lvec(c), P)) == 0]
            assert len(pts) <= 2
            ends = [("sp", P) for P in pts] + [("priv", c, n) for n in range(2 - len(pts))]
            for v in ends:
                verts.setdefault(v, len(verts))
            u[c] = sum(1 << verts[v] for v in ends)
        for c in tangent:
            u[c] = 0
        b = len(verts)
        vec = [u[c] for c in CELLS]
        r = f2rank([x ^ vec[0] for x in vec[1:]])
        g = Fraction(1) + Fraction(2) ** (r - 2) * (b - 4)
        results.append((len(tangent), b, r, g))
        coeff = {"E^2": M[0][0], "a^2": M[1][1], "b^2": M[2][2], "Ea": 2 * M[0][1], "Eb": 2 * M[0][2],
                 "ab": 2 * M[1][2]}
        den = 1
        for x in coeff.values():
            den = den * x.denominator // __import__("math").gcd(den, x.denominator)
        coeff = {k: int(x * den) for k, x in coeff.items()}
        from math import gcd
        gg = 0
        for x in coeff.values():
            gg = gcd(gg, x)
        coeff = {k: x // gg for k, x in coeff.items()}
        eq = " + ".join("%d*%s" % (x, k) for k, x in coeff.items() if x)
        print("conic %s = 0 (E, a = alpha, b = beta): tangent cells %d %s; special points on it %d; b = %d, r = %d, "
              "g = %s" % (eq, len(tangent), tangent, len(on), b, r, g))
        if (b, r) == (5, 3) or g in (2, 3, 4):
            bad += 1
    print("summary (n_tangent, b, r, g):", sorted(set(results)))
    print("conics with (b, r) = (5, 3) or genus 2, 3, 4:", bad)
    print("CHECK", "PASS" if bad == 0 else "FAIL")


if __name__ == "__main__":
    main()
