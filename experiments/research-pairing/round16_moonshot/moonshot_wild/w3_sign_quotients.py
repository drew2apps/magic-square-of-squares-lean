"""Written by an AI model, not read by a person.

W-3: the quotients of the surface V of 3x3 magic squares of squares by groups of sign changes, as abelian covers
of the plane P^2 = {(E : alpha : beta)} branched on the nine lines L_(i,j) = E + i*alpha + j*beta.

A subgroup H of the sign-change group (Z/2)^9 / (+-1) corresponds to its annihilator W, a linear code of length 9
all of whose words have even weight: X_W = V/H is the normalisation of the cover of P^2 obtained by adjoining the
square roots of prod_{i in supp(w)} L_i, w in W.  For the double plane of a word of weight 2k the branch curve has
only ordinary double and triple points (no four of the nine lines are concurrent), so its singularities are rational
double points and p_g = binom(k-1, 2); summing over characters,
        p_g(X_W) = A_6(W) + 3 A_8(W),      q(X_W) = 0,
where A_w is the number of words of weight w (MOONSHOT_WILD.md, W-3).  Numerically K = pi^*((s/2 - 3) H), s = the
size of the support of W, and K^2 = 2^dim(W) (s/2 - 3)^2 on the normal cover; the cover has only rational double
points unless at some triple point X the restriction of W to X is exactly the even-weight code of X (then the point
is a quotient singularity of type (1/4)(1,1) and the statement about K is for the singular model only).

This script (1) checks the formula against known values: V itself (p_g = 111) and the coordinate projections to
5, 6, 7, 8 cells; (2) enumerates ALL codes W with p_g = 0 (every non-zero word of weight 2 or 4), up to the group D4
of symmetries of the grid, with dimension, support size, K^2 and the singularity flag; (3) counts the codes with
p_g = 1 that consist of one word of weight 6 (the K3 double planes) up to D4.

Run from the repository root:  python3 -I experiments/research-pairing/moonshot_wild/w3_sign_quotients.py
Standard library only.  Run time: about 1 minute.  Deterministic.  Last line "# matches" or "# DIFFERS".
"""
from itertools import combinations
from fractions import Fraction

PTS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
IDX = {p: n for n, p in enumerate(PTS)}


def collinear(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0]) == 0


TRIPLES = [(a, b, c) for a, b, c in combinations(range(9), 3) if collinear(PTS[a], PTS[b], PTS[c])]
WT = [bin(x).count("1") for x in range(512)]
EVEN = [x for x in range(1, 512) if WT[x] % 2 == 0]

# D4 acting on the grid
def d4():
    mats = []
    for a, b, c, d in ((1, 0, 0, 1), (0, -1, 1, 0), (-1, 0, 0, -1), (0, 1, -1, 0),
                       (1, 0, 0, -1), (-1, 0, 0, 1), (0, 1, 1, 0), (0, -1, -1, 0)):
        perm = [IDX[(a * i + b * j, c * i + d * j)] for (i, j) in PTS]
        mats.append(perm)
    return mats


D4 = d4()


def act(perm, w):
    r = 0
    for n in range(9):
        if w >> n & 1:
            r |= 1 << perm[n]
    return r


def span(gens):
    S = {0}
    for g in gens:
        if g not in S:
            S |= {x ^ g for x in S}
    return frozenset(S)


def pg(W):
    return sum(1 for w in W if WT[w] == 6) + 3 * sum(1 for w in W if WT[w] == 8)


def support(W):
    s = 0
    for w in W:
        s |= w
    return s


def canonical(W):
    """True iff at no triple point the restriction of W is exactly the even-weight code of that point"""
    for X in TRIPLES:
        res = set()
        for w in W:
            res.add(tuple(w >> n & 1 for n in X))
        if res == {(0, 0, 0), (1, 1, 0), (1, 0, 1), (0, 1, 1)}:
            return False
    return True


def orbit_rep(W):
    best = None
    for perm in D4:
        img = tuple(sorted(act(perm, w) for w in W))
        if best is None or img < best:
            best = img
    return best


def main():
    out = []
    P = out.append
    ok = True
    P("triple points: %d" % len(TRIPLES))
    # (1) checks of the p_g formula
    full = span(EVEN)
    P("full even code: dim %d, p_g = %d (V: complete intersection of 6 quadrics in P^8, h^0(O(3)) - 6*9 = 111)"
      % (len(full).bit_length() - 1, pg(full)))
    ok &= pg(full) == 111
    expect = {5: 0, 6: 1, 7: 7, 8: 31}
    for size in (5, 6, 7, 8):
        vals = set()
        for T in combinations(range(9), size):
            mask = sum(1 << n for n in T)
            W = frozenset(w for w in full if w & ~mask == 0)
            vals.add(pg(W))
        P("coordinate projection to %d cells (intersection of %d quadrics in P^%d): p_g values %s (expected %d)"
          % (size, size - 3, size - 1, sorted(vals), expect[size]))
        ok &= vals == {expect[size]}
    # (2) all codes with p_g = 0
    low = [w for w in EVEN if WT[w] <= 4]
    level = {frozenset({0})}
    allcodes = set(level)
    while level:
        nxt = set()
        for W in level:
            for v in low:
                if v in W:
                    continue
                if all(WT[v ^ x] <= 4 for x in W):
                    nxt.add(W | frozenset(v ^ x for x in W))
        nxt -= allcodes
        allcodes |= nxt
        level = nxt
    allcodes.discard(frozenset({0}))
    P("")
    P("codes with p_g = 0 (all non-zero words of weight 2 or 4): %d" % len(allcodes))
    orbs = {}
    for W in allcodes:
        orbs.setdefault(orbit_rep(W), W)
    P("orbits under D4: %d" % len(orbs))
    maximal = [W for W in allcodes if not any(W < W2 for W2 in allcodes)]
    maxorbs = {}
    for W in maximal:
        maxorbs.setdefault(orbit_rep(W), W)
    table = {}
    for rep, W in orbs.items():
        k = len(W).bit_length() - 1
        s = WT[support(W)]
        key = (s, k, canonical(W))
        table[key] = table.get(key, 0) + 1
    P("support size s | dim k | only rational double points | K^2 on the normal cover = 2^k (s/2-3)^2 | sign of K "
      "| number of D4-orbits")
    for (s, k, can) in sorted(table):
        K2 = Fraction(2 ** k) * (Fraction(s, 2) - 3) ** 2
        sign = "K < 0 (rational)" if s < 6 else ("K = 0 numerically" if s == 6 else "K > 0")
        P("  s = %d | k = %d | %s | K^2 = %s | %s | %d" % (s, k, "yes" if can else "no", K2, sign, table[(s, k, can)]))
    P("maximal codes with p_g = 0: %d, in %d D4-orbits" % (len(maximal), len(maxorbs)))
    gt = [(rep, W) for rep, W in orbs.items() if WT[support(W)] >= 7]
    P("codes with p_g = 0 and support of size >= 7 (K > 0 on the normal cover): %d D4-orbits" % len(gt))
    ncamp = 0
    tally = {}
    for rep, W in sorted(gt):
        k = len(W).bit_length() - 1
        s = WT[support(W)]
        wts = tuple(sorted(WT[w] for w in W if w))
        can = canonical(W)
        if s == 7 and k == 3 and can:
            ncamp += 1
        key = (s, k, wts, can)
        tally[key] = tally.get(key, 0) + 1
    for (s, k, wts, can), n in sorted(tally.items()):
        P("  s = %d k = %d weights %s rational double points only: %s: %d orbits"
          % (s, k, list(wts), "yes" if can else "no", n))
    P("of these, (Z/2)^3-covers branched on 7 lines with rational double points only (p_g = q = 0, K^2 = 2: the "
      "invariants of a numerical Campedelli surface): %d orbits" % ncamp)
    # (3) K3 double planes
    six = {}
    for w in EVEN:
        if WT[w] == 6:
            six.setdefault(orbit_rep(frozenset({0, w})), w)
    P("")
    P("words of weight 6 (double planes branched on six lines, K3 with rational double points): %d, in %d D4-orbits"
      % (sum(1 for w in EVEN if WT[w] == 6), len(six)))
    ok &= sum(1 for w in EVEN if WT[w] == 6) == 84
    P("# matches" if ok else "# DIFFERS")
    print("\n".join(out))


if __name__ == "__main__":
    main()
