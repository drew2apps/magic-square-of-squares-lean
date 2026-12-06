#!/usr/bin/env python3
"""Demjanenko-Manin on the genus-2 curve C: y^2 = F0 F8 F4 through its two maps to E_a, in exact arithmetic.
EXPERIMENT, written by an AI model (Claude, builder b2, run 13, 28 November 2026 UTC); not read by a person.
Not counted; nothing here changes the census.

    python3 -I ea_dm.py                    the three ratios (223,167), (609,200), (809,409); compares with ea_dm.txt
    python3 -I ea_dm.py m,n [m,n ...]      print only (any ratio)
    python3 -I ea_dm.py --negative         forged inputs that must be refused, and controls (ea_dm_negative.txt)
    add --write to rewrite the output file (and ea_dm_hints.json) instead of comparing

THE CURVES.  For coprime m > n >= 1, S = m^2 + n^2, t = u/v, F0 = m^2 + n^2 t^2, F8 = n^2 + m^2 t^2,
F4 = S (t^2 + 1)/2 (G1_FULL_SYSTEM.md, "The system").  A solution t of the five forms is a rational point of
C: y^2 = F0 F8 F4.  With c = 2 S m^2 n^2,
    E_a:  Y^2 = (X + c)(X + 2 S m^4)(X + 2 S n^4)            (full rational 2-torsion; integral model)
and two maps C -> E_a, for t not 0 or infinity:
    phi1(t, y) = (c t^2,  2 c y),     phi2(t, y) = (c / t^2,  2 c y / t^3),     so  X(phi1) X(phi2) = c^2.
(1) checks, as identities in Z[m, n, t] (sympy, exact): cubic(c t^2) = 4 c^2 F0 F8 F4 and
t^6 cubic(c/t^2) = 4 c^2 F0 F8 F4; and cubic(c T) = c^2 * 2S(T + 1)(n^2 T + m^2)(m^2 T + n^2), the curve E_a of
reviews z24 (XEXC_GEOMETRY.md section 5) and f0*g4*f8 of G1_FULL_SYSTEM.md Result 3 at w = T.

WHAT IS COMPUTED, EXACTLY (integers and Fractions; the repository's own routines where they exist):
 (2) torsion: E_a(Q)_tors = E_a[2] (Z/2 x Z/2): gcd of #E(F_q) over the good primes 17 <= q < 1000 is 4 (reduction
     is injective on torsion of order prime to q; Mazur bounds the order by 16; as in sigma_exact.py).
 (3) rank E_a(Q) = 1: upper bound by the complete 2-descent and the Cassels-Tate pairing of
     scripts/census/g1_full/rank_second.py (full_selmer2, DFull.pairing; reviewed in reviews/review_t2.md; used the same way by
     rank0_ct.py, reviewed by z7): rank <= dim Sel^2 - 2 - rank(pairing), with two seeds for the local points, the
     pairing checked symmetric and alternating, the same matrix with other tangent points, the images of G and of the
     2-torsion inside Sel^2 and in the kernel of the pairing.  Lower bound: the Kummer image of G is outside the image
     of E[2] (so G is not torsion), and hhat(G) > 0 by (4).
 (4) an enclosure lo <= hhat(G) <= hi (PARI's normalisation) from exact doublings and the bounds
     h - hhat <= B, hhat - h <= U on this integral model (exact_last_pair.height_bounds; enclose() below is
     exact_last_pair.enclose with up to 8 doublings, fewer when x(2^k G) passes 60000 nats; U: Cremona-Prickett-Siksek
     2006 Theorem 15 and Proposition 8 as quoted in height_sides.py; B: eclib's form of Silverman 1990 Theorem 1.1, and
     at least the Cremona-Prickett-Siksek bound of Theorem 15, Proposition 8 and Table 1 on this model, review z43).
 (5) every point of infinite order has hhat >= need := hi / (NXT - 1)^2: exact_last_pair.lam_exact on a minimal model
     (hint from PARI, checked: an isomorphism x = u^2 x' + r, y = u^3 y' to an integral model, minimal at every bad
     prime), i.e. Q = mP in E0 at every prime with m = lcm(12, n_p), Cremona-Prickett-Siksek's bound for such Q, and a
     search of every x = a/e^2 below the resulting height.  So G = k G1 + T (G1 a generator) has k <= NXT - 1.
 (6) saturation of G at every prime l <= LMAX (the largest prime below NXT, so every k in 2..NXT-1 has such a
     factor): l = 2 by the Kummer map (injective on E(Q)/2E(Q); image of G outside the image of E[2] = torsion);
     l odd by a good prime q with l | #E(F_q) and (#E(F_q)/l) G != O mod q (a homomorphism E(Q) -> E(F_q) killing
     l E(Q) and the torsion, as in exact_last_pair.saturation; 40 failures for one l refuse G).  With (3), G generates E_a(Q) modulo torsion.
 (7) Demjanenko-Manin.  A point (t, y) of C with t != 0, infinity gives P = phi1 = aG + T, P' = phi2 = a'G + T'.
     h(X(P')) = h(c^2 / X(P)) differs from h(X(P)) by at most log c^2, so the quadratic form in (a, a')
         |(a^2 - a'^2) hhat(G)| = |hhat(P) - hhat(P')| <= B + U + 2 log c.
     If |a| != |a'|: |a^2 - a'^2| >= 2 max(|a|, |a'|) - 1, so max(|a|, |a'|) <= amax := floor(((B + U + 2 log c)/lo + 1)/2);
     the points aG + T, 0 <= a <= amax, T in E[2], are listed (X(-P) = X(P)).  If |a| = |a'|: P' = +-P + T'' with T''
     torsion, so X(P) X(P + T'') = c^2: X = +-c (T'' = O), or e X^2 + (beta - e^2 - c^2) X + c^2 e = 0 for
     T'' = (e, 0), beta = f'(e) (from X(P + T'') = e + beta/(X - e)); the rational roots are added.  Every candidate X
     with X/c a rational square gives t = +-sqrt(X/c); each t is tested: on C (F0 F8 F4 a square) and in the five
     forms (classify_t of scripts/census/g1_full/global.py, exact).  t = 0 and infinity are degenerate by definition.
QUOTED (not recomputed): Mazur's torsion theorem; injectivity of reduction on prime-to-q torsion; the soundness of the
complete 2-descent and of the Cassels-Tate pairing as rank_second.py computes them (Cassels 1998; Skorobogatov 6.2);
Silverman's and Cremona-Prickett-Siksek's height bounds as quoted in the repository (sigma_exact.py, height_sides.py,
exact_last_pair.lam_exact); Tamagawa/Kodaira facts in lam_exact (component groups: I_n cyclic of order n or <= 2,
additive of order <= 4).  PARI (cypari2) is used only as a finder: the point G (ellrank) and the minimal model
(ellminimalmodel), both checked here, and rank_second's own hints (qfsolve conic points, checked there).
"""
import os, sys, io, json, random, contextlib
from fractions import Fraction as Fr
from math import gcd, isqrt

sys.set_int_max_str_digits(0)
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.join(HERE, '..', '..', '..')
sys.path.insert(0, os.path.join(REPO, 'scripts', 'census', 'g1_full'))
sys.path.insert(0, os.path.join(REPO, 'scripts', 'census', 'second_descent'))
with contextlib.redirect_stdout(io.StringIO()):
    import sigma_exact as SE          # ln_bounds (rational enclosures of logarithms)
    import rank_indep as RI           # factor_int (with certificates), sqfree_part, is_prime_td, vp
    import rank_second as RS          # full_selmer2, DFull (complete 2-descent, Cassels-Tate pairing)
    import exact_last_pair as X       # Ell, count_mod, enclose, lam_exact, red, mulmod

WRITE = '--write' in sys.argv
RATIOS = [(223, 167), (609, 200), (809, 409)]
PARTNER_OF = {(223, 167): (195, 28), (609, 200): (809, 409), (809, 409): (609, 200)}
LMAX, NXT = 97, 101                    # saturation at every prime <= 97; 101 is the next prime
HINTS_FILE = os.path.join(HERE, 'ea_dm_hints.json')
HINTS = json.load(open(HINTS_FILE)) if os.path.exists(HINTS_FILE) else {}

# ------------------------------------------------------------------ (1) the curves and the two maps
def model(m, n, d=1):
    """E_a (d = 1), or its quadratic twist by d (used only for the planted control: C_d: y^2 = d F0 F8 F4)."""
    S = m * m + n * n; c = 2 * S * m * m * n * n * d
    es = (-c, -2 * d * S * m ** 4, -2 * d * S * n ** 4)
    a2 = -(es[0] + es[1] + es[2]); a4 = es[0] * es[1] + es[0] * es[2] + es[1] * es[2]; a6 = -es[0] * es[1] * es[2]
    E = X.Ell(a2, a4, a6)
    for e in es: assert E.f(e) == 0
    return dict(m=m, n=n, d=d, S=S, c=c, es=es, E=E)

def check_maps():
    """The identities of (1) in Z[m, n, t, T] (sympy, exact polynomial arithmetic)."""
    import sympy as sp
    m, n, t, T, d = sp.symbols('m n t T d')
    S = m ** 2 + n ** 2
    F0 = m ** 2 + n ** 2 * t ** 2; F8 = n ** 2 + m ** 2 * t ** 2; F4 = S * (t ** 2 + 1) / 2
    # with the twist d (d = 1 is E_a): cubic(d c t^2) = (2 d c)^2 d F0 F8 F4, t^6 cubic(d c / t^2) = the same
    cd = 2 * S * m ** 2 * n ** 2 * d
    cubd = lambda x: (x + cd) * (x + 2 * d * S * m ** 4) * (x + 2 * d * S * n ** 4)
    assert sp.expand(cubd(cd * t ** 2) - 4 * cd ** 2 * d * F0 * F8 * F4) == 0, 'phi1 is not a map to the twist'
    assert sp.expand(sp.cancel(t ** 6 * cubd(cd / t ** 2)) - 4 * cd ** 2 * d * F0 * F8 * F4) == 0, 'phi2 is not a map'
    c = 2 * S * m ** 2 * n ** 2
    cub = lambda x: (x + c) * (x + 2 * S * m ** 4) * (x + 2 * S * n ** 4)
    assert sp.expand(cub(c * t ** 2) - 4 * c ** 2 * F0 * F8 * F4) == 0, 'phi1 is not a map to E_a'
    assert sp.expand(sp.cancel(t ** 6 * cub(c / t ** 2)) - 4 * c ** 2 * F0 * F8 * F4) == 0, 'phi2 is not a map to E_a'
    Ea = 2 * S * (T + 1) * (n ** 2 * T + m ** 2) * (m ** 2 * T + n ** 2)
    assert sp.expand(cub(c * T) - c ** 2 * Ea) == 0, 'not the curve E_a of z24'
    f0, f8, g4 = m ** 2 + n ** 2 * T, n ** 2 + m ** 2 * T, 2 * S * (T + 1)
    assert sp.expand(Ea - f0 * g4 * f8) == 0, 'not f0*g4*f8 of Result 3'
    # the sextic is h(t^2) with T^3 h(1/T) = h(T) (z24's reason for the multiplicity 2; a check)
    h = sp.expand(F0 * F8 * F4).subs(t ** 2, T)
    assert sp.expand(sp.cancel(T ** 3 * h.subs(T, 1 / T)) - h) == 0
    return True

# ------------------------------------------------------------------ helpers
def issq(q):
    q = Fr(q); return q >= 0 and isqrt(q.numerator) ** 2 == q.numerator and isqrt(q.denominator) ** 2 == q.denominator
def sqrt_fr(q): q = Fr(q); return Fr(isqrt(q.numerator), isqrt(q.denominator))

def forms(m, n, t):
    s = Fr(m * m + n * n, 2)
    F0 = m * m + n * n * t * t; F8 = n * n + m * m * t * t; F4 = s * (1 + t * t)
    return F0, F8, F4, F4 - 2 * m * n * t, F4 + 2 * m * n * t

def classify_t(m, n, t):
    """global.py's classify_t (exact): 'no', 'degenerate' or 'SOLUTION'."""
    F0, F8, F4, L, U = forms(m, n, t)
    if not all(issq(v) for v in (F0, F8, F4, L, U)): return 'no'
    cells = [(m * t + n) ** 2, (m * t - n) ** 2, (n * t + m) ** 2, (n * t - m) ** 2, F0, F8, F4, L, U]
    return 'SOLUTION' if len(set(cells)) == 9 and all(v != 0 for v in cells) else 'degenerate'

def on_C(m, n, t, d=1):
    F0, F8, F4, _, _ = forms(m, n, t); return issq(d * F0 * F8 * F4)

def pari():
    import cypari2
    p = cypari2.Pari(); p.allocatemem(10 ** 9, silent=True); return p

def fr(z, P): return Fr(int(P.numerator(z)), int(P.denominator(z)))

def hints_for(M):
    key = '%d,%d' % (M['m'], M['n']) + ('' if M['d'] == 1 else ' d=%d' % M['d'])
    if key in HINTS: return HINTS[key]
    P = pari(); E = M['E']
    Ep = P.ellinit([0, E.a2, 0, E.a4, E.a6])
    pts = P.ellrank(Ep, 2)[3]
    G = P.ellsaturation(Ep, pts, 200)[0]
    mm_ = P('(E) -> my(v, M = ellminimalmodel(E, &v)); v')(Ep)
    u, r, s_, t_ = (fr(v, P) for v in mm_)
    assert s_ == 0 and t_ == 0
    HINTS[key] = dict(G=[str(fr(G[0], P)), str(fr(G[1], P))], u=str(u), r=str(r))
    return HINTS[key]

# ------------------------------------------------------------------ (2) torsion
def torsion(M):
    E = M['E']; g = 0; used = 0
    for q in range(17, 1000):
        if RI.is_prime_td(q) and E.D % q:
            g = gcd(g, X.count_mod(E, q)); used += 1
    assert g == 4, ('torsion is not E[2]: gcd of the point counts is', g)
    return [None] + [(Fr(e), Fr(0)) for e in M['es']], used

# ------------------------------------------------------------------ (3) the rank
def gvec(pr, bad):
    """The class of a pair of non-zero rationals in (Q*/Q*^2)^2 as a bit vector over -1 and the bad primes; refused
    unless each entry is +-(product of bad primes) times a rational square (checked exactly, without factoring)."""
    gens = [-1] + bad; v = 0
    for j, d in enumerate(pr):
        d = Fr(d); N = d.numerator * d.denominator
        if N < 0: v |= 1 << (j * len(gens))
        rest = abs(N)
        for i, g in enumerate(bad):
            k = 0
            while rest % g == 0: rest //= g; k += 1
            if k % 2: v |= 1 << (i + 1 + j * len(gens))
        assert isqrt(rest) ** 2 == rest, 'a class outside the group of the bad primes'
    return v

def rank_exact(M, G):
    es = M['es']
    runs = []
    for seed in (1, 2):
        bad, loc, sel, kum, enc, places = RS.full_selmer2(es, random.Random(seed))
        selv = [gvec(a, bad) for a in sel]
        assert len(RS.f2_span(selv)) == len(sel)
        runs.append((bad, sel, kum, selv))
    (bad, sel, kum, selv), (_, sel2, _, selv2) = runs
    assert len(sel2) == len(sel) and len(RS.f2_span(selv + selv2)) == len(sel), 'Sel^2 depends on the seed'
    imgs = [kum(G[0]), kum(es[0]), kum(es[1])]
    imgv = [gvec(cc, bad) for cc in imgs]
    assert len(RS.f2_span(selv + imgv)) == len(sel), 'a point image outside Sel^2: the descent is wrong'
    ri = len(RS.f2_span(imgv))
    tors_img = len(RS.f2_span(imgv[1:]))
    assert tors_img == 2, 'the 2-torsion images are not independent'
    Ds = [RS.DFull(es, a) for a in sel]
    Mx = [[Ds[i].pairing(b)[0] for b in sel] for i in range(len(sel))]
    for i in range(len(sel)):
        if Ds[i].special_rational: assert all(v == 1 for v in Mx[i]), 'a curve with a rational point pairs non-trivially'
        assert Mx[i][i] == 1, 'the pairing is not alternating'
        for j in range(len(sel)): assert Mx[i][j] == Mx[j][i], 'the pairing is not symmetric'
    def sq(q):          # the squarefree representative over -1 and the bad primes (gvec checks the cofactor is a square)
        b = gvec((q,), bad); r = -1 if b & 1 else 1
        for i, g in enumerate(bad):
            if b >> (i + 1) & 1: r *= g
        return r
    assert all(Ds[i].pairing((sq(cc[0]), sq(cc[1])))[0] == 1 for i in range(len(sel)) for cc in imgs), \
        'the image of a rational point pairs non-trivially'
    M2 = [[RS.DFull(es, a, alt=True).pairing(b)[0] for b in sel] for a in sel]
    assert M2 == Mx, 'the pairing depends on the choice of the tangent points'
    rho = len(RS.f2_span([sum((0 if v == 1 else 1) << j for j, v in enumerate(rw)) for rw in Mx]))
    return dict(bad=bad, dim=len(sel), sel=sel, rho=rho, up=len(sel) - 2 - rho, lo=ri - 2, G_outside_tors=(ri == 3), Mx=Mx)

# ------------------------------------------------------------------ (4) heights
def enclose(E, G, kmax=8, hcap=60000):
    """exact_last_pair.enclose with the number of doublings k chosen as in sigma_exact.check (stop before the naive
    height of x(2^k G) passes hcap, at most kmax): (h(x(2^k G)) - B)/4^k <= hhat(G) <= (h(x(2^k G)) + U)/4^k."""
    B, U = X.height_bounds(E)
    x = G[0]; k = 0
    while k < kmax and SE.hnaive(x)[1] < hcap:
        x = E.dup_x(x); k += 1
    hx = SE.hnaive(x)
    return (hx[0] - B) / 4 ** k, (hx[1] + U) / 4 ** k, B, U, k

# ------------------------------------------------------------------ (5) minimal model, (6) saturation
def change(E, u, r):
    """a-invariants after x = u^2 x' + r, y = u^3 y' (a1 = a3 = 0 on both sides)."""
    a2 = Fr(E.a2 + 3 * r, u ** 2); a4 = Fr(E.a4 + 2 * r * E.a2 + 3 * r * r, u ** 4); a6 = Fr(E.a6 + r * E.a4 + r * r * E.a2 + r ** 3, u ** 6)
    return a2, a4, a6

def saturation_odd(E, G, lmax, qmax=60000, tries=40):
    """For each odd prime l <= lmax a good prime q (q not dividing the denominators of G) with l | #E(F_q) and
    (#E(F_q)/l) G != O mod q.  An l for which `tries` such q all give O is given up (then G is refused: a refusal can
    only be wrong in the safe direction)."""
    den = G[0].denominator * G[1].denominator
    ls = [l for l in range(3, lmax + 1) if RI.is_prime_td(l)]
    done = {}; fails = {l: 0 for l in ls}
    for q in range(5, qmax):
        if len(done) + sum(1 for l in ls if fails[l] >= tries) == len(ls): break
        if not RI.is_prime_td(q) or E.D % q == 0 or den % q == 0: continue
        N = X.count_mod(E, q)
        assert N % 4 == 0, 'E[2] not in E(F_q)'
        for l in ls:
            if l in done or fails[l] >= tries or N % l: continue
            # (N/l) kills E[2] mod q (4 | N, l odd), so P -> (N/l) P mod q is a homomorphism E(Q) -> E(F_q) that kills
            # l E(Q) and the torsion; if it does not kill G, G is not in l E(Q) + torsion
            if X.mulmod(E, N // l, X.red(G, q), q) is not None: done[l] = q
            else: fails[l] += 1
    missing = [l for l in ls if l not in done]
    assert not missing, ('saturation not shown at', missing)
    return done

# ------------------------------------------------------------------ (7) Demjanenko-Manin
def dm_list(M, G, tors, lo, B, U):
    E, c = M['E'], M['c']
    logc = SE.ln_bounds(c)[1]
    Xb = (B + U + 2 * logc) / lo
    amax = int((Xb + 1) / 2)
    cand = {}
    P = None
    for a in range(0, amax + 1):
        for T in tors:
            Q = E.add(P, T)
            if Q is not None: cand.setdefault(Q[0], 'a=%d' % a)
        P = E.add(P, G)
    roots = [Fr(c), Fr(-c)]
    for T in tors[1:]:
        e = int(T[0]); assert e == T[0]; beta = 3 * e * e + 2 * E.a2 * e + E.a4
        qa, qb, qc = e, beta - e * e - c * c, c * c * e
        assert (qa, qb, qc) != (0, 0, 0), 'the two maps differ by a translation: no finiteness'
        if qa == 0:
            if qb: roots.append(Fr(-qc, qb))
        else:
            dsc = qb * qb - 4 * qa * qc
            if dsc >= 0 and isqrt(dsc) ** 2 == dsc:
                roots += [Fr(-qb + isqrt(dsc), 2 * qa), Fr(-qb - isqrt(dsc), 2 * qa)]
    for x0 in roots:
        if x0 in cand: cand[x0] += ' and |a|=|a\'|'
        else: cand[x0] = '|a|=|a\'|'
    return amax, Xb, cand

def run(mn, G_override=None, say=print, classify=None, minimal_hint=None, d=1, planted=False):
    """planted=True (the planted control only): the rank, minimal-model and saturation steps (3), (5), (6) are not
    run; G is the given point, and the listing must find the planted t."""
    classify = classify or classify_t
    m, n = mn
    M = model(m, n, d)
    E = M['E']
    h = hints_for(M)
    G = (Fr(h['G'][0]), Fr(h['G'][1])) if G_override is None else G_override
    assert E.on(G), 'G is not on E_a'
    say('(%d,%d)%s: S = %d, c = 2 S m^2 n^2%s = %d; E_a%s: Y^2 = (X + %d)(X + %d)(X + %d)'
        % (m, n, '' if d == 1 else ' twist d = %d' % d, M['S'], '' if d == 1 else ' d', M['c'], '' if d == 1 else '^d',
           -M['es'][0], -M['es'][1], -M['es'][2]))
    tors, nq = torsion(M)
    say('  (2) torsion E_a[2] = Z/2 x Z/2 exactly (gcd of #E(F_q) = 4 over %d good primes 17 <= q < 1000)' % nq)
    if not planted:
        R = rank_exact(M, G)
        say('  (3) complete 2-descent: bad primes %s, dim Sel^2 = %d; Cassels-Tate pairing of rank %d (symmetric, '
            'alternating, the same with other tangent points, point images in its kernel) => rank <= %d; the Kummer image of '
            'G is outside that of E[2] => rank >= %d' % (R['bad'], R['dim'], R['rho'], R['up'], R['lo']))
        assert R['up'] == 1 and R['lo'] == 1, ('rank not shown to be 1', R['lo'], R['up'])
    else:
        R = None
        say('  (3), (5), (6) not run (planted control)')
    lo, hi, B, U, k = enclose(E, G)
    assert lo > 0, 'hhat(G) not shown positive'
    say('  (4) G = (%s, %s); %.6f <= hhat(G) <= %.6f (2^%d G exact; B <= %.3f, U <= %.3f on this model)'
        % (G[0], G[1], float(lo), float(hi), k, float(B), float(U)))
    if planted: return dm_tail(M, G, tors, lo, B, U, hi, R, classify, say)
    u, r = (Fr(h['u']), Fr(h['r'])) if minimal_hint is None else minimal_hint
    am = change(E, u, r)
    assert all(v.denominator == 1 for v in am), 'the minimal-model hint is not integral'
    Em = X.Ell(int(am[0]), int(am[1]), int(am[2]))
    need = hi / (NXT - 1) ** 2
    with contextlib.redirect_stdout(io.StringIO()):
        L = X.lam_exact(Em, need)
    say('  (5) minimal model [0, %d, 0, %d, %d] (x = %s x\' + %s; integral, minimal at every bad prime); m = lcm(12, n_p) = %d; '
        'no x = a/e^2 with |a|, e^2 <= %d is a point => every point of infinite order has hhat >= hi/%d^2 => G = k G1 + T, k <= %d'
        % (Em.a2, Em.a4, Em.a6, u * u, r, L['m'], L['X0'], NXT - 1, NXT - 1))
    sat = saturation_odd(E, G, LMAX)
    assert R['G_outside_tors'], 'G not saturated at 2'
    say('  (6) G saturated at 2 (Kummer image) and at every odd prime <= %d (auxiliary primes up to %d) => G generates E_a(Q) mod torsion'
        % (LMAX, max(sat.values())))
    return dm_tail(M, G, tors, lo, B, U, hi, R, classify, say)

def dm_tail(M, G, tors, lo, B, U, hi, R, classify, say):
    m, n, d = M['m'], M['n'], M['d']
    amax, Xb, cand = dm_list(M, G, tors, lo, B, U)
    say('  (7) |(a^2 - a\'^2) hhat(G)| <= B + U + 2 log c <= %.3f; |a| != |a\'| => max(|a|, |a\'|) <= %d; %d candidate X '
        '(listing and |a| = |a\'| roots)' % (float(Xb * lo), amax, len(cand)))
    ts = {}
    for X_, how in cand.items():
        w = X_ / M['c']
        if X_ == 0: ts.setdefault(Fr(0), how); continue
        if issq(w):
            r_ = sqrt_fr(w)
            for tt in (r_, -r_):
                ts.setdefault(tt, how)
                # a listed X is the abscissa of a rational point, so X = c t^2 must give a point of C (a check of (1))
                if how.startswith('a='): assert on_C(m, n, tt, d), 'a listed point with X = c t^2 is not on C'
    ts.setdefault(Fr(0), 't = 0 directly')
    onC = {tt: how for tt, how in ts.items() if on_C(m, n, tt, d)}
    verdict = {tt: classify(m, n, tt) for tt in ts}
    nondeg_C = sorted(str(tt) for tt in onC if tt not in (0, 1, -1))
    sols = sorted(str(tt) for tt, v in verdict.items() if v == 'SOLUTION')
    say('      t with X/c a square: %d; points of C among them: %s; non-degenerate points of C: %s'
        % (len(ts), ', '.join('t=%s (%s)' % (tt, onC[tt]) for tt in sorted(onC)) or 'none', nondeg_C or 'none'))
    say('      five forms square at: %s; SOLUTION: %s'
        % (', '.join('t=%s %s' % (tt, v) for tt, v in sorted(verdict.items()) if v != 'no') or 'none', sols or 'none'))
    status = 'ALERT' if sols else 'closed'
    if R is None:
        say('  => planted control: the points of C_d found by the listing are listed above')
    elif status == 'closed':
        a_, b_ = m + n, m - n                     # the partner; halved when m, n are both odd (integrator I13, run 13, review z26)
        if a_ % 2 == 0 and b_ % 2 == 0: a_, b_ = a_ // 2, b_ // 2
        say('  => every t with F0, F8, F4, L, U square at (%d,%d) is degenerate (t in {0, +-1, infinity}); so also at the partner %s'
            ' for t != 1 (G1.partner_forms / partner_forms_half in Lean assume t - 1 != 0), and t = 1 is degenerate'
            % (m, n, PARTNER_OF.get((m, n), (a_, b_))))
    else:
        say('  => NOT closed: %s' % sols)
    return dict(status=status, amax=amax, onC=onC, verdict=verdict, nondeg_C=nondeg_C, G=G, M=M, R=R, lo=lo, hi=hi)

# ------------------------------------------------------------------ --negative
def negative(say):
    ok = []
    def refused(nm, fn):
        try:
            with contextlib.redirect_stdout(io.StringIO()): fn()
            say('  NOT REFUSED: ' + nm); ok.append(False)
        except AssertionError as ex:
            msg = ex.args[0] if ex.args and isinstance(ex.args[0], str) else (ex.args[0][0] if ex.args and isinstance(ex.args[0], tuple) else str(ex))
            say('  refused: %s (%s)' % (nm, msg)); ok.append(True)
    quiet = lambda s: None
    mn = (809, 409)
    base = run(mn, say=quiet)
    M, G = base['M'], base['G']; E = M['E']
    say('forged inputs on (809,409):')
    refused('3G in place of G (not saturated at 3)', lambda: run(mn, G_override=E.mul(3, G), say=quiet))
    refused('2G in place of G (not saturated at 2)', lambda: run(mn, G_override=E.mul(2, G), say=quiet))
    refused('2G + T1 in place of G (in 2E(Q) + E[2])', lambda: run(mn, G_override=E.add(E.mul(2, G), (Fr(M['es'][0]), Fr(0))), say=quiet))
    refused('11G in place of G (not saturated at 11)', lambda: run(mn, G_override=E.mul(11, G), say=quiet))
    refused('97G in place of G (refused by the height search: need = hhat(97G)/100^2 is too large)', lambda: run(mn, G_override=E.mul(97, G), say=quiet))
    refused('the model E_a itself (u = 1, r = 0; not minimal at 2, 5, 641) as the minimal-model hint',
            lambda: run(mn, minimal_hint=(Fr(1), Fr(0)), say=quiet))
    refused('a point that is not on E_a', lambda: run(mn, G_override=(G[0] + 1, G[1]), say=quiet))
    refused('a torsion point as G', lambda: run(mn, G_override=(Fr(M['es'][0]), Fr(0)), say=quiet))
    refused('a non-integral minimal-model hint', lambda: run(mn, minimal_hint=(Fr(2), Fr(1, 3)), say=quiet))
    refused('the height search on y^2 = x^3 - 2, which has the point (3, 5) of small height',
            lambda: X.lam_exact(X.Ell(0, 0, -2), Fr(1, 1000)))
    refused('the rank step on (195,28), where the exact bound is 3, not 1', lambda: run((195, 28), say=quiet))
    # a forged classifier must be detected: call the degenerate t = 0 a solution
    r = run(mn, say=quiet, classify=lambda m_, n_, t: 'SOLUTION' if t == 0 else classify_t(m_, n_, t))
    good = r['status'] == 'ALERT'; ok.append(good)
    say('  classifier forged to call t = 0 a solution: status %s (must be ALERT)' % r['status'])
    # a planted point: the classifier is told that every listed t of a chosen multiple is a solution
    say('controls:')
    for mn2, expect in (((609, 200), {Fr(1), Fr(-1)}), ((223, 167), {Fr(0)}), ((809, 409), {Fr(0)})):
        rr = run(mn2, say=quiet)
        got = set(rr['onC'])
        g = expect <= got and rr['status'] == 'closed'; ok.append(g)
        say('  (%d,%d): the known degenerate points of C %s must be found: found %s (%s); status %s'
            % (mn2[0], mn2[1], sorted(str(v) for v in expect), sorted(str(v) for v in got),
               ', '.join('%s: %s' % (tt, rr['onC'][tt]) for tt in sorted(rr['onC'])), rr['status']))
    # a non-degenerate planted point: on the twist C_d: y^2 = d F0 F8 F4 of (11,2) with d the square class of
    # F0 F8 F4 at t0 = 3, the point t0 = 3 is known; phi1(t0) must be among the listed points and be reported
    # (rank, minimal model and saturation of the twist are not established: a control of the listing only)
    m2, n2, t0 = 11, 2, Fr(3)
    F0, F8, F4, _, _ = forms(m2, n2, t0); v = F0 * F8 * F4 * 4 * 27 * 27    # 4 * 3^6 F0 F8 F4 = 2S(u^2 + v^2) F0 F8 (u, v) = (3, 1)
    assert v.denominator == 1
    d2 = RI.sqfree_part(int(v))
    rp = run((m2, n2), d=d2, planted=True, say=quiet)
    Mp = rp['M']; P0 = (Mp['c'] * t0 * t0, None)
    g = t0 in rp['onC'] and str(t0) in rp['nondeg_C']; ok.append(g)
    say('  planted non-degenerate point: (11,2), twist d = %d (the class of F0 F8 F4 at t0 = 3): t0 = 3 found by the listing '
        '(%s) and reported as a non-degenerate point of C_d: %s' % (d2, rp['onC'].get(t0), g))
    say('negative checks: %s' % ('all as required (%d of %d)' % (sum(ok), len(ok)) if all(ok) else 'FAILED'))
    return all(ok)

if __name__ == '__main__':
    OUT = []
    def say(s): OUT.append(s); print(s, flush=True)
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    say('ea_dm.py: Demjanenko-Manin on y^2 = F0 F8 F4 through E_a (two maps), exact arithmetic. Written by an AI model '
        '(b2); not read by a person. Experiment, not counted.')
    check_maps()
    say('(1) the two maps C -> E_a and the identification of E_a: identities in Z[m, n, t] checked (sympy)')
    if '--negative' in sys.argv:
        negative(say); name = 'ea_dm_negative.txt'
    else:
        res = [run(mn, say=say) for mn in ([tuple(int(v) for v in a.split(',')) for a in args] or RATIOS)]
        name = 'ea_dm.txt'
    txt = '\n'.join(OUT) + '\n'
    if WRITE:
        open(os.path.join(HERE, name), 'w').write(txt)
        json.dump(HINTS, open(HINTS_FILE, 'w'), indent=1, sort_keys=True)
    elif not args and os.path.exists(os.path.join(HERE, name)):
        print('# matches ' + name if txt == open(os.path.join(HERE, name)).read() else '# DIFFERS from ' + name)
