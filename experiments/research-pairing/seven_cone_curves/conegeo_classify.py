"""Written by an AI model, not read by a person.

Classification of the residual cone curves (statements 7H-G-1 to 7H-G-5 of CONE_CURVES.md).

Part A  counts: supports with an OPEN[cone] sign pattern in ../seven_goal_eliminations/residual_k6_l6_round13b.txt.
Part B  the derivation of (C) from relation (E): for every (support, sign pattern) and several pairs of Gaussian
        integers (a, b), T_6 = sum eps_x (G_x^2 - conj G_x^2) is compared exactly with 2 i e^2 sum eps_x Im(Z^alpha W^beta)
        and with the reduced model R_{m,eta}(t, r) evaluated at the image point of the lattice torus.
Part C  for every distinct invariant (m; eta): the reduced model, bidegree, Newton polygon (hexagon or
        parallelogram), factorisation over Q and Q(i) (PARI), singular points in the torus (PARI resultants,
        then gcd over the number field of each candidate), and the genus (= number of interior lattice points
        when there is no singular point in the torus; statement 7H-G-3).
Part E  for the models with genus (2A-1)(2B-1): no singular point of R(t, r) = 0 on P^1 x P^1 (a second,
        independent derivation of the genus), with the two other models as a control.
Part D  translations by 2-torsion points of the lattice torus identify sign patterns (checked as polynomial
        identities), and the table per support.

Uses PARI through cypari2 (no Sage).  Run from the repository root:
    python3 -I experiments/research-pairing/seven_cone_curves/conegeo_classify.py
Run time about 1 minute.  Last line: '# matches' if every internal check holds.
"""
import random
import sys
from math import gcd
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import conegeo_lib as L   # noqa: E402
import cypari2            # noqa: E402

print("Written by an AI model, not read by a person.")
pari = cypari2.Pari()
pari.allocatemem(2 * 10**9)
ok = True


def check(cond, msg):
    global ok
    if not cond:
        ok = False
        print("CHECK FAILED:", msg)


# ----------------------------------------------------------------------------------------------------- Part A
cases = L.cone_cases()
n2a = sum(1 for c in cases if c[3].startswith("2a"))
n2b = sum(1 for c in cases if c[3] == "2b")
npat = sum(len(c[4]) for c in cases)
fam = {}
for k, l, vs, sh, op in cases:
    f = L.family(vs)
    fam.setdefault(f, [0, 0])
    fam[f][0] += 1
    fam[f][1] += len(op)
print("Part A. supports with an OPEN[cone] pattern: %d = %d (2a interior) + %d (2b); open sign patterns: %d" % (len(cases), n2a, n2b, npat))
print("        families (supports, patterns):", dict(sorted((k, tuple(v)) for k, v in fam.items())))
check((len(cases), n2a, n2b, npat) == (34, 9, 25, 112), "counts")
check(fam == {"diagonal": [3, 12], "symmetric": [3, 12], "other": [28, 88]}, "families")

# ----------------------------------------------------------------------------------------------------- Part B
def gpow(z, n):
    r = (1, 0)
    for _ in range(n):
        r = L.gi_mul(r, z)
    return r


def T6_over_2i(k, l, vs, eps, a, b):
    """sum eps_x Im(G_x^2), G_x = a^(k+alpha) abar^(k-alpha) b^(l+beta) bbar^(l-beta)."""
    ab, bb = (a[0], -a[1]), (b[0], -b[1])
    tot = 0
    for (al, be), e in zip(vs, eps):
        G = L.gi_mul(L.gi_mul(gpow(a, k + al), gpow(ab, k - al)), L.gi_mul(gpow(b, l + be), gpow(bb, l - be)))
        tot += e * L.gi_mul(G, G)[1]
    return tot


def torus_point(a):
    """Z = (a/abar)^2 as a pair of Fractions."""
    n = a[0] * a[0] + a[1] * a[1]
    z0 = (Fraction(a[0] * a[0] - a[1] * a[1], n), Fraction(2 * a[0] * a[1], n))
    return L.cmul(z0, z0)


def circle_param(X):
    """t with X = (1 + i t)/(1 - i t), or None for X = -1."""
    if X[0] == -1:
        return None
    return X[1] / (1 + X[0])


def eval_dict(R, t, r):
    return sum(c * t**i * r**j for (i, j), c in R.items())


models = {}        # (m, eta) -> dict of data


def model(m, eta):
    key = (m, eta)
    if key not in models:
        ws = L.canonical_triple(m) if m[0] > 0 else None
        if ws is None:
            models[key] = None
        else:
            R, cont, bideg = L.circle_model(ws, eta)
            models[key] = {"ws": ws, "R": R, "cont": cont, "bideg": bideg}
    return models[key]


def transfer(vs, eps):
    """The invariant and the two characters (p, q), (p', q') with X = Z^p W^q, Y = Z^p' W^q'."""
    g, m, eta, perm, flips, glob = L.invariant(vs, eps)
    md = model(m, eta)
    if md is None:
        return g, m, eta, glob, None
    ws = md["ws"]
    us = [(flips[j] * vs[perm[j]][0], flips[j] * vs[perm[j]][1]) for j in range(3)]
    # linear map with u_j -> w_j ; its inverse sends e_1, e_2 to vectors of the support lattice
    d = L.det(ws[0], ws[1])
    chars = []
    for e in ((1, 0), (0, 1)):
        x = Fraction(L.det(e, ws[1]), d)
        y = Fraction(L.det(ws[0], e), d)
        vec = (x * us[0][0] + y * us[1][0], x * us[0][1] + y * us[1][1])
        assert vec[0].denominator == 1 and vec[1].denominator == 1
        chars.append((int(vec[0]), int(vec[1])))
    # consistency: u_3 -> w_3
    for u, w in zip(us, ws):
        img = (Fraction(L.det(u, chars[1]), L.det(chars[0], chars[1])), Fraction(L.det(chars[0], u), L.det(chars[0], chars[1])))
        assert img == w, (u, w, img)
    return g, m, eta, glob, chars


rng = random.Random(20261129)
nB = 0
nB_model = 0
per_case = {}
for k, l, vs, sh, op in cases:
    for eps in op:
        g, m, eta, glob, chars = transfer(vs, eps)
        per_case[(k, l, tuple(vs), eps)] = (g, m, eta, glob, chars)
        for _ in range(6):
            while True:
                a = (rng.randint(-9, 9), rng.randint(-9, 9))
                b = (rng.randint(-9, 9), rng.randint(-9, 9))
                if a != (0, 0) and b != (0, 0):
                    break
            e2 = (a[0]**2 + a[1]**2)**(2 * k) * (b[0]**2 + b[1]**2)**(2 * l)
            lhs = Fraction(T6_over_2i(k, l, vs, eps, a, b), e2)
            Z, W = torus_point(a), torus_point(b)
            rhs = sum(e * L.cmul(L.cpow(Z, al), L.cpow(W, be))[1] for (al, be), e in zip(vs, eps))
            check(lhs == rhs, "(E) versus (C) %s %s" % (vs, eps))
            nB += 1
            if chars is not None:
                md = model(m, eta)
                X = L.cmul(L.cpow(Z, chars[0][0]), L.cpow(W, chars[0][1]))
                Y = L.cmul(L.cpow(Z, chars[1][0]), L.cpow(W, chars[1][1]))
                t, r = circle_param(X), circle_param(Y)
                if t is None or r is None:
                    continue
                A2, B2 = md["bideg"]
                val = Fraction(md["cont"] * eval_dict(md["R"], t, r)) / ((1 + t * t)**(A2 // 2) * (1 + r * r)**(B2 // 2))
                check(val * glob == rhs, "reduced model %s %s" % (vs, eps))
                nB_model += 1
print("Part B. (E)/(2 i e^2) = (C): %d exact evaluations (112 patterns x 6 pairs of Gaussian integers with entries in -9..9);" % nB)
print("        reduced model R_{m,eta}(t, r) at the image point agrees: %d evaluations (the diagonal family is excluded: one minor is 0)" % nB_model)

# ----------------------------------------------------------------------------------------------------- Part C
def pari_poly(R, x="X", y="Y"):
    return pari(L.poly_str(R, x, y))


def singular_points_in_torus(F):
    """Number of singular points in the torus (X Y != 0), over Q-bar, of the curve F = 0 (F a dictionary
    (i, j) -> coefficient of X^i Y^j, or a PARI polynomial in X, Y), counted with the degree of the gcd, found
    exactly: the resultants in Y of F with X dF/dX and with Y dF/dY, their gcd, then for each irreducible factor
    h(X) != X of the gcd the gcd in Y of the three polynomials over Q[X]/h."""
    pF = pari_poly(F) if isinstance(F, dict) else F
    pFx = pari("X") * pari.deriv(pF, "X")
    pFy = pari("Y") * pari.deriv(pF, "Y")
    r1 = pari.polresultant(pF, pFx, "Y")
    r2 = pari.polresultant(pF, pFy, "Y")
    if r1 == 0 or r2 == 0:
        return None, "resultant identically zero"
    gg = pari.gcd(r1, r2)
    count = 0
    cand_deg = 0
    fa = pari.factor(gg)
    for h in fa[0]:
        if pari.poldegree(h) == 0 or h == pari("X"):
            continue
        cand_deg += int(pari.poldegree(h))
        hm = pari.subst(h, "X", "th")
        sub = lambda P: pari.subst(P, "X", pari.Mod("th", hm))
        d = pari.gcd(pari.gcd(sub(pF), sub(pFx)), sub(pFy))
        dd = int(pari.poldegree(d, "Y")) - int(pari.valuation(d, "Y"))      # remove powers of Y
        count += dd * int(pari.poldegree(h))
    return count, "degree of the gcd of the two resultants outside X = 0: %d" % cand_deg


def torus_singularities(ws, eta):
    """The same for F = X^A Y^B sum eta_j (chi_w_j - chi_-w_j); multiplying by the monomial X^A Y^B changes
    X dF/dX only by a multiple of F, so the common zeros in the torus are the same."""
    F, (A, B) = L.laurent_model(ws, eta)
    return singular_points_in_torus(F)


def poly_from_factors(factors):
    """Product of dictionary polynomials."""
    out = {(0, 0): 1}
    for f in factors:
        new = {}
        for k1, c1 in out.items():
            for k2, c2 in f.items():
                k = (k1[0] + k2[0], k1[1] + k2[1])
                new[k] = new.get(k, 0) + c1 * c2
        out = {k: v for k, v in new.items() if v}
    return out


# positive controls of the singular-point finder
# (1) (X-2)^2 - (Y-3)^2 (Y+1): one node, at (2, 3);  (2) (X^2 + Y^2 - 5)(X Y - 2): four nodes (1,2), (2,1), (-1,-2), (-2,-1);
# (3) the product of two of the cone curves, (6,20,21) with eta (1,1,1) and (1,-1,1): singular exactly at their common
#     points in the torus, whose number is computed independently as the degree of a resultant gcd below.
ctrl1 = poly_from_factors([{(1, 0): 1, (0, 0): -2}, {(1, 0): 1, (0, 0): -2}])
c1b = poly_from_factors([{(0, 1): 1, (0, 0): -3}, {(0, 1): 1, (0, 0): -3}, {(0, 1): 1, (0, 0): 1}])
for kk, vv in c1b.items():
    ctrl1[kk] = ctrl1.get(kk, 0) - vv
ctrl2 = poly_from_factors([{(2, 0): 1, (0, 2): 1, (0, 0): -5}, {(1, 1): 1, (0, 0): -2}])
n1 = singular_points_in_torus(ctrl1)[0]
n2 = singular_points_in_torus(ctrl2)[0]
wsc = L.canonical_triple((6, 20, 21))
Fa = L.laurent_model(wsc, (1, 1, 1))[0]
Fb = L.laurent_model(wsc, (1, -1, 1))[0]
n3 = singular_points_in_torus(poly_from_factors([Fa, Fb]))[0]
# independent count of the common points of Fa and Fb in the torus: Fa +- Fb are binomial-type; use resultants
ra = pari.polresultant(pari_poly(Fa), pari_poly(Fb), "Y")
ncommon = 0
for h in pari.factor(ra)[0]:
    if pari.poldegree(h) == 0 or h == pari("X"):
        continue
    hm = pari.subst(h, "X", "th")
    sub = lambda P: pari.subst(P, "X", pari.Mod("th", hm))
    d = pari.gcd(sub(pari_poly(Fa)), sub(pari_poly(Fb)))
    ncommon += (int(pari.poldegree(d, "Y")) - int(pari.valuation(d, "Y"))) * int(pari.poldegree(h))
print("Control of the singular-point finder: nodal cubic %s (expected 1); two conics %s (expected 4); product of two cone curves %s (expected = number of their common points in the torus, %d)" % (n1, n2, n3, ncommon))
check(n1 == 1 and n2 == 4 and n3 == ncommon and ncommon > 0, "controls of the singular-point finder")


def describe(m, eta):
    md = model(m, eta)
    ws = md["ws"]
    hull, area2, Bd, interior, edges = L.polygon_data(ws)
    md["polygon"] = "hexagon" if len(hull) == 6 else ("parallelogram" if len(hull) == 4 else "%d-gon" % len(hull))
    md["interior"] = interior
    md["area2"] = area2
    md["edges"] = sorted(e[2] for e in edges[: len(edges) // 2])
    md["edge_support"] = max(e[3] for e in edges)
    pR = pari(L.poly_str(md["R"]))
    fq = pari.factor(pR)
    md["factors_Q"] = [(str(pari.poldegree(f, "t")), str(pari.poldegree(f, "r")), int(e)) for f, e in zip(fq[0], fq[1])]
    fi = pari.factor(pR, "I")
    md["factors_Qi"] = [(str(pari.poldegree(f, "t")), str(pari.poldegree(f, "r")), int(e)) for f, e in zip(fi[0], fi[1])]
    if len(set(m)) == 3:
        ns, note = torus_singularities(ws, eta)
    else:
        # symmetric family: the Laurent polynomial has the factor Y - 1 or Y + 1 (a coset of a subtorus)
        F, (A, B) = L.laurent_model(ws, eta)
        fl = pari.factor(pari_poly(F))
        lin = [f for f in fl[0] if pari.poldegree(f, "X") == 0]
        quad = [f for f in fl[0] if pari.poldegree(f, "X") == 2]
        gres = "?"
        if len(quad) == 1 and len(fl[0]) == len(lin) + 1:
            # residual component: a double cover of the Y-line; branch points = zeros of odd order of the discriminant
            disc = pari.poldisc(quad[0], "X")
            fd = pari.factor(disc)
            nbr = sum(int(pari.poldegree(h)) for h, e in zip(fd[0], fd[1]) if int(e) % 2 == 1 and pari.poldegree(h) > 0)
            if int(pari.poldegree(disc)) % 2 == 1:
                nbr += 1
            gres = str((nbr - 2) // 2)
            md["residual_genus"] = (nbr - 2) // 2
        ns = "not computed; Laurent factors " + ", ".join(str(f) for f in lin) + "; residual component quadratic in X of genus " + gres
        note = ""
    md["nsing"] = ns
    md["sing_note"] = note
    md["degR"] = (max(i for i, j in md["R"]), max(j for i, j in md["R"]))


keys = sorted(k for k in models if models[k] is not None)
print("Part C. distinct invariants (m; eta) with all minors non-zero: %d (the diagonal family has a zero minor and is left to the sibling agent)" % len(keys))
print("  m | eta | vectors w_1 w_2 w_3 | bidegree of R(t,r) | content | factors over Q (deg_t, deg_r, mult) | over Q(i) | polygon | 2*area | edge lengths | interior points | singular points in torus")
for key in keys:
    describe(*key)
    md = models[key]
    print("  %s | %s | %s | %s | %d | %s | %s | %s | %d | %s | %d | %s" % (
        key[0], key[1], md["ws"], md["degR"], md["cont"], md["factors_Q"], md["factors_Qi"], md["polygon"], md["area2"],
        md["edges"], md["interior"], md["nsing"]))
    if len(set(key[0])) == 3:
        m1, m2, m3 = key[0]
        if m3 < m1 + m2:
            formula = m1 + m2 + m3 + 1 - gcd(m1, m2 - m3) - gcd(m2, m1 - m3) - gcd(m3, m1 - m2)
            check(md["polygon"] == "hexagon", "hexagon expected")
        else:
            formula = 2 * m3 + 1 - gcd(m3, m1 + m2) - gcd(m3, m1 - m2)
            check(md["polygon"] == "parallelogram", "parallelogram expected")
        check(formula == md["interior"], "interior point formula %s" % (key[0],))
        check(md["degR"] == md["bideg"], "bidegree")
        check(md["edge_support"] == 2, "an edge of the polygon carries more than two monomials")
nonsep = [key for key in keys if len(set(key[0])) == 3]
sep = [key for key in keys if len(set(key[0])) < 3]
smooth = [key for key in nonsep if models[key]["nsing"] == 0]
irr = [key for key in nonsep if len(models[key]["factors_Q"]) == 1 and len(models[key]["factors_Qi"]) == 1]
print("  non-separable invariants: %d; no singular point in the torus: %d; R irreducible over Q and Q(i): %d" % (len(nonsep), len(smooth), len(irr)))
print("  separable (symmetric family, two equal minors) invariants: %d; Laurent polynomial divisible by Y - 1 or Y + 1: %d" % (
    len(sep), sum(1 for key in sep if "Y" in str(models[key]["nsing"]))))
print("  (in R(t, r) the component Y = 1 is the factor r and the component Y = -1 is r = infinity, a drop of the degree in r)")
check(all("Y" in str(models[key]["nsing"]) for key in sep), "symmetric family: coset component")
check(len(nonsep) == 36 and len(smooth) == 36 and len(irr) == 36, "36 non-separable invariants, all smooth and irreducible")

# ----------------------------------------------------------------------------------------------------- Part E
# Second derivation of the genus for the models with I = (2A-1)(2B-1): R(t, r) = 0 has no singular point on
# P^1 x P^1 (over Q-bar), so it is a smooth curve of bidegree (2A, 2B), of genus (2A-1)(2B-1) by adjunction.
# Each P^1 is covered by two 'tori': t = X + 2 (misses t = 2, infinity) and t = (5X + 3)/(X + 1) (misses t = 3, 5).
def chart(expr, var, which, deg):
    if which == 0:
        return pari.subst(expr, var, pari("%s + 2" % ("X" if var == "t" else "Y")))
    v = "X" if var == "t" else "Y"
    return pari.subst(expr, var, pari("(5*%s + 3)/(%s + 1)" % (v, v))) * pari("(%s + 1)^%d" % (v, deg))


nE = nE_smooth = 0
for key in nonsep:
    md = models[key]
    if md["interior"] != (md["bideg"][0] - 1) * (md["bideg"][1] - 1):
        continue
    nE += 1
    pR = pari(L.poly_str(md["R"]))
    tot = 0
    for ct in (0, 1):
        for cr in (0, 1):
            P = chart(chart(pR, "t", ct, md["bideg"][0]), "r", cr, md["bideg"][1])
            ns, note = singular_points_in_torus(P)
            if ns is None:
                tot = None
                break
            tot += ns
        if tot is None:
            break
    if tot == 0:
        nE_smooth += 1
print("Part E. models with I = (2A-1)(2B-1): %d; of these with no singular point on P^1 x P^1 (four charts, exact): %d" % (nE, nE_smooth))
check(nE == 34 and nE_smooth == 34, "smooth on P^1 x P^1")
# control: the two models of m = (1, 19, 24) must have singular points on P^1 x P^1 (genus 39 < 63)
for key in nonsep:
    md = models[key]
    if key[0] == (1, 19, 24):
        pR = pari(L.poly_str(md["R"]))
        tot = 0
        for ct in (0, 1):
            for cr in (0, 1):
                tot += singular_points_in_torus(chart(chart(pR, "t", ct, md["bideg"][0]), "r", cr, md["bideg"][1]))[0]
        print("  control: m = (1, 19, 24), eta = %s: singular points found in the four charts (with repetition): %d" % (key[1], tot))
        check(tot > 0, "control (1,19,24)")

# ----------------------------------------------------------------------------------------------------- Part D
def translate(R, bideg, st, sr):
    """R(t', r') with t' = -1/t if st = -1 (X -> -X), same for r; multiplied by t^(2A), r^(2B)."""
    out = {}
    for (i, j), c in R.items():
        i2, j2 = i, j
        if st < 0:
            c = c * (-1)**i
            i2 = bideg[0] - i
        if sr < 0:
            c = c * (-1)**j
            j2 = bideg[1] - j
        out[(i2, j2)] = c
    return out


classes = {}
for key in nonsep:
    m, eta = key
    md = models[key]
    ws = md["ws"]
    orbit = set()
    for st in (1, -1):
        for sr in (1, -1):
            eta2 = tuple(e * (st if a % 2 else 1) * (sr if b % 2 else 1) for (a, b), e in zip(ws, eta))
            if eta2[2] < 0:
                eta2 = tuple(-e for e in eta2)
            orbit.add(eta2)
            if (m, eta2) in models:
                R2 = translate(md["R"], md["bideg"], st, sr)
                R3 = models[(m, eta2)]["R"]
                same = R2 == R3 or R2 == {k: -v for k, v in R3.items()}
                check(same, "translation identity %s %s -> %s" % (m, eta, eta2))
    rep = min(orbit)
    classes.setdefault((m, rep), []).append(eta)
print("Part D. classes of the 36 non-separable invariants under translation by the 2-torsion points of the lattice torus: %d" % len(classes))
for (m, rep), etas in sorted(classes.items()):
    md = models[(m, etas[0])]
    par = "".join("o" if x % 2 else "e" for x in m)
    print("  m = %s (parities %s), sign classes present %s -> one curve; polygon %s, genus %d" % (m, par, sorted(etas), md["polygon"], md["interior"]))
check(len(classes) == 12, "12 classes")

print("Table per support (k l | support | shape | family | index g | m | per open sign pattern: eta, X = Z^p W^q and Y = Z^p' W^q' as (p,q),(p',q') | genus of C_Lambda | genus of the curve in the (Z,W)-torus | of the curve in (pi/pibar, sigma/sigmabar))")
ntab = 0
n_smooth_bidegree = 0
deficits = {}
for k, l, vs, sh, op in cases:
    f = L.family(vs)
    cells = []
    gen = "-"
    g = L.invariant(vs, op[0])[0]
    m = L.invariant(vs, op[0])[1]
    # genus upstairs: interior points of the polygon of the support itself in Z^2 and of the doubled polygon
    hull, area2, Bd, interior_up, edges = L.polygon_data(vs)
    vs2 = [(2 * v[0], 2 * v[1]) for v in vs]
    interior_up2 = L.polygon_data(vs2)[3]
    for eps in op:
        g, m, eta, glob, chars = per_case[(k, l, tuple(vs), eps)]
        cells.append("%s: eta=%s%s" % (eps, eta, "" if chars is None else " X,Y=%s,%s" % (chars[0], chars[1])))
        if chars is not None:
            gen = str(models[(m, eta)]["interior"])
    print("  %d %d | %s | %s | %s | %d | %s | %s | %s | %d | %d" % (k, l, " ".join(str(v) for v in vs), sh, f, g, m, "; ".join(cells), gen, interior_up, interior_up2))
    ntab += 1
    if f == "other":
        # the polygon of the support contains every interior lattice point of the rectangle [-k, k] x [-l, l]
        check(interior_up == (2 * k - 1) * (2 * l - 1), "rectangle %s" % (vs,))
        n_smooth_bidegree += 1
        deficit = (4 * k - 1) * (4 * l - 1) - interior_up2
        deficits[deficit] = deficits.get(deficit, 0) + 1
        check(deficit >= 0 and (deficit == 0) == sh.startswith("2a"), "block-level deficit %s" % (vs,))
check(ntab == 34, "34 rows")
# the exchange of the two primes (swap of the coordinates) must map the list to itself, open patterns to open patterns
def norm_vec(v):
    return v if (v[0] > 0 or (v[0] == 0 and v[1] > 0)) else (-v[0], -v[1])


index = {}
for k, l, vs, sh, op in cases:
    index[(k, l, frozenset(norm_vec(v) for v in vs))] = (vs, op)
nmirror = 0
for k, l, vs, sh, op in cases:
    sw = [(v[1], v[0]) for v in vs]
    key = (l, k, frozenset(norm_vec(v) for v in sw))
    check(key in index, "mirror support missing %s" % (vs,))
    if key not in index:
        continue
    vs2, op2 = index[key]
    img = set()
    for eps in op:
        e2 = []
        for v2 in vs2:
            j = [norm_vec(x) for x in sw].index(v2)
            e2.append(eps[j] * (1 if sw[j] == v2 else -1))
        if e2[0] < 0:
            e2 = [-x for x in e2]
        img.add(tuple(e2))
    check(img == set(op2), "mirror patterns %s" % (vs,))
    nmirror += 1
print("  exchange of the two primes: %d supports are mapped to supports of the list with the open sign patterns mapped to the open sign patterns (a test of the sign convention of the list)" % nmirror)
print("  (the last two columns are the numbers of interior lattice points of the polygon of the support in Z^2 and of the doubled polygon; they are the genera when the curve is smooth in the torus, which holds for the 'other' family because an isogeny of tori is etale)")
print("  non-separable supports for which the genus at the (Z,W) level equals (2k-1)(2l-1), the arithmetic genus of bidegree (2k, 2l) on P^1 x P^1: %d of 28" % n_smooth_bidegree)
print("  (so there the curve (C) is a smooth curve of bidegree (2k, 2l) on P^1 x P^1; at the block level (4k-1)(4l-1) minus the genus is 0 for the six 2a supports and positive for the 2b supports; distribution {deficit: supports} = %s)" % dict(sorted(deficits.items())))
nred = sum(1 for key in nonsep if models[key]["interior"] == (models[key]["bideg"][0] - 1) * (models[key]["bideg"][1] - 1))
print("  reduced models R_{m,eta} whose genus equals (2A-1)(2B-1) (smooth of bidegree (2A, 2B) on P^1 x P^1): %d of 36 (the exceptions have m = (1, 19, 24))" % nred)
check(nred == 34 and n_smooth_bidegree == 28, "smooth bidegree counts")
print("# matches" if ok else "# DIFFERS")
