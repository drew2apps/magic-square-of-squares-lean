#!/usr/bin/env python3
"""
enum_configs.py -- an independent enumeration of the odd-point configurations of PROOF.md section 5
(G2.md sec. 4.1), for rational plane curves of degree d.

Written by an AI model (Claude, session w3), not read by a person.  Written from the prose of G2.md sec. 4.1 and
PROOF.md only; it does not import, copy or adapt experiments/genus2/q1/configs.py or configs2.py.

A configuration of degree d is a multiset {v_P} (P = 1..b) of odd-point types: a type is a non-empty set of
cells that can be the set of cell lines through one point and odd there: one cell, any two cells, or the three
cells of a progression (a line of the 3x3 grid: 3 rows, 3 columns, 2 diagonals).  u_c = {P : c in v_P}.
r = the affine F_2-rank of the vectors u_c in F_2^b (for h = 0, Lemma A).  g = 1 + 2^(r-2) (b - 4).
Targets (Lemma A, h = 0): (b, r) in {(5,2),(6,1)} (g=2), {(5,3),(6,2),(8,1)} (g=3), {(7,2),(10,1)} (g=4).

Necessary conditions (PROOF.md section 5.2 proves each):
  N1  |u_c| <= d and |u_c| = d mod 2 for every cell c;
  N2  for every cell c: |u_c| + 2 * #{P : c not in v_P, v_P a pair of cells of a progression through c} <= d
      (Bezout on the cell line L_c: such a P maps to the triple point of that progression, on L_c, where l_c has
      even order >= 2);
  N3  (d even, d >= 4) at most 2^(d/2) cells have u_c empty (Lemma C (c));
  -- "without lemmas" = N1, N2, N3 --
  N5  Lemma C (a), (b): two cells with the same u of size k need k <= d - 2; three cells with the same non-empty
      u must be a progression, and three cells of a progression with the same u (empty or not) need k <= d - 4
      (in particular four or more cells never share a non-empty u);
  N6  for every line through >= 2 of the 20 special points that is not a cell line:
      #{P : |v_P| >= 2, the special point of v_P on the line} <= d;
  N7  sum over special points Q of n_Q (n_Q - 1)/2 <= (d-1)(d-2)/2, n_Q = #{P : |v_P| >= 2, special point Q}.
Counted up to the symmetry group D4 of the 3x3 grid (acting on cells) and relabelling of the points.

Usage: python3 enum_configs.py d [d ...]      (prints counts without lemmas (N1-N3) and with N1-N7, by (b, r, g))
"""
import sys
import itertools
from fractions import Fraction

CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
CI = {c: n for n, c in enumerate(CELLS)}
PROGS = []
for i in (-1, 0, 1):
    PROGS.append(frozenset((i, j) for j in (-1, 0, 1)))       # rows
for j in (-1, 0, 1):
    PROGS.append(frozenset((i, j) for i in (-1, 0, 1)))       # columns
PROGS.append(frozenset((t, t) for t in (-1, 0, 1)))
PROGS.append(frozenset((t, -t) for t in (-1, 0, 1)))
assert len(set(PROGS)) == 8

TYPES = [frozenset([c]) for c in CELLS]
TYPES += [frozenset(p) for p in itertools.combinations(CELLS, 2)]
TYPES += PROGS
assert len(TYPES) == 9 + 36 + 8


def mask(s):
    return sum(1 << CI[c] for c in s)


TMASK = [mask(t) for t in TYPES]
ONES = (1 << 9) - 1

D4 = []
for sw in (False, True):
    for si in (1, -1):
        for sj in (1, -1):
            def g(c, sw=sw, si=si, sj=sj):
                i, j = c
                if sw:
                    i, j = j, i
                return (si * i, sj * j)
            D4.append(g)
TYPE_ID = {t: n for n, t in enumerate(TYPES)}
D4_ON_TYPES = [[TYPE_ID[frozenset(g(c) for c in t)] for t in TYPES] for g in D4]

# ---------- geometry: special points and lines through two of them (exact, integers) ----------
def lvec(c):
    return (1, c[0], c[1])          # l_c = E + i alpha + j beta, as a point of the dual plane


def cross(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def normal(v):
    from math import gcd
    g = 0
    for x in v:
        g = gcd(g, abs(x))
    v = tuple(x // g for x in v)
    for x in v:
        if x != 0:
            if x < 0:
                v = tuple(-y for y in v)
            break
    return v


def special_point(t):
    """the point of P^2 through which all cell lines of the type t (size >= 2) pass."""
    a, b = sorted(t)[:2]
    return normal(cross(lvec(a), lvec(b)))


SPECIAL = sorted({special_point(t) for t in TYPES if len(t) >= 2})
assert len(SPECIAL) == 20
CELL_LINES = {normal(lvec(c)) for c in CELLS}
LINES2 = set()
for P, Q in itertools.combinations(SPECIAL, 2):
    LINES2.add(normal(cross(P, Q)))
OTHER_LINES = [ln for ln in LINES2 if ln not in CELL_LINES]
SP_ON = {ln: {P for P in SPECIAL if sum(x * y for x, y in zip(ln, P)) == 0} for ln in OTHER_LINES}
TYPE_SP = [special_point(t) if len(t) >= 2 else None for t in TYPES]

# ---------- the target table ----------
def genus(b, r):
    return Fraction(1) + Fraction(2) ** (r - 2) * (b - 4)


TARGETS = {(5, 2): 2, (6, 1): 2, (5, 3): 3, (6, 2): 3, (8, 1): 3, (7, 2): 4, (10, 1): 4}


def f2rank(vecs):
    basis = []
    for v in vecs:
        for bvec in basis:
            v = min(v, v ^ bvec)
        if v:
            basis.append(v)
    return len(basis)


def u_vectors(multiset):
    """u_c as bitmasks over the b points."""
    u = [0] * 9
    for P, tid in enumerate(multiset):
        m = TMASK[tid]
        for c in range(9):
            if m >> c & 1:
                u[c] |= 1 << P
    return u


def affine_rank(u):
    return f2rank([x ^ u[0] for x in u[1:]])


def N2_ok(multiset, u, d):
    extra = [0] * 9
    for tid in multiset:
        t = TYPES[tid]
        if len(t) == 2:
            for pr in PROGS:
                if t <= pr:
                    (c,) = tuple(pr - t)
                    extra[CI[c]] += 2
    return all(bin(u[c]).count("1") + extra[c] <= d for c in range(9))


def N3_ok(u, d):
    if d % 2 or d < 4:
        return True
    return sum(1 for x in u if x == 0) <= 2 ** (d // 2)


def N5_ok(u, d):
    classes = {}
    for c in range(9):
        classes.setdefault(u[c], []).append(CELLS[c])
    for val, cl in classes.items():
        k = bin(val).count("1")
        if len(cl) >= 2 and k > d - 2:
            return False
        if val != 0 and len(cl) >= 3:
            # every three must be concurrent: impossible for 4 or more; for 3 the set must be a progression
            if len(cl) >= 4 or frozenset(cl) not in PROGS:
                return False
        for tri in itertools.combinations(cl, 3):
            if frozenset(tri) in PROGS and k > d - 4:
                return False
    return True


def N6_ok(multiset, d):
    for ln in OTHER_LINES:
        on = SP_ON[ln]
        if sum(1 for tid in multiset if TYPE_SP[tid] is not None and TYPE_SP[tid] in on) > d:
            return False
    return True


def N7_ok(multiset, d):
    cnt = {}
    for tid in multiset:
        if TYPE_SP[tid] is not None:
            cnt[TYPE_SP[tid]] = cnt.get(TYPE_SP[tid], 0) + 1
    return sum(n * (n - 1) // 2 for n in cnt.values()) <= (d - 1) * (d - 2) // 2


def canon(multiset):
    return min(tuple(sorted(img[t] for t in multiset)) for img in D4_ON_TYPES)


def enumerate_configs(d):
    """All configurations (canonical forms) satisfying N1-N3 with (b, r) a target.  The rows of the b x 9 incidence
    matrix and the all-ones vector span a space W of dimension r + 1 <= 4 (affine rank r of the columns); so the
    types are drawn from W.  W is enumerated as the span of 1 and r types."""
    found = {}
    for (b, r), g in TARGETS.items():
        seen_W = set()
        for gens in itertools.combinations(range(len(TYPES)), r):
            W = {0}
            for gid in gens:
                W |= {w ^ TMASK[gid] for w in W}
            W |= {w ^ ONES for w in W}
            if len(W) != 2 ** (r + 1):
                continue
            key = frozenset(W)
            if key in seen_W:
                continue
            seen_W.add(key)
            avail = [tid for tid in range(len(TYPES)) if TMASK[tid] in W]
            # multisets of size b from avail whose types span W together with 1
            for ms in itertools.combinations_with_replacement(avail, b):
                cnt = [0] * 9
                ok = True
                for tid in ms:
                    m = TMASK[tid]
                    for c in range(9):
                        if m >> c & 1:
                            cnt[c] += 1
                            if cnt[c] > d:
                                ok = False
                    if not ok:
                        break
                if not ok or any((x - d) % 2 for x in cnt):
                    continue
                if f2rank([ONES] + [TMASK[t] for t in ms]) != r + 1:
                    continue
                u = u_vectors(ms)
                if affine_rank(u) != r:
                    continue
                if not N2_ok(ms, u, d) or not N3_ok(u, d):
                    continue
                cf = canon(ms)
                found[cf] = (b, r, g)
    return found


def main():
    ds = [int(x) for x in sys.argv[1:]] or [2, 3, 4, 5]
    print("Written by an AI model (Claude, w3), not read by a person. enum_configs.py")
    print("special points: %d; lines through >= 2 special points: %d (of which %d cell lines, %d others)" %
          (len(SPECIAL), len(LINES2), len(LINES2 & CELL_LINES), len(OTHER_LINES)))
    for d in ds:
        found = enumerate_configs(d)
        lem = {cf: v for cf, v in found.items()
               if N5_ok(u_vectors(cf), d) and N6_ok(cf, d) and N7_ok(cf, d)}
        def tally(dct):
            t = {}
            for v in dct.values():
                t[v] = t.get(v, 0) + 1
            return dict(sorted(t.items()))
        print("d = %d: without lemmas (N1-N3): %d  %s" % (d, len(found), tally(found)))
        print("        with N1-N7:             %d  %s" % (len(lem), tally(lem)))
        n5only = {cf: v for cf, v in found.items() if N5_ok(u_vectors(cf), d)}
        print("        with N1-N3 and N5 only: %d  %s" % (len(n5only), tally(n5only)))
        for cf, v in sorted(lem.items(), key=lambda x: x[1]):
            if d <= 3 or v[2] != 3:
                print("          ", v, [sorted(TYPES[t]) for t in cf])
        sys.stdout.flush()


if __name__ == "__main__":
    main()
