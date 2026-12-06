"""Written by an AI model, not read by a person.

G2B_generic.py: the generic ranks over Q(T) of the curves of the routes V, W, B+, B-, D and of E_mix, by the
criterion of Gusic and Tadic at one specialisation each (as M2_gusic_tadic.py of round 16 does for the chain's
classes).  Run from the repository root:

    python3 -I experiments/research-pairing/round17_rank_one_routes/G2B_generic.py > .../G2B_generic.txt

Quoted criterion (I. Gusic, P. Tadic, arXiv:1409.7189, Theorems 1.1 and 1.3, as quoted in M2_gusic_tadic.py; not
opened again here):
  (1.1) E: y^2 = (x - e1)(x - e2)(x - e3), e_i in Z[t]; if for every nonconstant square-free divisor h in Z[t] of
        (e1-e2)(e1-e3), (e2-e1)(e2-e3) or (e3-e1)(e3-e2) the number h(t0) is not a square in Q, then the
        specialisation homomorphism E(Q(t)) -> E_t0(Q) is injective.
  (1.3) E: y^2 = (x - e1)(x^2 + a x + b) with exactly one rational point of order 2, coefficients in Z[t]: the same
        with the divisors of e1^2 + a e1 + b and of a^2 - 4 b.
For each curve: the irreducible factors in Z[T] of those polynomials; a superset of the divisors (c times the
product of a non-empty set of factors, c in {+-1, +-2, ...} over the primes of the contents); the first pairs
(r, s), T0 = r/s, at which no such h(T0) is a square; PARI's proved upper bound for the rank there (the curve at
the integral ratio is isomorphic over Q to the specialisation); the least such bound over at most NTRY such pairs.
Lower bound: the section of the route has positive canonical height at that specialisation.
For E_mix the model y^2 = x (x - 2 (C^2 - A B))(x - 2 (C^2 + A B)) (A = m^2 - n^2, B = 2 m n, C = m^2 + n^2) is first
compared with the Jacobian of y^2 = F0 L: at three ratios (same isogeny class by ellisomat), and OVER Q(T) (review,
item 2: the two curves are isomorphic over Q(T): equal j and c6'/c6 : c4'/c4 a square in Q(T)), so the upper bound
taken on that model is an upper bound for the curve that carries the sections.  Only PARI's proved upper bounds are
printed (its lower bounds depend on its random state; the lower bound 3 for E_mix comes from the regulator of
explicit points, below).
Needs cypari2.  Nothing printed depends on PARI's random state.  About 10 s.
"""
print('Written by an AI model, not read by a person.')
import sys
from itertools import combinations
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import G2B_lib as G  # noqa: E402
import G2B_routes as RT  # noqa: E402
pari = G.pari
T = pari('T'); x = pari('x')
NTRY = 12
ok = True


def irreducibles(polys):
    fac = {}; primes = {2}
    for f in polys:
        f = pari(f)
        c = pari.content(f)
        for p in pari.factor(pari.numerator(c) * pari.denominator(c))[0]:
            if p > 1:
                primes.add(int(p))
        fa = pari.factor(f / c)
        for i in range(len(fa[0])):
            g = fa[0][i]
            if g.type() == 't_POL' and pari.poldegree(g, T) > 0:
                fac[str(g)] = g
    return list(fac.values()), sorted(primes)


def injective_at(facs, primes, r, s):
    t0 = pari(r) / s
    vals = [pari.subst(g, T, t0) for g in facs]
    if any(v == 0 for v in vals):
        return False
    consts = [1]
    for p in primes:
        consts += [c * p for c in consts]
    consts = consts + [-c for c in consts]
    for k in range(1, len(vals) + 1):
        for sub in combinations(vals, k):
            h = pari(1)
            for v in sub:
                h = h * v
            for c in consts:
                if pari.issquare(c * h):
                    return False
    return True


def family(name):
    k = T ** 2 + 1
    if name in ('V', 'D', 'Mix'):
        m, n = T ** 2 - 1, 2 * T
    else:
        m, n = T ** 2 + 2 * T - 1, T ** 2 - 2 * T - 1
    if name == 'B-':
        m, n = n, m
    S = m * m + n * n
    if name == 'V':
        e = [0 * T, -2 * m * m, -2 * n * n]
        return 'full', [(e[0] - e[1]) * (e[0] - e[2]), (e[1] - e[0]) * (e[1] - e[2]), (e[2] - e[0]) * (e[2] - e[1])]
    if name == 'W':
        e = [0 * T, -m * m, -n * n]
        return 'full', [(e[0] - e[1]) * (e[0] - e[2]), (e[1] - e[0]) * (e[1] - e[2]), (e[2] - e[0]) * (e[2] - e[1])]
    if name == 'Mix':
        A, B, C = m * m - n * n, 2 * m * n, S
        e = [0 * T, 2 * (C * C - A * B), 2 * (C * C + A * B)]
        return 'full', [(e[0] - e[1]) * (e[0] - e[2]), (e[1] - e[0]) * (e[1] - e[2]), (e[2] - e[0]) * (e[2] - e[1])]
    if name in ('B+', 'B-'):
        e1 = -k ** 4 * m * m; a = 2 * n * n * (k ** 4 - 2 * m * m * n * n); b = k ** 8 * n ** 4
        return 'one', [e1 * e1 + a * e1 + b, a * a - 4 * b]
    if name == 'D':
        h = pari('h')
        q = 2 * (n * n * x + m * m) * (x + 1) * (S * S * x ** 2 + (2 * S * S - 16 * m * m * n * n) * x + S * S)
        P = pari.subst(q, x, -1 + h)
        c = [pari.polcoef(P, i, h) for i in range(5)]
        f = x ** 3 + c[2] * x ** 2 + c[1] * c[3] * x + c[1] ** 2 * c[4]
        e1 = -32 * m * m * n ** 4 * 1
        assert pari.subst(f, x, e1) == 0
        quad = f / (x - e1)
        a = pari.polcoef(quad, 1, x); b = pari.polcoef(quad, 0, x)
        return 'one', [pari.subst(pari.deriv(f, x), x, e1), a * a - 4 * b]


# E_mix: the model against Jac(y^2 = F0 L)
for (r, s) in ((5, 2), (7, 4), (9, 2)):
    m, n = G.ratio(r, s, 'sq')
    A, B, C = m * m - n * n, 2 * m * n, m * m + n * n
    E1 = G.minimal([0, -(2 * (C * C - A * B) + 2 * (C * C + A * B)), 0, 4 * (C * C - A * B) * (C * C + A * B), 0])[0]
    Ft = G.forms_t(m, n)
    E2 = G.minimal(G.jac_of(Ft['0'] * Ft['L'], 't'))[0]
    iso = pari.ellisomat(E1)[0]
    cls = set()
    for row in iso:
        Em = G.minimal(list(pari.ellinit(row[0]))[:5])[0]
        cls.add(str(list(Em)[:5]))
    same = str(list(E2)[:5]) in cls
    print('E_mix model at (%d, %d): Jac(y^2 = F0 L) is in the isogeny class of y^2 = x (x - 2(C^2 - AB))(x - 2(C^2 + AB)): %s' % (m, n, same))
    ok = ok and same


# review, item 2: over Q(T), square type, the model is ISOMORPHIC to Jac(y^2 = F0 L) (ellfromeqn over Q(T))
m_, n_ = T ** 2 - 1, 2 * T
S_ = m_ * m_ + n_ * n_
A_, B_, C_ = m_ * m_ - n_ * n_, 2 * m_ * n_, S_
Em1 = pari.ellinit([0, -(2 * (C_ * C_ - A_ * B_) + 2 * (C_ * C_ + A_ * B_)), 0, 4 * (C_ * C_ - A_ * B_) * (C_ * C_ + A_ * B_), 0])
tt = pari('t'); yy = pari('y')
f0l = (m_ * m_ + n_ * n_ * tt ** 2) * 2 * (S_ * tt ** 2 - 4 * m_ * n_ * tt + S_)
Em2 = pari.ellinit(pari.ellfromeqn(yy ** 2 - pari.subst(f0l, tt, x)))
lam = (Em2[10] / Em1[10]) / (Em2[9] / Em1[9])           # (c6'/c6) / (c4'/c4) = u^2
isoQT = bool(Em1.j() == Em2.j()) and bool(pari.issquare(lam)) and bool(Em2[9] / Em1[9] == lam ** 2) and bool(Em2[10] / Em1[10] == lam ** 3)
print('E_mix over Q(T) (square type): Jac(y^2 = F0 L) and y^2 = x (x - 2(C^2 - AB))(x - 2(C^2 + AB)) are isomorphic over Q(T) (equal j; c4\'/c4 = u^4, c6\'/c6 = u^6 with u^2 a square in Q(T)): %s' % isoQT)
ok = ok and isoQT
for t0 in (pari(1), pari(-1), m_ / n_, (m_ + n_) / (m_ - n_)):
    sq = bool(pari.issquare(pari.subst(f0l, tt, t0)))
    ok = ok and sq
print('F0 L is a square in Q(T) at t = 1, -1, m/n, (m+n)/(m-n): %s' % ok)


def mix_bounds(r, s):
    m, n = G.ratio(r, s, 'sq')
    A, B, C = m * m - n * n, 2 * m * n, m * m + n * n
    E1 = G.minimal([0, -(2 * (C * C - A * B) + 2 * (C * C + A * B)), 0, 4 * (C * C - A * B) * (C * C + A * B), 0])[0]
    pari.setrand(1)
    rk = pari.ellrank(E1, 1)
    return int(rk[1])


for name in ('V', 'W', 'B+', 'B-', 'D', 'Mix'):
    kind, polys = family(name)
    facs, primes = irreducibles(polys)
    best = None; used = []
    for (r, s) in G.pairs(40):
        if not injective_at(facs, primes, r, s):
            continue
        if name == 'Mix':
            hi = mix_bounds(r, s); h = None
        else:
            Aa = RT.analyse(name, r, s, primes=())
            hi, h = Aa['hi'], Aa['h']
        used.append((r, s, hi))
        if best is None or hi < best[3]:
            best = (r, s, None, hi, h)
        if len(used) >= NTRY or (name != 'Mix' and hi == 1):
            break
    print('%-3s (%s 2-torsion): %d irreducible factors of degrees %s, content primes %s; specialisation injective (criterion) at %s ...; least proved upper bound %d at (%d, %d)%s' % (
        name, kind, len(facs), sorted(int(pari.poldegree(g, T)) for g in facs), primes, [(u[0], u[1]) for u in used[:4]], best[3], best[0], best[1],
        '' if best[4] is None else ' (hhat(section) = %.3f > 0)' % best[4]))
    if name != 'Mix':
        ok = ok and best[3] == 1 and best[4] > 0.1
    else:
        print('    E_mix at the injective specialisations: (r, s, PARI upper bound): %s' % [(u[0], u[1], u[2]) for u in used])
    sys.stdout.flush()

# E_mix: four explicit points of y^2 = F0 L at every square-type ratio, t = 1, -1, m/n, (m+n)/(m-n)
# (F0 L (m/n) = (2 m (m^2 - n^2)/n)^2 at EVERY ratio), mapped to the Jacobian by the 2-covering map
# psi(t, y) = (3 g4(t) / (4 y^2), 27 g6(t) / (8 y^3)) on Y^2 = X^3 - 27 I X - 27 J (g4 the Hessian covariant; the
# formula is checked by the points lying on the curve).  Rank of their height matrix at the two specialisations
# (7, 6), (12, 1) where the criterion holds and PARI's bounds are [3, 3].
from itertools import combinations as comb  # noqa: E402
t = pari('t')


def mix_regulator(r, s):
    m, n = G.ratio(r, s, 'sq')
    Ft = G.forms_t(m, n)
    f = Ft['0'] * Ft['L']
    a, b, c, d, e = [pari.polcoef(f, i, t) for i in (4, 3, 2, 1, 0)]
    I = 12 * a * e - 3 * b * d + c * c
    J = 72 * a * c * e + 9 * b * c * d - 27 * a * d * d - 27 * e * b * b - 2 * c ** 3
    g4 = (3 * b * b - 8 * a * c) * t ** 4 + 4 * (b * c - 6 * a * d) * t ** 3 + 2 * (2 * c * c - 24 * a * e - 3 * b * d) * t ** 2 + 4 * (c * d - 6 * b * e) * t + (3 * d * d - 8 * c * e)
    E = pari.ellinit([0, 0, 0, -27 * I, -27 * J])
    pts = []
    for t0 in (pari(1), pari(-1), pari(m) / n, pari(m + n) / (m - n)):
        f0 = pari.subst(f, t, t0)
        assert pari.issquare(f0)
        X0 = 3 * pari.subst(g4, t, t0) / (4 * f0)
        ys = pari.ellordinate(E, X0)
        assert len(ys) >= 1, 'psi(t0) is not on the Jacobian model'
        pts.append([X0, ys[0]])
    M = pari.ellheightmatrix(E, pts)
    regs = {}
    for k in (3, 4):
        for sub in comb(range(4), k):
            sm = pari.matrix(k, k, [M[i][j] for i in sub for j in sub])
            regs[sub] = float(pari.matdet(sm))
    return (m, n, max(v for kk, v in regs.items() if len(kk) == 3), abs(regs[(0, 1, 2, 3)]))


for (r, s) in ((7, 6), (12, 1)):
    m, n, r3, r4 = mix_regulator(r, s)
    print('E_mix at pair (%d, %d), ratio (%d, %d): psi of t = 1, -1, m/n, (m+n)/(m-n): largest 3 x 3 regulator %.3f, 4 x 4 determinant %.1e => exactly 3 independent: %s' % (r, s, m, n, r3, r4, r3 > 0.5 and r4 < 1e-6))
    ok = ok and r3 > 0.5 and r4 < 1e-6
# The three pairs without a route: the sections are independent there too (so the ranks are at least the generic
# ranks, and the parity statements of RANK_ONE_ROUTES.md, table reading 4, apply): hhat of the five sections and
# the 3 x 3 regulator on E_mix.
for (r, s) in ((61, 54), (90, 17), (349, 116)):
    hs = []
    for name in ('V', 'W', 'B+', 'B-', 'D'):
        R = RT.route(name, r, s)
        a2, a4, a6 = R['E']
        E = pari.ellinit([0, a2, 0, a4, a6])
        from fractions import Fraction as Fr
        P = [pari(Fr(R['G'][0]).numerator) / Fr(R['G'][0]).denominator, pari(Fr(R['G'][1]).numerator) / Fr(R['G'][1]).denominator]
        hs.append(float(pari.ellheight(E, P)))
    m, n, r3, r4 = mix_regulator(r, s)
    print('pair (%d, %d): hhat of the sections of V, W, B+, B-, D: %s (all positive: %s); E_mix: largest 3 x 3 regulator of the four points %.1f (> 0: rank >= 3)' % (
        r, s, ['%.2f' % h for h in hs], all(h > 0.5 for h in hs), r3))
    ok = ok and all(h > 0.5 for h in hs) and r3 > 0.5
print('# matches' if ok else '# DIFFERS')
