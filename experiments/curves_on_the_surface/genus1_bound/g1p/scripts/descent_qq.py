"""Written by an AI model (g1p), not read by a person.

An independent complete 2-descent (pure Python, integers only, no PARI, no sympy) for the congruent-number curves
    E_d: y^2 = x^3 - d^2 x = x (x - d) (x + d),
used for d = 1 (the Jacobian of the 16 centre curves; its twist by -1 is itself), with controls.

Method (Silverman, AEC, Prop. X.1.4, full 2-torsion; quoted, not re-proved): the map
    E(Q)/2E(Q) -> (Q*/Q*^2)^2,  P = (x, y) -> (x - e1, x - e2),  e1 = 0, e2 = d, e3 = -d
(with the usual values at the 2-torsion points) is injective, its image lies in the pairs (b1, b2) of squarefree
integers supported on S = {-1} u {p | 2d}, and (b1, b2) is in the image only if the curve
    D(b1,b2):  b1 Z1^2 - b2 Z2^2 = (e2 - e1) W^2,   b1 Z1^2 - b1 b2 Z3^2 = (e3 - e1) W^2
has points over R and over Q_p for every p in S (that set is the 2-Selmer group Sel2).  Since E(Q)[2] = (Z/2)^2,
    #E(Q)/2E(Q) = 4 * 2^rank,   so   rank <= log2(#Sel2) - 2.
Exact certificates used here:
  * R: (b1, b2) passes iff some real X has X b1 >= 0, (X - d) b2 >= 0, (X + d) b1 b2 >= 0 (X = b1 Z1^2 / W^2),
    tested at the finitely many sign intervals cut by 0, +-d (exact);
  * Q_p: a primitive Z_p-point reduces to a primitive solution modulo p^k for every k; so "no primitive solution
    modulo p^k" (exhaustive tree search, level by level) proves that D(b1,b2)(Q_p) is empty.  A pair that survives
    to level KMAX is kept (so the kept set is an upper bound for Sel2; the bound is what the rank statement uses).
Lower bound: the images of the four 2-torsion points (computed by the formula) are in the image, so the kept set
contains them; if kept = these 4, then Sel2 = E[2]-image and rank E_d(Q) = 0.
Controls: d = 1, 2, 3 (not congruent numbers: rank 0) and d = 5 (congruent: rank 1, so the kept set must
have at least 8 elements); compared with the classical status of d as a congruent number (quoted).
Run:  python3 -I descent_qq.py      (seconds)
"""
import itertools
import math

KMAX = {2: 6}          # depth of the 2-adic tree search; odd primes use 3


def sqfree(n):
    s = -1 if n < 0 else 1
    n = abs(n)
    r = 1
    p = 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e % 2:
            r *= p
        p += 1
    return s * r * n


def primes_of(n):
    n = abs(n)
    ps = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            ps.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        ps.append(n)
    return ps


def real_ok(b1, b2, d):
    pts = sorted({0, d, -d})
    cands = [pts[0] - 1, pts[-1] + 1] + pts + [(pts[k] + pts[k + 1]) / 2 for k in range(len(pts) - 1)]
    return any(X * b1 >= 0 and (X - d) * b2 >= 0 and (X + d) * b1 * b2 >= 0 for X in cands)


def padic_ok(b1, b2, d, p, kmax):
    """False if D(b1,b2) has no primitive solution mod p^k for some k <= kmax (a proof of Q_p-insolubility)."""
    A = (b1, -b2, 0, -d)          # b1 Z1^2 - b2 Z2^2 - d W^2
    B = (b1, 0, -b1 * b2, d)      # b1 Z1^2 - b1 b2 Z3^2 + d W^2
    F = lambda v, C, m: sum(C[i] * v[i] * v[i] for i in range(4)) % m
    level = [v for v in itertools.product(range(p), repeat=4) if any(v) and F(v, A, p) == 0 and F(v, B, p) == 0]
    if not level:
        return False, 1
    pk = p
    for k in range(2, kmax + 1):
        new = []
        pk1 = pk * p
        for v in level:
            for dv in itertools.product(range(p), repeat=4):
                w = tuple(v[i] + pk * dv[i] for i in range(4))
                if F(w, A, pk1) == 0 and F(w, B, pk1) == 0:
                    new.append(w)
        if not new:
            return False, k
        # keep the search small: two solutions congruent mod p^(k-1) at every coordinate give the same subtree
        # only up to the lift, so no pruning is done (exhaustive); sizes are printed
        level = new
        pk = pk1
    return True, kmax


def descent(d):
    S = [-1] + primes_of(2 * d)
    gens = S
    group = set()
    for bits in itertools.product((0, 1), repeat=len(gens)):
        b = 1
        for g, e in zip(gens, bits):
            if e:
                b *= g
        group.add(sqfree(b))
    group = sorted(group)
    e1, e2, e3 = 0, d, -d
    tors = {(1, 1),
            (sqfree((e1 - e2) * (e1 - e3)), sqfree(e1 - e2)),
            (sqfree(e2 - e1), sqfree((e2 - e1) * (e2 - e3))),
            (sqfree(e3 - e1), sqfree(e3 - e2))}
    kept = []
    why = {}
    for b1 in group:
        for b2 in group:
            if not real_ok(b1, b2, d):
                why[(b1, b2)] = 'R'
                continue
            dead = None
            for p in [q for q in S if q > 0]:
                okp, lev = padic_ok(b1, b2, d, p, KMAX.get(p, 3))
                if not okp:
                    dead = 'Q_%d (no primitive solution mod %d^%d)' % (p, p, lev)
                    break
            if dead:
                why[(b1, b2)] = dead
            else:
                kept.append((b1, b2))
    return group, tors, kept, why


CONGRUENT = {1: False, 2: False, 3: False, 5: True, 6: True, 7: True}   # classical (Fermat for 1; tables)
allok = True
for d in (1, 2, 3, 5):
    group, tors, kept, why = descent(d)
    rank_ub = int(math.log2(len(kept))) - 2
    tors_in = tors <= set(kept)
    if CONGRUENT[d]:
        ok = tors_in and len(kept) >= 8
    else:
        ok = tors_in and set(kept) == tors
    allok &= ok
    print('d = %d: |Q(S,2)|^2 = %d pairs; kept (upper bound for Sel2) = %d; torsion image %s contained: %s; '
          'rank <= %d; congruent number (classical): %s; consistent: %s'
          % (d, len(group)**2, len(kept), sorted(tors), tors_in, rank_ub, CONGRUENT[d], ok))
    if d == 1:
        for k in sorted(why):
            print('   d = 1: (%d, %d) excluded at %s' % (k[0], k[1], why[k]))
        print('   d = 1: kept %s' % sorted(kept))
print('# matches' if allok else '# DIFFERS')
