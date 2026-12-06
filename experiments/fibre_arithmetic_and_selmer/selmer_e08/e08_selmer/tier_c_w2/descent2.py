# Written by an AI model (Claude), 4 Dec 2026; not read by a person.
# A complete 2-descent for an elliptic curve with full rational 2-torsion,
#     E : y^2 = (x - e1)(x - e2)(x - e3),   e1, e2, e3 distinct integers,
# written from PROOF.md section 2 ("the generic algorithm"), independent of the
# repository's selm.py.
#
# Local images W_v (v in S = {real place, 2, odd primes dividing the e_i - e_j}) are
# computed exactly and *certified*: explicit Q_v-points are found (each one checked by
# an exact local-square test, Hensel), their images span a subgroup, and the search
# stops only when that subgroup has the known order |E(Q_v)/2E(Q_v)| (2 for the real
# place with three real roots, 4 for odd p, 8 for p = 2). Since the descent map is an
# injective homomorphism on E(Q_v)/2E(Q_v), a span of that order IS the image.
# If the order is not reached the place is reported as undetermined (never guessed).
#
# The 2-Selmer group is then the kernel of an F_2-linear map on Q(S,2)^2.
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from fractions import Fraction
import random
from arith import factor, sqclass, is_local_square, val


def descent_image(x, e):
    """delta(P) = (x - e1, x - e2) mod squares, as a pair of rationals, for the
    affine point with abscissa x; special values at the 2-torsion points."""
    e1, e2, e3 = e
    if x == e1:
        return ((e1 - e2) * (e1 - e3), e1 - e2)
    if x == e2:
        return (e2 - e1, (e2 - e1) * (e2 - e3))
    return (x - e1, x - e2)


def f_of(x, e):
    return (x - e[0]) * (x - e[1]) * (x - e[2])


class Span:
    """Subspace of F_2^k kept in reduced row-echelon form (as int bitmasks)."""

    def __init__(self, k):
        self.k = k
        self.rows = {}  # pivot bit -> row

    def reduce(self, v):
        for piv in sorted(self.rows, reverse=True):
            if v >> piv & 1:
                v ^= self.rows[piv]
        return v

    def add(self, v):
        v = self.reduce(v)
        if v:
            piv = v.bit_length() - 1
            for q in list(self.rows):
                if self.rows[q] >> piv & 1:
                    self.rows[q] ^= v
            self.rows[piv] = v
            return True
        return False

    def dim(self):
        return len(self.rows)

    def elements(self):
        basis = list(self.rows.values())
        out = set()
        for mask in range(1 << len(basis)):
            w = 0
            for i, b in enumerate(basis):
                if mask >> i & 1:
                    w ^= b
            out.add(w)
        return out


def bits_to_int(bits):
    v = 0
    for i, b in enumerate(bits):
        v |= (b & 1) << i
    return v


def local_vec(pair, p):
    """Concatenate the local classes of (d1, d2) into one bit vector."""
    c1 = sqclass(pair[0], p)
    c2 = sqclass(pair[1], p)
    return bits_to_int(c1 + c2)


def target_dim(p):
    # log2 |E(Q_v)/2E(Q_v)| for a curve with full 2-torsion over Q_v (tier E fact,
    # PROOF.md (T3)): real place with Delta > 0: 1; odd p: 2; p = 2: 3.
    return {0: 1, 2: 3}.get(p, 2)


def local_image(e, p, rng, max_tries=20000):
    """Certified local image W_p as a Span over F_2^(2k), plus the list of witness
    abscissas. p = 0 means the real place."""
    k = 1 if p == 0 else (3 if p == 2 else 2)
    W = Span(2 * k)
    wit = []
    tgt = target_dim(p)

    def try_x(x):
        x = Fraction(x)
        if x in e:
            if x == e[2]:
                return  # (e3, 0): its image is the sum of the other two
            img = descent_image(x, e)
        else:
            fx = f_of(x, e)
            if not is_local_square(fx, p):
                return
            img = descent_image(x, e)
        if W.add(local_vec(img, p)):
            wit.append(x)

    for x in e:
        try_x(x)
    if p == 0:
        r = sorted(e)
        try_x(Fraction(r[0] + r[1], 2))
        try_x(Fraction(r[2] + 1))
        assert W.dim() == tgt, ("real place", e)
        return W, wit
    # maximal valuation of differences guides the search depth
    vmax = max(val(e[i] - e[j], p) for i in range(3) for j in range(i + 1, 3))
    J = 2 * vmax + 8
    tries = 0
    while W.dim() < tgt and tries < max_tries:
        tries += 1
        mode = rng.randrange(3)
        if mode == 0:  # near a root
            i = rng.randrange(3)
            j = rng.randrange(0, J)
            t = rng.randrange(1, 4 * p * p + 64)
            x = Fraction(e[i]) + Fraction(p) ** j * t * rng.choice((1, -1))
        elif mode == 1:  # large x (negative valuation)
            j = rng.randrange(1, 4)
            t = rng.randrange(1, 4 * p * p + 64)
            x = Fraction(t * rng.choice((1, -1)), p ** (2 * j - rng.randrange(2)))
        else:  # random integer
            x = Fraction(rng.randrange(-p ** (vmax + 3), p ** (vmax + 3)))
        try_x(x)
    if W.dim() < tgt:
        return None, wit
    return W, wit


def bad_primes(e):
    d = (e[0] - e[1]) * (e[0] - e[2]) * (e[1] - e[2])
    return sorted(set([2]) | set(factor(d)))


def selmer(e, seed=1):
    """Return (dim Sel_2, info) for y^2 = (x-e1)(x-e2)(x-e3) over Q.
    info['W'][p] = set of local image vectors; None if undetermined."""
    e = tuple(Fraction(x) for x in e)
    assert all(x.denominator == 1 for x in e) and len(set(e)) == 3
    rng = random.Random(seed)
    S = bad_primes(e)
    gens = [-1] + S                      # basis of Q(S,2)
    n = len(gens)
    places = [0] + S
    equations = []                       # each is a bitmask over 2n unknowns
    Wd = {}
    for p in places:
        W, wit = local_image(e, p, rng)
        if W is None:
            return None, {"undetermined": p}
        Wd[p] = W
        k = 1 if p == 0 else (3 if p == 2 else 2)
        # annihilator of W in (F_2^{2k})^*: all phi with phi(w) = 0 for w in W
        elems = W.elements()
        ann = Span(2 * k)
        for phi in range(1, 1 << (2 * k)):
            if all(bin(phi & w).count("1") % 2 == 0 for w in elems):
                ann.add(phi)
        # residue map: unknown j (0..n-1: d1 exponent of gens[j]; n..2n-1: d2)
        cols = []
        for j in range(2 * n):
            g = gens[j % n]
            c = bits_to_int(sqclass(g, p))
            if j >= n:
                c <<= k
            cols.append(c)
        for phi in ann.rows.values():
            eq = 0
            for j in range(2 * n):
                if bin(phi & cols[j]).count("1") % 2:
                    eq |= 1 << j
            equations.append(eq)
    E = Span(2 * n)
    for q in equations:
        E.add(q)
    dim = 2 * n - E.dim()
    return dim, {"S": S, "W": {p: Wd[p].elements() for p in Wd}, "gens": gens}
