"""lf_symbolic.py -- exact symbolic checks over Q(r) for Lemma F (w1 tier-promotion work; an AI model, Claude).

Checks (numbered as in PROOF.md):
  S1  the five forms: leading coefficients, discriminants and pairwise resultants in t are, up to
      non-zero rational constants, products of r, r-1, r+1, r^2+1, W = r^8+14r^4+1 (so the ten roots are
      distinct and finite whenever r(r^4-1)W != 0, r finite);
  S2  the symmetry identities  F_L(-t) = F_U(t), F_0, F_8, F_4 even,  t^2 F_0(1/t) = F_8(t),
      t^2 F_j(1/t) = F_j(t) for j = L, U, 4;
  S3  the conjugation signs  tau.sigma.tau = sigma.iota^|T|  on every piece stable under both
      (monomial maps (t, y) -> (+-t^{+-1}, +-t^e y));
  S4  the 26 pieces and 39 atoms: genera (sum 49 over pieces; atoms of a piece sum to its genus);
      each atom's model is a polynomial over Q[r] whose discriminant (as a binary form) is a non-zero
      polynomial in r (so every atom is smooth of the stated genus over K = Q(r));
  S5  atoms in one class are isomorphic over K: elliptic atoms by equality of the Jacobians
      (j equal, and the c6/c4-twist a square in Q(r)); genus-2 atoms by an explicit transformation
      x -> +-x^{+-1} and a square constant;
  S6  the j-invariants of the 16 elliptic classes as reduced rational functions of r (printed), and
      the two "hidden identities": j(E_08) = j(E_LU) with twist class -1 (= -4 mod squares), and the
      relation of E_04 and E_L4 through a 2-isogeny and the twist by -2 (= -8 mod squares).
"""
from fractions import Fraction as Fr
from itertools import combinations
from lf_model import *
import sys

ok_all = True
def check(cond, msg):
    global ok_all
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        ok_all = False

# ---------------------------------------------------------------- helpers
FACTORS = [("r", P(0, 1)), ("r-1", P(-1, 1)), ("r+1", P(1, 1)), ("r^2+1", S), ("W", W)]

def factor_known(a):
    """write a in Q[r] as c * prod known^e; returns (c, exps) or None if a residual factor remains"""
    if not a:
        return None
    exps = {}
    for nm, f in FACTORS:
        e = 0
        while True:
            q, rem = divmod_(a, f)
            if rem:
                break
            a, e = q, e + 1
        if e:
            exps[nm] = e
    if deg(a) != 0:
        return None
    return a[0], exps

# ---------------------------------------------------------------- S1
print("== S1: leading coefficients, discriminants, resultants of the five forms")
def quad(f):
    return tcoef(f, 2), tcoef(f, 1), tcoef(f, 0)
for j in ORDER:
    a, b, c = quad(F[j])
    check(tdeg(F[j]) == 2, f"F_{j} has t-degree 2")
    fa = factor_known(a)
    disc = sub(mul(b, b), scale(mul(a, c), 4))
    fd = factor_known(disc)
    print(f"   F_{j} = {tstr(F[j])}")
    print(f"   lc = {fa}   disc_t = {fd}")
    check(fa is not None and fd is not None, f"lc and disc of F_{j} are products of known factors")
for j, k in combinations(ORDER, 2):
    a1, b1, c1 = quad(F[j]); a2, b2, c2 = quad(F[k])
    t1 = sub(mul(a1, c2), mul(a2, c1))
    res = sub(mul(t1, t1), mul(sub(mul(a1, b2), mul(a2, b1)), sub(mul(b1, c2), mul(b2, c1))))
    fr = factor_known(res)
    print(f"   Res(F_{j}, F_{k}) = {fr}")
    check(fr is not None and fr[0] != 0, f"Res(F_{j},F_{k}) is a non-zero product of known factors")

# W has no rational root and r^2+1 none: W > 0 on R, r^2+1 > 0.
check(all(c >= 0 for c in W) and W[0] > 0, "W = r^8+14r^4+1 has non-negative coefficients and constant 1, so W(r) >= 1 > 0 for real r")

# ---------------------------------------------------------------- S2
print("== S2: symmetry identities")
check(tneg_t(F["L"]) == F["U"], "F_L(-t) = F_U(t)")
for j in ["0", "8", "4"]:
    check(tneg_t(F[j]) == F[j], f"F_{j}(-t) = F_{j}(t)")
check(treverse(F["0"], 2) == F["8"], "t^2 F_0(1/t) = F_8(t)")
for j in ["L", "U", "4"]:
    check(treverse(F[j], 2) == F[j], f"t^2 F_{j}(1/t) = F_{j}(t)")

# ---------------------------------------------------------------- S3
print("== S3: conjugation signs on pieces stable under sigma and tau")
# a monomial map is (eps, a, delta, e): (t, y) -> (eps * t^a, delta * t^e * y), a = +-1
def comp(g, f):
    """g after f"""
    eps_f, a_f, d_f, e_f = f
    eps_g, a_g, d_g, e_g = g
    # g(f(t,y)) = (eps_g (eps_f t^a_f)^a_g, d_g (eps_f t^a_f)^e_g * d_f t^e_f y)
    eps = eps_g * eps_f          # eps_f = +-1 and a_g = +-1 is odd, so eps_f^a_g = eps_f
    a = a_f * a_g
    d = d_g * (eps_f ** (e_g % 2)) * d_f
    e = a_f * e_g + e_f
    return (eps, a, d, e)
pieces, atoms = build_atoms()
for Tset in pieces:
    if sig(Tset) == Tset and tau(Tset) == Tset:
        k = len(Tset)
        sb = (-1, 1, 1, 0)        # sigma-bar
        tb = (1, -1, 1, -k)       # tau-bar: t -> 1/t, y -> y t^(-k)
        c = comp(tb, comp(sb, tb))
        expect = (-1, 1, (-1) ** k, 0)
        check(c == expect, f"piece {name(Tset)} (|T|={k}): tau.sigma.tau = sigma.iota^{k % 2}  {c}")
        Pt = piece_poly(Tset)
        check(tneg_t(Pt) == Pt and treverse(Pt, 2 * k) == Pt,
              f"piece {name(Tset)}: P_T even and palindromic of formal degree {2*k}")
for Tset in pieces:
    Pt = piece_poly(Tset)
    k = len(Tset)
    check(tneg_t(Pt) == piece_poly(sig(Tset)), f"P_{name(sig(Tset))}(t) = P_{name(Tset)}(-t)")
    check(treverse(Pt, 2 * k) == piece_poly(tau(Tset)), f"P_{name(tau(Tset))}(t) = t^{2*k} P_{name(Tset)}(1/t)")

# ---------------------------------------------------------------- S4
print("== S4: genera and smoothness over K")
gp = {name(Tset): len(Tset) - 1 for Tset in pieces}
check(sum(gp.values()) == 49, f"sum of piece genera = {sum(gp.values())} = 49")
by_piece = {}
for an, pn, f, D, g in atoms:
    by_piece.setdefault(pn, []).append(g)
for pn in gp:
    check(sum(by_piece[pn]) == gp[pn], f"piece {pn}: atom genera {by_piece[pn]} sum to {gp[pn]}")
check(len(atoms) == 39, f"{len(atoms)} atoms")
for an, pn, f, D, g in atoms:
    print(f"   atom {an:11s} piece {pn:5s} genus {g}: y^2 = {tstr(f, 'x')}")
# smoothness over K: the specialisation at r0 = 12201/7360 is a squarefree binary form of formal
# degree D over Q (hence the generic one is too: a resultant that is non-zero at r0 is a non-zero
# element of Q(r)).  Squarefree over Q: gcd(f, f') = 1 and deg f >= D-1.
r0 = Fr(12201, 7360)
for an, pn, f, D, g in atoms:
    f0 = tspec(f, r0)
    sqf = deg(gcd_(f0, deriv(f0))) == 0 and deg(f0) >= D - 1
    check(sqf, f"atom {an}: y^2 = f(x), formal degree {D}, genus {g}; squarefree at r0 (so smooth over K)")

# S4b: discriminants of the atom models as binary forms, as polynomials in r, by exact evaluation
# at enough integer points and interpolation; then factored into the known factors.
def form_disc_at(f0, D):
    """discriminant of the binary form f0 (over Q) of formal degree D, for f0 of exact degree D:
    (-1)^(D(D-1)/2) Res(f0, f0') / lc"""
    assert deg(f0) == D
    return (-1) ** (D * (D - 1) // 2) * resultant(f0, deriv(f0)) / f0[-1]

def interpolate(xs, ys):
    """Lagrange interpolation over Q; returns polynomial (tuple)"""
    res = ()
    for i, (xi, yi) in enumerate(zip(xs, ys)):
        if yi == 0:
            continue
        num = (Fr(1),); den = Fr(1)
        for j, xj in enumerate(xs):
            if j != i:
                num = mul(num, P(-xj, 1)); den *= (xi - xj)
        res = add(res, scale(num, yi / den))
    return res

print("== S4b: discriminants of the 39 atom models (binary forms) as polynomials in r")
for an, pn, f, D, g in atoms:
    # a degree-D form needs the coefficient of x^D: use formal degree D (append 0 if the model has degree D-1)
    cdeg = max(deg(c) for c in f if c)
    N = (2 * D - 2) * cdeg + 1
    xs, ys = [], []
    k = 2
    while len(xs) < N + 5:
        rv = Fr(k)
        k += 1
        f0 = tspec(f, rv)
        if deg(f0) == D:
            xs.append(rv); ys.append(form_disc_at(f0, D))
        elif deg(f0) == D - 1:
            # form with a simple root at infinity: disc_form = lc^2 * disc(affine)  (affine of degree D-1)
            Dm = D - 1
            da = (-1) ** (Dm * (Dm - 1) // 2) * resultant(f0, deriv(f0)) / f0[-1]
            xs.append(rv); ys.append(f0[-1] ** 2 * da)
    poly = interpolate(xs[:N], ys[:N])
    agree = all(ev(poly, x_) == y_ for x_, y_ in zip(xs[N:], ys[N:]))
    fk = factor_known(poly)
    check(agree and fk is not None and fk[0] != 0,
          f"atom {an}: disc = {fk[0] if fk else '?'} * {fk[1] if fk else '?'}  (interpolated from {N} points, {len(xs) - N} extra points agree)")

# ---------------------------------------------------------------- S5
print("== S5: atoms of one class are isomorphic over K")
atom = {a[0]: a for a in atoms}

def rf_is_square(num, den):
    return is_square_Qx(mul(num, den))

def jac_AB(f):
    I, J = quartic_IJ(f)
    return scale(I, -27), scale(J, -27)

def jac_iso(f1, f2):
    A1, B1 = jac_AB(f1); A2, B2 = jac_AB(f2)
    assert A1 and B1 and A2 and B2
    samej = mul(pw(A1, 3), pw(B2, 2)) == mul(pw(A2, 3), pw(B1, 2))
    if not samej:
        return False, "j differs"
    sq = is_square_Qx(mul(mul(B2, A1), mul(B1, A2)))
    return sq, "same j; twist " + ("trivial" if sq else "NON-trivial")

def transform(f, D, kind):
    if kind == "x":
        return f
    if kind == "-x":
        return tneg_t(f)
    if kind == "1/x":
        return treverse(f, D)
    if kind == "-1/x":
        return treverse(tneg_t(f), D)

def proportional_square(f1, f2):
    """f2 = c f1 with c a square in Q(r)?"""
    if tdeg(f1) != tdeg(f2):
        return False
    l1, l2 = f1[-1], f2[-1]
    for a, b in zip(f1, f2):
        if mul(a, l2) != mul(b, l1):
            return False
    return rf_is_square(l2, l1)

for cname, members in CLASSES:
    base = atom[members[0]]
    for m in members[1:]:
        other = atom[m]
        if base[4] == 1:
            okk, why = jac_iso(base[2], other[2])
            check(okk, f"class {cname}: Jac({members[0]}) ~= Jac({m}) over K ({why})")
        else:
            found = None
            for kind in ["x", "-x", "1/x", "-1/x"]:
                if proportional_square(transform(base[2], base[3], kind), other[2]):
                    found = kind
                    break
            check(found is not None, f"class {cname}: {members[0]} ~= {m} over K via x -> {found}")
assert sorted(sum((m for _, m in CLASSES), [])) == sorted(atom), "classes partition the atoms"
print("   classes partition the 39 atoms:", len(CLASSES), "classes,",
      sum(1 for c, m in CLASSES if atom[m[0]][4] == 1), "elliptic")

# ---------------------------------------------------------------- S6
print("== S6: j-invariants of the elliptic classes over Q(r)")
def jinv(f):
    A, B = jac_AB(f)
    num = scale(pw(A, 3), 6912)
    den = add(scale(pw(A, 3), 4), scale(pw(B, 2), 27))
    g = gcd_(num, den)
    num, den = divmod_(num, g)[0], divmod_(den, g)[0]
    c = den[-1]
    return scale(num, 1 / c), scale(den, 1 / c)
J = {}
for cname, members in CLASSES:
    a = atom[members[0]]
    if a[4] == 1:
        J[cname] = jinv(a[2])
        n_, d_ = J[cname]
        print(f"   j({cname}) = ({to_str(n_, 'r')}) / ({to_str(d_, 'r')})   [degrees {deg(n_)}/{deg(d_)}]")
# compare with REV25-C's formula for E': 256(r^2-r+1)^3(r^2+r+1)^3/(r^4(r^2+1)^2)
num = scale(mul(pw(P(1, -1, 1), 3), pw(P(1, 1, 1), 3)), 256)
den = mul(pw(r, 4), pw(S, 2))
check(mul(J["E'"][0], den) == mul(J["E'"][1], num), "j(E') = 256(r^2-r+1)^3(r^2+r+1)^3/(r^4(r^2+1)^2) (agrees with REV25-C's recomputation)")
names = list(J)
for a_, b_ in combinations(names, 2):
    same = mul(J[a_][0], J[b_][1]) == mul(J[b_][0], J[a_][1])
    if same:
        print(f"   equal j: {a_}, {b_}")
# hidden identity 1: E_LU = E_08 twisted by -1 (i.e. by -4)
A1, B1 = jac_AB(atom["08"][2]); A2, B2 = jac_AB(atom["LU"][2])
check(mul(pw(A1, 3), pw(B2, 2)) == mul(pw(A2, 3), pw(B1, 2)), "j(E_08) = j(E_LU)")
u2 = mul(mul(B2, A1), mul(B1, A2))   # (B2 A1)/(B1 A2) up to the square (B1 A2)^2
check(not is_square_Qx(u2) and is_square_Qx(scale(u2, -1)),
      "E_LU is the quadratic twist of E_08 by -1 (= -4 mod squares), not isomorphic over Q(r)")
# hidden identity 2: E_L4 ~ twist by -2 of a 2-isogenous curve of E_04
A, B = jac_AB(atom["04"][2])
# E_04 : Y^2 = X^3 + A X + B.  Find a 2-torsion point e in Q(r) by testing candidates e = k * r^a * (r^2+1)^b.
cands = []
for kk in range(-60, 61):
    for a_ in range(0, 7):
        for b_ in range(0, 4):
            e = scale(mul(pw(r, a_), pw(S, b_)), Fr(kk))
            if not add(add(pw(e, 3), mul(A, e)), B):
                cands.append(e)
print("   2-torsion abscissae of Jac(E_04) found among c*r^a*(r^2+1)^b:", [to_str(e, 'r') for e in cands])
found = False
AL, BL = jac_AB(atom["L4"][2])
for e in cands:
    # move e to 0: Y^2 = X^3 + 3e X^2 + (3e^2 + A) X ;  2-isogenous: Y^2 = X^3 - 6e X^2 + (9e^2 - 4(3e^2+A)) X
    a2, a4 = scale(e, 3), add(scale(mul(e, e), 3), A)
    b2, b4 = scale(a2, -2), sub(mul(a2, a2), scale(a4, 4))
    # short Weierstrass of Y^2 = X^3 + b2 X^2 + b4 X : X -> X - b2/3
    As = sub(b4, scale(mul(b2, b2), Fr(1, 3)))
    Bs = add(scale(pw(b2, 3), Fr(2, 27)), scale(mul(b2, b4), Fr(-1, 3)))
    if mul(pw(As, 3), pw(BL, 2)) == mul(pw(AL, 3), pw(Bs, 2)):
        tw = mul(mul(BL, As), mul(Bs, AL))
        for d in [1, -1, 2, -2]:
            if is_square_Qx(scale(tw, d)):
                print(f"   isogenous curve via e = {to_str(e,'r')}: same j as E_L4, twist class {d}")
                found = (d == -2)
check(found, "E_L4 is the twist by -2 (= -8 mod squares) of a curve 2-isogenous to E_04 over Q(r)")

print("ALL CHECKS PASSED" if ok_all else "SOME CHECK FAILED")
sys.exit(0 if ok_all else 1)
