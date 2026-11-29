"""Written by an AI model, not read by a person.

curves111.py -- (1) Theorem P (the "parallelogram" supports), (2) the squarefree three-prime centre root
e = p1 p2 p3 (all exponents 1): which (support, roles, signs) cases are excluded by a curve of genus <= 1.

(1) Theorem P.  If the four vectors satisfy  +-va +-vb +-vc +-vd = 0, the deviations are
      a = sin(phi + psi), b = sb sin(phi - psi), c = sc sin(phi + eps chi), d = sd sin(phi - eps chi)
    (times e^2), with exp(i phi), exp(i psi), exp(i chi) in Q(i).  The script derives, for all sign patterns, the
    condition on T = tan(phi), S = tan(psi): a quadratic in S whose discriminant is 4 T^2 (T^4 - 3T^2 + 1); it
    computes the Jacobian of y^2 = T^4 - 3T^2 + 1 with PARI (ellfromeqn), its rank (ellrank: lower and upper bound)
    and torsion, and lists the rational points of the quartic of small height.

(2) Exponents (1,1,1).  All 177 supports x 24 role assignments x 8 signs.  A triple of deviations whose vectors are
    linearly dependent ("planar triple") satisfies ONE relation in TWO angles A, B; in t1 = tan(A/2), t2 = tan(B/2)
    (rational at a solution) it is a curve F(t1, t2) = 0 of bidegree <= (2, 2).  The script factors every such F over
    Q, discards the factors that force a non-trivial monomial exp(i(m1 A + m2 B)) to be a root of unity, and for the
    remaining factors decides: genus 0 (open), or genus 1 with Jacobian rank 0 (then all rational points are listed
    and tested for degeneracy), or genus 1 of positive rank (open).

Run from the repository root:  python3 -I experiments/research-pairing/nine_three_primes/curves111.py
"""
import sys, itertools, pathlib
from fractions import Fraction
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sympy as sp
import cypari2
pari = cypari2.Pari()
pari.allocatemem(512 * 10 ** 6, silent=True)
ok = True

# ---------------------------------------------------------------- (1) Theorem P
T, S, cx, sx, cp, sq = sp.symbols('T S cx sx cp sq')
quads = set()
for sb, sc, sd, eps in itertools.product([1, -1], repeat=4):
    # everything divided by cos(phi); (cp, sq) = (cos psi, sin psi), (cx, sx) = (cos chi, sin chi)
    a = T * cp + sq
    b = sb * (T * cp - sq)
    c = sc * (T * cx + eps * sx)
    d = sd * (T * cx - eps * sx)
    sol = sp.solve([c - a - b, d - a + b], [cx, sx], dict=True)[0]
    q = sp.numer(sp.together(sol[cx] ** 2 + sol[sx] ** 2 - (cp ** 2 + sq ** 2)))
    q = sp.expand(q)
    assert sp.Poly(q, cp, sq).is_homogeneous
    q1 = sp.Poly(sp.expand(q.subs({cp: 1, sq: S})), S)
    q1 = q1.primitive()[1]
    if q1.LC() < 0: q1 = -q1
    assert q1.coeff_monomial(S ** 2) == 1                      # so cos(psi) = 0 is impossible for T != 0, oo
    disc = sp.factor(q1.discriminant())
    quads.add((str(q1.as_expr()), str(disc)))
print("(1) Theorem P: quadratics in S = tan(psi) over all 16 sign patterns, with discriminants:")
for q in sorted(quads): print("   ", q)
if set(d for q, d in quads) != {str(sp.factor(4 * T ** 2 * (T ** 4 - 3 * T ** 2 + 1)))}: ok = False
E = pari.ellinit(pari("ellfromeqn(y^2-(x^4-3*x^2+1))"))
rk = pari.ellrank(E)
tors = pari.elltors(E)
print("    Jacobian of y^2 = T^4 - 3T^2 + 1: conductor %s, ellrank (lower, upper) = (%s, %s), torsion order %s"
      % (pari.ellglobalred(E)[0], rk[0], rk[1], tors[0]))
pts = set()
H = 60
for den in range(1, H + 1):
    for num in range(-H, H + 1):
        t = Fraction(num, den)
        v = t ** 4 - 3 * t ** 2 + 1
        n, dd = v.numerator, v.denominator
        if n >= 0 and sp.integer_nthroot(n, 2)[1] and sp.integer_nthroot(dd, 2)[1]: pts.add(t)
print("    rational T of height <= %d with T^4 - 3T^2 + 1 a square: %s (each gives 2 points; plus 2 points at infinity)"
      % (H, sorted(pts)))
if not (int(rk[0]) == 0 and int(rk[1]) == 0 and int(tors[0]) == 4 and pts == {Fraction(0)}): ok = False

# ---------------------------------------------------------------- (2) exponents (1,1,1)
import classify_lib as CL
t1, t2 = sp.symbols('t1 t2')

def num_sin(m1, m2):
    """numerator of sin(m1 A + m2 B) over the common denominator (1+t1^2)(1+t2^2); m in {-1,0,1}"""
    S1 = m1 * 2 * t1; C1 = (1 - t1 ** 2) if m1 else (1 + t1 ** 2)
    S2 = m2 * 2 * t2; C2 = (1 - t2 ** 2) if m2 else (1 + t2 ** 2)
    if m1 == 0: S1 = 0
    if m2 == 0: S2 = 0
    return sp.expand(S1 * C2 + C1 * S2)

def coords_in_basis(vs):
    """vs: three dependent vectors of rank 2. Return (b1, b2, [(m1, m2)]*3) with all m in {-1,0,1}."""
    cands = []
    for v in vs: cands.append(v)
    for v, w in itertools.permutations(vs, 2):
        cands.append(tuple(x - y for x, y in zip(v, w))); cands.append(tuple(x + y for x, y in zip(v, w)))
    for b1, b2 in itertools.combinations(cands, 2):
        M = sp.Matrix([b1, b2]).T
        if M.rank() < 2: continue
        out = []
        for v in vs:
            good = None
            for m1 in (-1, 0, 1):
                for m2 in (-1, 0, 1):
                    if all(m1 * b1[i] + m2 * b2[i] == v[i] for i in range(3)): good = (m1, m2)
            if good is None: break
            out.append(good)
        else:
            return b1, b2, out
    return None

# torsion factors: irreducible factors over Q of the numerators of  zA^m1 zB^m2 = zeta, zeta in {1,-1,i,-i},
# i.e. of sin(m1 A + m2 B) and cos(m1 A + m2 B), |m| <= 2 (written with double angles)
def num_trig(m1, m2, kind):
    zA = (1 + sp.I * t1) / (1 - sp.I * t1); zB = (1 + sp.I * t2) / (1 - sp.I * t2)
    Z = zA ** m1 * zB ** m2
    e = (Z - 1 / Z) / (2 * sp.I) if kind == 's' else (Z + 1 / Z) / 2
    return sp.expand(sp.numer(sp.together(sp.simplify(e))))
torsion = {}
for m1 in range(-2, 3):
    for m2 in range(-2, 3):
        if (m1, m2) == (0, 0): continue
        for kind in 'sc':
            n = num_trig(m1, m2, kind)
            for f, mult in sp.factor_list(n, t1, t2)[1]:
                f = sp.Poly(f, t1, t2)
                if f.LC() < 0: f = -f
                torsion.setdefault(f.as_expr(), (m1, m2, kind))
print("(2) torsion factors prepared: %d" % len(torsion))

def degenerate_point(a, b):
    """a, b in Q or None (= infinity): is exp(i(m1 A + m2 B)) in {1,-1,i,-i} for some (m1,m2) != 0, |m| <= 4 ?"""
    def z(t):
        if t is None: return (Fraction(-1), Fraction(0))
        d = 1 + t * t
        return ((1 - t * t) / d, 2 * t / d)
    def mul(u, v): return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])
    def pw(u, n):
        if n < 0: u = (u[0], -u[1]); n = -n
        r = (Fraction(1), Fraction(0))
        for _ in range(n): r = mul(r, u)
        return r
    zA, zB = z(a), z(b)
    for m1 in range(-4, 5):
        for m2 in range(-4, 5):
            if (m1, m2) == (0, 0): continue
            w = mul(pw(zA, m1), pw(zB, m2))
            if w[0] == 0 or w[1] == 0: return (m1, m2)
    return None

def quartic_points(cs, H=40):
    """rational points of y^2 = c4 x^4 + ... + c0 (smooth model) with x of height <= H; returns (set of x or None, count)"""
    xs = set(); cnt = 0
    c4, c3, c2, c1, c0 = cs
    if c4 == 0: cnt += 1; xs.add(None)                       # degree 3: one point at infinity
    elif c4 > 0 and sp.integer_nthroot(c4, 2)[1]: cnt += 2; xs.add(None)
    for den in range(1, H + 1):
        for num in range(-H, H + 1):
            if sp.igcd(num, den) != 1: continue
            v = c4 * num ** 4 + c3 * num ** 3 * den + c2 * num ** 2 * den ** 2 + c1 * num * den ** 3 + c0 * den ** 4
            if v < 0: continue
            if v == 0: cnt += 1; xs.add(Fraction(num, den))
            elif sp.integer_nthroot(v, 2)[1]: cnt += 2; xs.add(Fraction(num, den))
    return xs, cnt

def stage2(fp):
    """fp: irreducible, linear in one variable (say u), degree <= 2 in the other (w): u = -f0(w)/f1(w).
    At a solution tan(A/4) and tan(B/4) are rational, so 1 + u^2 and 1 + w^2 are rational squares.
    Curve (a): y^2 = Q(w) := f0^2 + f1^2.  If it has genus 1 and rank 0, list its points."""
    u, w = (t1, t2) if fp.degree(t1) == 1 else (t2, t1)
    P = sp.Poly(fp.as_expr(), u)
    f1 = sp.Poly(P.coeff_monomial(u), w); f0 = sp.Poly(P.coeff_monomial(1), w)
    Q = f0 * f0 + f1 * f1
    Qs = sp.Poly(sp.sqf_part(Q.as_expr()), w)
    note = 'stage 2: y^2 = '
    if Qs.degree() != Q.degree():
        # (review z36) sqf_part is the radical, not a valid reduction of "Q = square"; never reached
        return 'open', 'stage 2: f0^2 + f1^2 has a repeated factor (not handled)'
    if Q.degree() < 3:
        # 1 + u^2 = square is a conic; use 1 + w^2 = square as well (tan(B/4) rational): y^2 = Q(w) (1 + w^2)
        Q = Qs * sp.Poly(1 + w ** 2, w)
        if sp.Poly(sp.sqf_part(Q.as_expr()), w).degree() != Q.degree() or Q.degree() not in (3, 4):
            return 'open', 'stages 2, 3: genus 0'
        note = 'stage 3 (both 1+u^2 and 1+w^2 squares): y^2 = '
    cs = [int(c) for c in Q.all_coeffs()]
    while len(cs) < 5: cs = [0] + cs
    Ej = pari.ellinit(pari("ellfromeqn(y^2-(%d*x^4+(%d)*x^3+(%d)*x^2+(%d)*x+(%d)))" % tuple(cs)))
    r = pari.ellrank(Ej); tor = int(pari.elltors(Ej)[0]); cond = int(pari.ellglobalred(Ej)[0])
    if not (int(r[0]) == 0 and int(r[1]) == 0):
        return 'open', 'stage 2: y^2 = %s has genus 1, conductor %d, rank bounds (%s,%s)' % (Q.as_expr(), cond, r[0], r[1])
    xs, cnt = quartic_points(cs)
    if cnt != tor:
        return 'open', 'stage 2: rank 0 but points found %d != torsion %d' % (cnt, tor)
    bad = []
    for x in xs:
        if x is None:
            # w = infinity; u = -lc(f0)/lc(f1) at infinity
            d0, d1_ = f0.degree(), f1.degree()
            if d0 > d1_: uu = None
            elif d0 < d1_: uu = Fraction(0)
            else: uu = -Fraction(int(f0.LC()), int(f1.LC()))
            ww = None
        else:
            xr = sp.Rational(x.numerator, x.denominator)
            a0, a1 = f0.eval(xr), f1.eval(xr)
            if a0 == 0 and a1 == 0: bad.append(x); continue
            uu = None if a1 == 0 else Fraction(int((-a0 / a1).p), int((-a0 / a1).q))
            ww = x
        A, B = (uu, ww) if u == t1 else (ww, uu)
        if degenerate_point(A, B) is None: bad.append(x)
    if bad:
        return 'open', 'stage 2: rank 0, non-degenerate points at w = %s' % bad
    return 'kill', ('%s%s has genus 1, conductor %d, rank 0, torsion %d, points found %d, all degenerate'
                    % (note, Q.as_expr(), cond, tor, cnt))

curve_cache = {}
def analyse(F):
    """F: sympy expr in t1, t2. Returns (status, info); status in 'kill', 'open'."""
    key = sp.Poly(F, t1, t2)
    if key.LC() < 0: key = -key
    key = key.as_expr()
    if key in curve_cache: return curve_cache[key]
    info = []; status = 'kill'
    for f, mult in sp.factor_list(key, t1, t2)[1]:
        fp = sp.Poly(f, t1, t2)
        if fp.LC() < 0: fp = -fp
        fe = fp.as_expr()
        if fe in torsion:
            info.append(('torsion', str(fe))); continue
        if fe.free_symbols <= {t1} or fe.free_symbols <= {t2}:
            # one-variable non-torsion factor: a fixed value of tan(A/2); rational roots?
            var = list(fe.free_symbols)[0]
            rr = [r for r in sp.Poly(fe, var).ground_roots() ]
            if rr: status = 'open'; info.append(('line with rational root', str(fe)))
            else: info.append(('line without rational root', str(fe)))
            continue
        d1, d2 = fp.degree(t1), fp.degree(t2)
        if (d1, d2) != (2, 2):
            st2, msg = stage2(fp)
            if st2 != 'kill': status = 'open'
            info.append(('genus 0, bidegree (%d,%d); %s' % (d1, d2, msg), str(fe))); continue
        D = sp.Poly(sp.discriminant(fe, t2), t1)
        if sp.gcd(D, D.diff()).degree() > 0:
            # singular (2,2) curve or special fibres: treat as genus 0 unless the squarefree part has degree >= 3
            sqf = sp.Poly(sp.sqf_part(D.as_expr()), t1)
            if sqf.degree() < 3:
                status = 'open'; info.append(('genus 0 (singular (2,2))', str(fe))); continue
            Duse = sqf
        else:
            Duse = D
        assert Duse.degree() >= 3
        # genus 1: y^2 = Duse(t1)  (Duse of degree 3 or 4)
        cs = [int(c) for c in Duse.all_coeffs()]
        while len(cs) < 5: cs = [0] + cs
        Ej = pari.ellinit(pari("ellfromeqn(y^2-(%d*x^4+(%d)*x^3+(%d)*x^2+(%d)*x+(%d)))" % tuple(cs)))
        r = pari.ellrank(Ej); tor = int(pari.elltors(Ej)[0]); cond = int(pari.ellglobalred(Ej)[0])
        if not (int(r[0]) == 0 and int(r[1]) == 0):
            status = 'open'; info.append(('genus 1, conductor %d, rank bounds (%s,%s)' % (cond, r[0], r[1]), str(fe)))
            continue
        # rank 0: list the rational points of F = 0 in P1 x P1 of height <= 12 and compare with the torsion order
        pts = set()
        vals = [None] + sorted(set(Fraction(n, d) for d in range(1, 13) for n in range(-12, 13)))
        def at(expr, var, v):
            # substitute var = v (None = infinity: leading coefficient in var of degree 2)
            p = sp.Poly(expr, var)
            if v is None: return p.coeff_monomial(var ** 2) if p.degree() <= 2 else None
            return p.eval(sp.Rational(v.numerator, v.denominator))
        for a in vals:
            g = at(fe, t1, a)
            g = sp.Poly(g, t2)
            if g.is_zero:
                pts.add((a, 'all')); continue
            if g.degree() < 2: pts.add((a, None))
            for rt in g.ground_roots():
                pts.add((a, Fraction(int(rt.p), int(rt.q))))
        npts = len(pts)
        nondeg = [p for p in pts if p[1] == 'all' or degenerate_point(p[0], p[1]) is None]
        complete = (npts == tor) if Duse is D else None
        if nondeg or not complete:
            status = 'open'
            info.append(('genus 1 rank 0, conductor %d, torsion %d, points found %d, non-degenerate %d, complete=%s'
                         % (cond, tor, npts, len(nondeg), complete), str(fe)))
        else:
            info.append(('genus 1 rank 0, conductor %d, torsion %d = points found, all degenerate' % (cond, tor), str(fe)))
    curve_cache[key] = (status, info)
    return curve_cache[key]

k = (1, 1, 1)
sup = CL.supports(k)
REL = {(0, 1, 2): (-1, -1, 1), (0, 1, 3): (-1, 1, 1), (0, 2, 3): (-2, 1, 1), (1, 2, 3): (-2, 1, -1)}
#   roles a,b,c,d = indices 0..3;  c - a - b,  d - a + b,  c + d - 2a,  c - d - 2b
ncase = 0; counts = {'P': 0, 'planar-kill': 0, 'open-planar': 0, 'open-nonplanar': 0}
open_planar_examples = {}; support_status = {}
for Sset in sup:
    pm = CL.pm_relation(Sset)
    for roles in itertools.permutations(Sset):
        planar = []
        for tri, coef in REL.items():
            vs = [roles[i] for i in tri]
            if sp.Matrix(vs).rank() == 2: planar.append((tri, coef, vs))
        bases = [(tri, coef, coords_in_basis(vs)) for tri, coef, vs in planar]
        for sgn in itertools.product([1, -1], repeat=3):
            s = (1,) + sgn; ncase += 1
            if pm:
                counts['P'] += 1; res = 'P'
            elif not planar:
                counts['open-nonplanar'] += 1; res = 'open-nonplanar'
            else:
                res = 'open-planar'
                for tri, coef, bas in bases:
                    if bas is None: ok = False; continue
                    F = sum(coef[j] * s[tri[j]] * num_sin(*bas[2][j]) for j in range(3))
                    st, info = analyse(sp.expand(F))
                    if st == 'kill': res = 'planar-kill'; break
                counts[res] += 1
                if res == 'open-planar':
                    tri, coef, bas = bases[0]
                    F = sum(coef[j] * s[tri[j]] * num_sin(*bas[2][j]) for j in range(3))
                    open_planar_examples.setdefault(str(sp.factor(F)), (Sset, roles, s))
            support_status.setdefault(Sset, set()).add(res)
print("    cases (support, roles, signs) for k = (1,1,1): %d" % ncase)
print("    excluded by Theorem P: %d; excluded by a planar triple (torsion, or genus 1 of rank 0 with only degenerate "
      "points, possibly after stage 2): %d; planar triple, not excluded: %d; no planar triple: %d"
      % (counts['P'], counts['planar-kill'], counts['open-planar'], counts['open-nonplanar']))
print("    distinct planar curves F met: %d" % len(curve_cache))
for key, (st, info) in sorted(curve_cache.items(), key=lambda kv: str(kv[0])):
    print("      %-5s %s" % (st, '; '.join('%s [%s]' % (a, b) for a, b in info)))
fully = sum(1 for S_, v in support_status.items() if v <= {'P', 'planar-kill'})
print("    supports (of %d) with every role/sign case excluded: %d" % (len(sup), fully))
if ncase != 177 * 24 * 8: ok = False

# ---------------------------------------------------------------- (3) Theorem Q for all exponents
# Abstract planar triples: angles (A, B, A+B)  [relation vx + vy = vz]  and  (A, A+B, A-B)  [2 vx = vy + vz],
# every coefficient pattern of a relation (unit: (1,1,1); doubled entry in each of the three positions) and every
# sign pattern.  2 * 4 * 8 = 64 polynomials F (sign patterns that differ by a global sign give the same curve).
print("(3) abstract planar triples (independent of the exponents and of the number of primes)")
met2 = set(curve_cache)
allkill = True; nabs = 0; distinct = set(); shown = set()
for name, angs in (("A, B, A+B", [(1, 0), (0, 1), (1, 1)]), ("A, A+B, A-B", [(1, 0), (1, 1), (1, -1)])):
    for coef in ((1, 1, 1), (2, 1, 1), (1, 2, 1), (1, 1, 2)):
        for sg in itertools.product([1, -1], repeat=3):
            F = sp.expand(sum(coef[j] * sg[j] * num_sin(*angs[j]) for j in range(3)))
            st, info = analyse(F); nabs += 1
            key = sp.Poly(F, t1, t2); key = (key if key.LC() > 0 else -key).as_expr(); distinct.add(key)
            if st != 'kill':
                allkill = False
                print("    NOT excluded: angles (%s), coefficients %s, signs %s: %s" % (name, coef, sg, info))
            elif key not in met2 and key not in shown:
                shown.add(key)
                print("    new: angles (%s), coefficients %s, signs %s: %s" % (name, coef, sg, '; '.join('%s [%s]' % ab for ab in info)))
print("    patterns: %d, distinct curves: %d, all excluded: %s; curves not met in part (2): %d"
      % (nabs, len(distinct), allkill, len(distinct - met2)))
if not allkill: ok = False

# ---------------------------------------------------------------- (4) independent brute force on the 64 patterns
# no factorisation, no rank: all rational points (t1, t2) of F = 0 with t1 of height <= HB (and t1 = infinity);
# a point is a counterexample if it is not degenerate and 1 + t1^2, 1 + t2^2 are both rational squares.
from math import isqrt, gcd as _gcd
def is_sq_frac(x):
    n, d = x.numerator, x.denominator
    return n >= 0 and isqrt(n) ** 2 == n and isqrt(d) ** 2 == d
HB = 40
t1vals = sorted(set(Fraction(n, d) for d in range(1, HB + 1) for n in range(-HB, HB + 1)))
npts = nnondeg = ncounter = 0
for key in sorted(distinct, key=str):
    P = sp.Poly(key, t1, t2)
    co = {m: int(c) for m, c in zip(P.monoms(), P.coeffs())}
    for a in t1vals + [None]:
        cj = [Fraction(0)] * 3
        for (i, j), c in co.items():
            if a is None: cj[j] += c if i == 2 else 0
            else: cj[j] += c * a ** i
        c0, c1, c2 = cj
        roots = []
        if c2 == 0 and c1 == 0 and c0 == 0: continue            # a whole line t1 = a (torsion factor)
        if c2 == 0:
            roots.append(None)
            if c1 != 0: roots.append(-c0 / c1)
        else:
            disc = c1 * c1 - 4 * c2 * c0
            if is_sq_frac(disc):
                n, d = disc.numerator, disc.denominator
                r = Fraction(isqrt(n), isqrt(d))
                roots += [(-c1 + r) / (2 * c2), (-c1 - r) / (2 * c2)]
        for b in set(roots):
            npts += 1
            if degenerate_point(a, b) is not None: continue
            nnondeg += 1
            if (a is None or is_sq_frac(1 + a * a)) and (b is None or is_sq_frac(1 + b * b)): ncounter += 1
print("(4) brute force, 32 distinct curves, t1 of height <= %d: rational points %d, of which not degenerate %d, "
      "of which with 1+t1^2 and 1+t2^2 both squares (counterexamples): %d" % (HB, npts, nnondeg, ncounter))
if ncounter: ok = False
print("# matches" if ok else "# DIFFERS")
