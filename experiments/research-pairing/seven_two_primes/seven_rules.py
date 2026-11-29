"""Written by an AI model, not read by a person.

Applies the inequalities of SEVEN_TWO_PRIMES.md (Lemma A = factorised first step, Lemma B = second step,
Theorem M = side families) to every support of the one-relation problem with e = p^k q^l, k, l <= KMAX.

Run from the repository root (15 s for "6 6", 1 s for "16 1" and for "10 2"):
    python3 -I experiments/research-pairing/seven_two_primes/seven_rules.py [KMAX [LMAX]]

A support is three vectors (alpha, beta) modulo sign (alpha >= 0; beta > 0 if alpha = 0) with max alpha = k,
max |beta| = l; a sign pattern is (eps_a, eps_b, eps_c) modulo a global sign (4 patterns).  The relation is
sum_x eps_x (G_x^2 - conj G_x^2) = 0, G_x^2 = pi^{2(k+al)} pibar^{2(k-al)} sigma^{2(l+be)} sigmabar^{2(l-be)}.

For each (support, sign pattern) the script derives linear inequalities in P = log p, Q = log q:
  A  (first step at pi, two terms of pi-valuation 0, next valuation a1):  pi^{a1} divides Re or Im of sigma^{2u};
     Re(sigma^{2u}) = (A-B)(A+B), Im(sigma^{2u}) = 2AB with sigma^u = A+Bi, and for u even A = (A'-B')(A'+B'),
     B = 2A'B'; the factors are pairwise coprime up to 2, so p^{a1} divides one factor:
         a1 P <= u/2 Q + log sqrt2   (Re),     a1 P <= u/2 Q  (Im, u odd),     a1 P <= u/4 Q + log sqrt2  (Im, u even).
  B  (second step: two terms of valuation 0, one of valuation a1, next valuation a2): the three terms, divided by
     their common monomial D, give a non-zero Gaussian integer of absolute value <= 3 e^2/|D| divisible by pi^{a2}.
  X  (three terms of valuation 0 at sigma, the "sigma-side" family): U = mu sigma^{4l}; Theorem M gives |mu| >= 3,
     so q^{2l} < p^{2k}  (and the mirror at pi).
  M  (side families only): the content rule of Theorem M, computed by contents.py: the sign pattern is closed
     if gcd(P, Pstar) = 1 and every possible content of U is a perfect square.
and the same at sigma with the primes exchanged.  With P, Q >= log 5 and max(P, Q) >= log 13 this is a polygon:
  CLOSED   the polygon is empty (with a margin 1e-9): no solution for these exponents, any primes;
  BOUNDED  the polygon is bounded: finitely many (p, q), all listed and tested exactly here;
  OPEN     the polygon is unbounded.
The old rules C, L, F, I, P, Q, E of SUNIT_R2.md are recomputed with the same code as s2_patterns.py to identify
the 1654 supports (k, l <= 6) that were open there.

Printed: counts only (no PARI).  Last line: # matches if the internal checks hold, else # DIFFERS.
"""
import sys
import itertools
from math import log, gcd, exp
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "sunit_r2"))
from s2lib import half_plane  # noqa: E402
import s7lib  # noqa: E402
import contents  # noqa: E402

KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 6
LMAX = int(sys.argv[2]) if len(sys.argv) > 2 else KMAX
L5, L13, LS2, L3 = log(5), log(13), log(2) / 2, log(3)
EPS = 1e-9


# ---------- the old rules (copied logic of sunit_r2/s2_patterns.py) ----------
def rule_L(vs):
    a, b, c = vs
    for sb in (1, -1):
        for sc in (1, -1):
            if (a[0] + sb * b[0] + sc * c[0], a[1] + sb * b[1] + sc * c[1]) == (0, 0):
                return True
    return False


def rule_F(vs):
    for i, j, k in itertools.permutations(range(3)):
        if i > j:
            continue
        for s in (1, -1):
            w = (vs[i][0] + s * vs[j][0], vs[i][1] + s * vs[j][1])
            for t in (2, -2):
                if w == (t * vs[k][0], t * vs[k][1]):
                    return True
    return False


def axis_status(K, al):
    fr = Fraction(2 * K, al)
    N, D = fr.numerator, fr.denominator
    same = "O" if (N % 2 == 1 and D % 2 == 1 and ((N - D) % 32 == 0 or (N + D) % 32 == 0)) else "P"
    if (al // gcd(K, al)) % 2 == 1:
        cross = "Q"
    elif (K, al) == (3, 2):
        cross = "E"
    else:
        cross = "O"
    return same, cross


def old_classify(vs, k, l):
    """(shape, a, b, c, status): status as in s2_patterns.py; for 2a a pair (sin-cos, cos-sin)."""
    na = sum(1 for v in vs if v[0] == k)
    nb = sum(1 for v in vs if abs(v[1]) == l)
    if na < 2 or nb < 2:
        return "-", None, "U"
    if len(set(vs)) < 3:
        return "2c", None, "C"
    corners = [v for v in vs if v[0] == k and abs(v[1]) == l]
    if len(corners) == 2:
        shape = "2a"
        c = [v for v in vs if v not in corners][0]
        abc = (corners[0], corners[1], c)
    else:
        b = [v for v in vs if v[0] == k and abs(v[1]) < l][0]
        c = [v for v in vs if v[0] < k and abs(v[1]) == l][0]
        shape = "2b"
        abc = (corners[0], b, c)
    if rule_L(vs):
        return shape, abc, "L"
    if rule_F(vs):
        return shape, abc, "F"
    if shape == "2b":
        a, b, c = abc
        g = k - c[0]
        u = abs(a[1] - b[1])
        h = l - abs(b[1])
        ca = c[0] if c[1] == a[1] else -c[0]
        u2 = abs(a[0] - ca)
        return shape, abc, ("I" if 4 * g * h >= u * u2 else "O")
    c = abc[2]
    if c[1] == 0:
        same, cross = axis_status(k, c[0])
        return shape, abc, same + cross
    if c[0] == 0:
        cross, same = axis_status(l, c[1])
        return shape, abc, same + cross
    return shape, abc, "OO"


# ---------- the new inequalities ----------
def terms(k, l, vecs, eps):
    """The six terms of the relation: (coefficient, (a, b, c, d)) for pi^a pibar^b sigma^c sigmabar^d."""
    out = []
    for (al, be), e in zip(vecs, eps):
        out.append((e, (2 * (k + al), 2 * (k - al), 2 * (l + be), 2 * (l - be))))
        out.append((-e, (2 * (k - al), 2 * (k + al), 2 * (l - be), 2 * (l + be))))
    return out


def step_inequalities(k, l, vecs, eps, prime):
    """Inequalities from the place `prime` (0: pi, 1: sigma), as tuples (cP, cQ, c): cP*P + cQ*Q <= c.

    Also returns a tag list saying which lemma produced each.
    """
    ts = terms(k, l, vecs, eps)
    vi = 0 if prime == 0 else 2          # index of the valuation exponent (pi or sigma)
    oth = (2, 3) if prime == 0 else (0, 1)   # the other prime's exponents
    own = (0, 1) if prime == 0 else (2, 3)
    levels = sorted(set(t[1][vi] for t in ts))
    L0 = [t for t in ts if t[1][vi] == levels[0]]
    assert levels[0] == 0
    ineqs = []

    def coef(ownc, othc, c):
        return (ownc, -othc, c) if prime == 0 else (-othc, ownc, c)

    if len(L0) == 2:
        a1 = levels[1]
        (e1, m1), (e2, m2) = L0
        # after removing the common monomial the two terms are X^N and Xbar^N in the other prime
        N = abs(m1[oth[0]] - m2[oth[0]])
        assert N == abs(m1[oth[1]] - m2[oth[1]]) and N % 2 == 0 and N > 0
        assert m1[own[1]] == m2[own[1]]
        u = N // 2
        if e1 == e2:      # Re(X^{2u}) = (A-B)(A+B), |A +- B| <= sqrt2 |X|^u
            ineqs.append((coef(a1, Fraction(u, 2), LS2), "A-Re"))
        elif u % 2 == 1:  # Im(X^{2u}) = 2AB, |A|, |B| <= |X|^u
            ineqs.append((coef(a1, Fraction(u, 2), 0.0), "A-Im-odd"))
        else:             # u even: A = (A'-B')(A'+B'), B = 2A'B'
            ineqs.append((coef(a1, Fraction(u, 4), LS2), "A-Im-even"))
        L1 = [t for t in ts if t[1][vi] == a1]
        if len(L1) == 1 and len(levels) > 2:
            a2 = levels[2]
            three = L0 + L1
            # common monomial D of the three terms in the variables other than the prime itself
            dmin = [min(t[1][j] for t in three) for j in range(4)]
            dmin[vi] = 0
            degown = dmin[own[0]] + dmin[own[1]]
            degoth = dmin[oth[0]] + dmin[oth[1]]
            ex_own = 2 * (k if prime == 0 else l)
            ex_oth = 2 * (l if prime == 0 else k)
            # |M| <= 3 * own^{ex_own - degown/2} * oth^{ex_oth - degoth/2}; own^{a2/2} <= |M|
            ineqs.append((coef(Fraction(a2, 2) - (ex_own - Fraction(degown, 2)), ex_oth - Fraction(degoth, 2), L3), "B"))
    elif len(L0) == 3:
        # side family at this prime: (other)^{...} identity; Theorem M: own^{2*exp} < oth^{2*exp}
        ex_own = 2 * (k if prime == 0 else l)
        ex_oth = 2 * (l if prime == 0 else k)
        ineqs.append((coef(ex_own, ex_oth, 0.0), "X-M"))
    else:
        raise AssertionError("step U violated")
    return ineqs


_vcache = {}


def side_normal_form(k, l, vecs, eps):
    """For a side support: (which, K, AL, e1, e3) with U = e1 X^{4K} + Xbar^{4K} + e3 X^{2(K+AL)} Xbar^{2(K-AL)}.

    which = 1: three terms of sigma-valuation 0 (sigma-side, X = pi or pibar, K = k);
    which = 0: three terms of pi-valuation 0 (pi-side, X = sigma or sigmabar, K = l).  None if not a side support.
    """
    ts = terms(k, l, vecs, eps)
    for prime in (0, 1):
        vi = 0 if prime == 0 else 2
        oth = (2, 3) if prime == 0 else (0, 1)
        L0 = [t for t in ts if t[1][vi] == 0]
        if len(L0) != 3:
            continue
        K = l if prime == 0 else k
        pure1 = [t for t in L0 if t[1][oth[0]] == 4 * K]
        pure2 = [t for t in L0 if t[1][oth[1]] == 4 * K]
        mixed = [t for t in L0 if t not in pure1 and t not in pure2]
        assert len(pure1) == 1 and len(pure2) == 1 and len(mixed) == 1
        a, b = mixed[0][1][oth[0]], mixed[0][1][oth[1]]
        assert a + b == 4 * K and a != b and (a - b) % 4 == 0
        if a > b:
            cf, cs = pure1[0][0], pure2[0][0]
        else:
            cf, cs = pure2[0][0], pure1[0][0]
        AL = abs(a - b) // 4
        return prime, K, AL, cf * cs, mixed[0][0] * cs
    return None


def content_verdict(K, AL, e1, e3):
    key = (K, AL, e1, e3)
    if key not in _vcache:
        v, conts, G, sqf, res, vals = contents.verdict(K, AL, e1, e3)
        _vcache[key] = (v, conts, G.degree())
    return _vcache[key]


def feasible_region(cons):
    """cons: list of (cP, cQ, c) meaning cP*P + cQ*Q <= c.  Returns (status, Pmax, Qmax)."""
    best = None
    for extra in ((-1.0, 0.0, -L13), (0.0, -1.0, -L13)):
        cs = [(float(a), float(b), float(c)) for a, b, c in cons] + [(-1.0, 0.0, -L5), (0.0, -1.0, -L5), extra]
        verts = []
        for i in range(len(cs)):
            for j in range(i + 1, len(cs)):
                a1, b1, c1 = cs[i]
                a2, b2, c2 = cs[j]
                det = a1 * b2 - a2 * b1
                if abs(det) < 1e-14:
                    continue
                x = (c1 * b2 - c2 * b1) / det
                y = (a1 * c2 - a2 * c1) / det
                if all(a * x + b * y <= c + EPS for a, b, c in cs):
                    verts.append((x, y))
        if not verts:
            continue
        # recession directions: d >= 0 componentwise with a*dx + b*dy <= 0 for all constraints
        dirs = [(1.0, 0.0), (0.0, 1.0)] + [(abs(b), abs(a)) for a, b, c in cs if a * b < 0]
        unb = any(all(a * dx + b * dy <= 1e-12 for a, b, c in cs) and (dx > 0 or dy > 0) for dx, dy in dirs)
        if unb:
            return "OPEN", None, None
        pm = max(v[0] for v in verts)
        qm = max(v[1] for v in verts)
        best = (max(pm, best[0]) if best else pm, max(qm, best[1]) if best else qm)
    if best is None:
        return "CLOSED", None, None
    return "BOUNDED", best[0], best[1]


def exact_relation_zero(k, l, vecs, eps, pi, sg):
    """Is sum eps_x Im(G_x^2) = 0 for the Gaussian primes pi, sg?  Exact."""
    pb, sb = s7lib.gconj(pi), s7lib.gconj(sg)
    tot = 0
    for (al, be), e in zip(vecs, eps):
        g = s7lib.gmul(s7lib.gmul(s7lib.gpow(pi, 2 * (k + al)), s7lib.gpow(pb, 2 * (k - al))),
                       s7lib.gmul(s7lib.gpow(sg, 2 * (l + be)), s7lib.gpow(sb, 2 * (l - be))))
        tot += e * g[1]
    return tot == 0


def analyse(k, l, abc, eps):
    cons = []
    tags = []
    for prime in (0, 1):
        for c, tag in step_inequalities(k, l, abc, eps, prime):
            cons.append(c)
            tags.append(tag)
    st, pm, qm = feasible_region(cons)
    return st, pm, qm, tags


def canon(vs):
    """Representative of a support under sigma <-> sigmabar (beta -> -beta), vectors modulo sign."""
    def norm(v):
        a, b = v
        if a < 0 or (a == 0 and b < 0):
            a, b = -a, -b
        return (a, b)
    s1 = tuple(sorted(vs))
    s2 = tuple(sorted(norm((v[0], -v[1])) for v in vs))
    return min(s1, s2)


SIGNS = [(1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1)]
ok = True
primes_cache = s7lib.primes_1mod4(200000)
tot = {"old_open": 0, "closed": 0, "bounded_all_checked": 0, "open": 0}
residual = []          # (k, l, abc, list of (eps, status))
finite_checks = 0
finite_hits = 0
finite_skipped = 0
by_type = {}
side_stats = {}
old_needed = 0
bounded_list = []
print("k l | old-open supports | new: closed (all 4 sign patterns) | closed after finite check | still open")
for k in range(1, KMAX + 1):
    for l in range(1, LMAX + 1):
        vecs = half_plane(k, l)
        cnt = [0, 0, 0, 0]
        for vs in itertools.combinations_with_replacement(vecs, 3):
            if max(v[0] for v in vs) != k or max(abs(v[1]) for v in vs) != l:
                continue
            shape, abc, st = old_classify(vs, k, l)
            if shape in ("-", "2c") or "O" not in st:
                continue
            cnt[0] += 1
            a, b, c = abc
            # family name
            if shape == "2b":
                fam = "2b"
            elif c[0] == k:
                fam = "2a pi-side (k, beta)"
            elif abs(c[1]) == l:
                fam = "2a sigma-side (alpha, +-l)"
            elif c[0] == 0 or c[1] == 0:
                fam = "2a axis"
            else:
                fam = "2a interior"
            res = []
            for eps in SIGNS:
                s, pm, qm, tags = analyse(k, l, abc, eps)
                # old rules P, Q, E for the axis types (one type each): used only if the inequalities do not close
                if s != "CLOSED" and shape == "2a" and len(st) == 2:
                    typ = 0 if eps[0] == eps[1] else 1       # 0: sin-cos, 1: cos-sin
                    if st[typ] != "O":
                        old_needed += 1
                        res.append((eps, "CLOSED-old", None))
                        continue
                nf = side_normal_form(k, l, abc, eps)
                if nf is not None and s != "CLOSED":
                    v, conts, dg = content_verdict(nf[1], nf[2], nf[3], nf[4])
                    side_stats[v if s != "CLOSED" else "LP"] = side_stats.get(v, 0) + 1
                    if v == "CLOSED-M":
                        res.append((eps, "CLOSED-M", None))
                        continue
                    note = ("mu in +-%s" % [c for c in conts if c > 1 and not contents.is_square(c)]) if dg == 0 \
                        else "cyclotomic factor of degree %d" % dg
                    res.append((eps, "OPEN-side(%s)" % note, None))
                    continue
                if s == "BOUNDED":
                    # finite exact check of all prime pairs in the bounding box
                    pmax, qmax = exp(pm + 1e-9), exp(qm + 1e-9)
                    if pmax > 200000 or qmax > 200000 or pmax * qmax > 4e7:
                        finite_skipped += 1
                        res.append((eps, "BOUNDED-notchecked(%.3g,%.3g)" % (pmax, qmax), None))
                        continue
                    hit = False
                    for p in primes_cache:
                        if p > pmax:
                            break
                        gp = s7lib.gauss_prime(p)
                        for q in primes_cache:
                            if q > qmax:
                                break
                            if q == p:
                                continue
                            gq = s7lib.gauss_prime(q)
                            finite_checks += 1
                            # both orientations of sigma are covered because the support list contains both
                            if exact_relation_zero(k, l, abc, eps, gp, gq) or \
                                    exact_relation_zero(k, l, abc, eps, gp, s7lib.gconj(gq)):
                                hit = True
                                finite_hits += 1
                    res.append((eps, "CLOSED-finite" if not hit else "SOLUTION", None))
                    bounded_list.append((k, l, abc, eps, int(pmax), int(qmax)))
                else:
                    res.append((eps, s, None))
            stats = [r[1] for r in res]
            d = by_type.setdefault(fam, [0, 0, 0, 0])
            d[0] += 1
            if all(x in ("CLOSED", "CLOSED-old", "CLOSED-M") for x in stats):
                cnt[1] += 1
                d[1] += 1
            elif all(x.startswith("CLOSED") for x in stats):
                cnt[2] += 1
                d[2] += 1
            else:
                cnt[3] += 1
                d[3] += 1
                residual.append((k, l, abc, fam, res))
        tot["old_open"] += cnt[0]
        tot["closed"] += cnt[1]
        tot["bounded_all_checked"] += cnt[2]
        tot["open"] += cnt[3]
        print("%d %d | %4d | %4d | %4d | %4d" % (k, l, cnt[0], cnt[1], cnt[2], cnt[3]))
print("totals (k <= %d, l <= %d): old-open %d; closed by the rules A, B, X, M %d; closed after an exact finite check %d; "
      "still open %d" % (KMAX, LMAX, tot["old_open"], tot["closed"], tot["bounded_all_checked"], tot["open"]))
print("finite exact checks: %d prime pairs tested (two orientations each), solutions %d, bounded cases not "
      "checked (box too large) %d" % (finite_checks, finite_hits, finite_skipped))
print()
print("by family: family | old-open | closed | closed after finite check | still open")
for fam in sorted(by_type):
    d = by_type[fam]
    print("  %-28s | %4d | %4d | %4d | %4d" % (fam, d[0], d[1], d[2], d[3]))
canon_res = {}
for k, l, abc, fam, res in residual:
    canon_res.setdefault((k, l, canon(abc)), (fam, abc, res))
print()
print("still open: %d supports, %d up to sigma <-> sigmabar" % (len(residual), len(canon_res)))
fams = {}
for key, (fam, abc, res) in canon_res.items():
    fams[fam] = fams.get(fam, 0) + 1
print("still open up to sigma <-> sigmabar, by family:", sorted(fams.items()))
out = HERE / ("residual_k%d_l%d.txt" % (KMAX, LMAX))
with open(out, "w") as f:
    f.write("Written by an AI model, not read by a person.\n")
    f.write("Residual supports after seven_rules.py, k <= %d, l <= %d, one representative per sigma <-> sigmabar class.\n" % (KMAX, LMAX))
    f.write("Columns: k l | a b c | family | status of the sign patterns (eps_a, eps_b, eps_c)\n")
    for (k, l, cv) in sorted(canon_res):
        fam, abc, res = canon_res[(k, l, cv)]
        f.write("%d %d | %s %s %s | %s | %s\n" % (k, l, abc[0], abc[1], abc[2], fam,
                                                 "; ".join("%s:%s" % (r[0], r[1]) for r in res)))
print("residual list written to", out.name)
closed_kl = sorted(set((k, l) for k in range(1, KMAX + 1) for l in range(1, LMAX + 1))
                   - set((k, l) for k, l, abc, fam, res in residual))
print("exponent pairs (k, l) with no open support left:", closed_kl)
print("bounded cases (finitely many primes allowed by the inequalities; all tested exactly): %d; those with k + l <= 5:"
      % len(bounded_list))
for (k_, l_, abc_, eps_, pm_, qm_) in bounded_list:
    if k_ + l_ <= 5:
        print("  (k, l) = (%d, %d), support %s, signs %s: p <= %d, q <= %d" % (k_, l_, list(abc_), eps_, pm_, qm_))
print("sign patterns closed only by the old rules P, Q, E of SUNIT_R2 (not by the inequalities):", old_needed)
print("side sign patterns not closed by the inequalities, by verdict of the content rule:", sorted(side_stats.items()))
if finite_hits:
    ok = False
if KMAX == 6 and LMAX == 6 and tot["old_open"] != 1654:
    ok = False
if (2, 1) not in closed_kl or (1, 1) not in closed_kl:
    ok = False
print("# matches" if ok else "# DIFFERS")
