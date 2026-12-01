#!/usr/bin/env python3
"""Written by an AI model, not read by a person.

check_genus.py -- referee g3check, independent Riemann-Hurwitz data (cypari2, exact over Q) for
 rows of the genus table of M3_PROOFS.tex: alpha=0 (genus 0), a corner cell line (17), the centre line (1),
 Gamma_+ (5), a+b=sqrt3 (49, over Q(sqrt3) via the norm), and one smooth leaf (dual of the cubic K_c, c = 2;
 the erratum quotes genus 2305 for the preimage).  Points of the normalisation are handled as Galois orbits:
 an irreducible factor over Q of a cell form with odd multiplicity is deg(factor) odd points.
 Side computation (not about the document under review): the values of c for which a smooth leaf has fewer
 than 36 odd points.
Own code.  Run: python3 -I check_genus.py ; last line "# matches"/"# DIFFERS".
"""
import itertools
import cypari2
pari = cypari2.Pari()
OK = True
print("Written by an AI model, not read by a person.  Output of check_genus.py (referee g3check, round 17).")
def chk(label, cond):
    global OK
    OK &= bool(cond)
    print(("[ok]   " if cond else "[FAIL] ") + label)

CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]

def f2rank(vs):
    vs = [int(''.join(map(str, v)), 2) for v in vs]
    r = 0
    basis = []
    for v in vs:
        for bq in basis:
            v = min(v, v ^ bq)
        if v:
            basis.append(v); r += 1
    return r

def rh(forms, base_genus=0, extra_inf=None):
    """forms: dict cell -> PARI polynomial in t (dehomogenised binary form of common degree deg) ; the order at
    t = infinity is deg - degree.  Returns (b, r, genus of a component, number of components)."""
    deg = max(int(pari.poldegree(f)) for f in forms.values())
    cells = list(forms)
    pts = {}                                   # irreducible factor (as string) -> [degree, parity vector]
    for k, c in enumerate(cells):
        fa = pari.factor(forms[c])
        for q, e in zip(fa[0], fa[1]):
            if int(pari.poldegree(q)) == 0:
                continue
            key = str(q / pari.pollead(q))
            pts.setdefault(key, [int(pari.poldegree(q)), [0] * len(cells)])[1][k] = int(e) % 2
        if (deg - int(pari.poldegree(forms[c]))) % 2:
            pts.setdefault('inf', [1, [0] * len(cells)])[1][k] = 1
    odd = [(d, v) for d, v in pts.values() if any(v)]
    b = sum(d for d, v in odd)
    vs = [v for d, v in odd]
    r = f2rank(vs + [[1] * len(cells)]) - 1
    ncomp = 2 ** (len(cells) - 1 - r)
    twog2 = 2**r * (2 * base_genus - 2) + b * 2**(r - 1)
    return b, r, twog2 // 2 + 1, ncomp

t = pari('t')
def ell(c, E, al, be):
    return E + c[0] * al + c[1] * be
rows = {}
rows['alpha=0'] = rh({c: ell(c, 1, 0 * t, t) for c in CELLS})
rows['beta=0'] = rh({c: ell(c, 1, t, 0 * t) for c in CELLS})
rows['corner E+alpha=0'] = rh({c: ell(c, -1 + 0 * t, 1, t) for c in CELLS if c != (1, 0)})
rows['edge E+alpha+beta=0'] = rh({c: ell(c, -1 - t, 1, t) for c in CELLS if c != (1, 1)})
rows['centre E=0'] = rh({c: ell(c, 0 * t, 1, t) for c in CELLS if c != (0, 0)})
# Gamma_+ : 4(a^2 - ab + b^2) = 3, projected from the point (1/2, -1/2) (not the point used in the text):
# (a,b) = (1/2 + s L, -1/2 + L), L = (3 - ... ) solved below
s = pari('s')
# 4((1/2+sL)^2 - (1/2+sL)(-1/2+L) + (-1/2+L)^2) - 3 = L * (4 L (s^2 - s + 1) + (6 s - 6))   =>  L = 6(1-s)/(4(s^2-s+1))
den = 2 * (s**2 - s + 1)
An = den / 2 + s * 3 * (1 - s)       # a = An/den
Bn = -den / 2 + 3 * (1 - s)          # b = Bn/den
chk("own parametrisation lies on Gamma_+", 4 * (An**2 - An * Bn + Bn**2) - 3 * den**2 == 0)
rows['Gamma_+'] = rh({c: pari.subst(ell(c, den, An, Bn), s, t) for c in CELLS})
rows['Gamma_-'] = rh({c: pari.subst(ell(c, den, An, -Bn), s, t) for c in CELLS})
# a + b = sqrt3 : forms 1 + j r3 + (i-j) t over Q(r3); take the norm to Q (a factor of the norm of odd
# multiplicity ... here each form is linear, so its norm is a quadratic, irreducible unless the root is rational)
rows_s3 = {}
x = pari('x')
forms = {}
for c in CELLS:
    i, j = c
    if i == j:
        forms[c] = None                       # constant: vanishes only at infinity (order 1)
    else:
        forms[c] = ((i - j) * t + 1)**2 - 3 * j**2      # norm of (i-j) t + 1 + j sqrt3 ; root t rational iff j = 0
roots = {}
for c, f in forms.items():
    if f is None:
        roots.setdefault('inf', []).append(c)
    else:
        i, j = c
        # the root is t = -(1 + j sqrt3)/(i-j): encode exactly as the pair (rational part, sqrt3 part)
        key = (pari(-1) / (i - j), pari(-j) / (i - j))
        roots.setdefault(str(key), []).append(c)
vs = [[1 if c in cs else 0 for c in CELLS] for cs in roots.values()]
b = len(vs); r = f2rank(vs + [[1] * 9]) - 1
rows['a+b=sqrt3'] = (b, r, (2**r * (-2) + b * 2**(r - 1)) // 2 + 1, 2**(8 - r))
expect = {'alpha=0': (3, 2, 0, 64), 'beta=0': (3, 2, 0, 64), 'corner E+alpha=0': (6, 5, 17, 4),
          'edge E+alpha+beta=0': (5, 4, 5, 8), 'centre E=0': (4, 3, 1, 16), 'Gamma_+': (6, 3, 5, 32),
          'Gamma_-': (6, 3, 5, 32), 'a+b=sqrt3': (7, 6, 49, 4)}
for k, v in rows.items():
    print(f"       {k:22s} b = {v[0]}, r = {v[1]}, genus of each component = {v[2]}, components = {v[3]}")
    chk(f"{k}: equals the table of M3_PROOFS.tex {expect[k]}", v == expect[k])

print("== smooth leaves: Gamma = dual of K_c, c = 3 (generic) and c = 2 (the leaf through double points) ==")
# K_c: F = p^3 + c w^3 - u^2 (p + c w).  The point P of K_c is the tangent line of Gamma^vee = K_c at P, i.e. the
# point (E:alpha:beta) = (-F_u : F_p : -F_w) of Gamma; so l_ij(nu(P)) = -(-i F_p + F_u + j F_w)(P): the polar
# conic of the base point B_ij = [-i:1:j].  K_c is smooth = the normalisation of Gamma (genus 1).
def leaf_data(cval, M):
    X, Y, c = pari('X'), pari('Y'), pari('c')
    p = M[0][0] * X + M[0][1] * Y + M[0][2]
    u = M[1][0] * X + M[1][1] * Y + M[1][2]
    w = M[2][0] * X + M[2][1] * Y + M[2][2]
    cc = cval if cval is not None else c
    F = p**3 + cc * w**3 - u**2 * (p + cc * w)
    Fp, Fu, Fw = 3 * p**2 - u**2, -2 * u * (p + cc * w), cc * (3 * w**2 - u**2)
    out = {}
    for (i, j) in CELLS:
        pol = -i * Fp + Fu + j * Fw
        out[(i, j)] = pari.polresultant(F, pol, X)
    return out
M1 = [[3, 1, 2], [5, -4, 1], [7, 9, 1]]     # line at infinity 73p-20u-17w=0, centre of projection [3:5:7]
M2 = [[2, 5, 1], [-7, 1, 1], [3, -6, 2]]    # line at infinity 39p+27u+37w=0, centre of projection [2:-7:3]
chk('the two changes of coordinates are invertible',
    all(pari.matdet(pari.matrix(3, 3, [e for row in M for e in row])) != 0 for M in (M1, M2)))

def split(R):
    """R (degree 6 in Y) -> (pattern, odd part = product of the irreducible factors of odd multiplicity)."""
    fa = pari.factor(R)
    pat = sorted((int(e), int(pari.poldegree(q, 'Y'))) for q, e in zip(fa[0], fa[1]) if int(pari.poldegree(q, 'Y')) > 0)
    op = pari(1)
    for q, e in zip(fa[0], fa[1]):
        if int(e) % 2 and int(pari.poldegree(q, 'Y')) > 0:
            op *= q
    return pat, op

for cval in (3, 2):
    distinct = {pr: False for pr in itertools.combinations(CELLS, 2)}
    good = True
    for M in (M1, M2):
        res = leaf_data(pari(cval), M)
        parts = {}
        for cl, R in res.items():
            assert int(pari.poldegree(R, 'Y')) == 6, "an intersection point at infinity: change M"
            pat, op = split(R)
            parts[cl] = op
            want = [(1, 3), (3, 1)] if cl == (0, 0) else None
            mult = sorted(e for e, d in pat for _ in range(d))
            good &= (mult == ([1, 1, 1, 3] if cl == (0, 0) else [1, 1, 1, 1, 2]))
        for pr in distinct:
            if int(pari.poldegree(pari.gcd(parts[pr[0]], parts[pr[1]]), 'Y')) == 0:
                distinct[pr] = True
    chk(f"c = {cval}: centre cell: one point of order 3 and 3 simple points; every other cell: one point of order 2 "
        f"and 4 simple points (both projections)", good)
    chk(f"c = {cval}: the odd points of two different cells are distinct (coprime odd parts in a projection), "
        f"so b = 4 + 8*4 = 36 points with parity vectors the nine unit vectors", all(distinct.values()))
b, r, g0 = 36, 8, 1                   # unit vectors e_c, all nine occur: span = F_2^9 contains (1..1), r = 8
g = (2**r * (2 * g0 - 2) + b * 2**(r - 1)) // 2 + 1
print(f"       b = {b}, r = {r}, components = {2**(8 - r)}, genus = {g}")
chk("the preimage of the leaf (c = 3, and also the special c = 2) is irreducible of geometric genus 2305", g == 2305)

print("== side computation (not about M3_PROOFS.tex): values of c where the odd part of some cell is not squarefree ==")
common = None
for M in (M1, M2):
    res = leaf_data(None, M)
    bad = set()
    for cl, R in res.items():
        rad = R / pari.gcd(R, pari.deriv(R, 'Y'))      # radical over Q(c): generic points B_c + 4 (or 3) others
        for q in pari.factor(pari.poldisc(rad, 'Y'))[0]:
            if int(pari.poldegree(q, 'c')) > 0:
                bad.add(str(q))
    common = bad if common is None else (common & bad)
print("       factors in c of the discriminants common to both projections:", sorted(common))
chk("the multiplicity pattern degenerates only for c in {0, 1, -1}: 36 odd points, genus 2305, for every smooth leaf "
    "(computed with two projections; a projection artefact common to both would show as an extra factor)",
    common == {'c', 'c - 1', 'c + 1'})
print("# matches" if OK else "# DIFFERS")
