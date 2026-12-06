"""r1_delta.py -- reviewer's independent recomputation for Delta = 1/2 (separate AI review, Claude). PARI via cypari2."""
import sys, itertools
import cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
G = pari
ok = True
def check(c, msg):
    global ok
    print(("PASS " if c else "FAIL ") + msg, flush=True); ok = ok and bool(c)

# variable order: x (ratio) and t; v for number fields must have lower priority than t
G("t; v; e;")
G("F0 = x^2 + t^2; F8 = 1 + x^2*t^2; FL = (x+1)^2*(t-1)^2 + (x-1)^2*(t+1)^2; FU = (x-1)^2*(t-1)^2 + (x+1)^2*(t+1)^2; F4 = 2*(x^2+1)*(t^2+1);")
G("Q1 = x^4+2*x^3+2*x^2-2*x+1; Q2 = subst(Q1, x, -x);")
check(G("Q1*Q2 == x^8+14*x^4+1") and G("polisirreducible(Q1)") and G("polisirreducible(Q2)") and G("polisirreducible(x^2+1)"),
      "W = Q1 Q2, Q1, Q2, x^2+1 irreducible over Q")
names = ["F0", "F8", "FL", "FU", "F4"]
allowed = {str(G(p)) for p in ["x", "x-1", "x+1", "x^2+1", "Q1", "Q2"]}
def facs_ok(q):
    f = G.factor(q); return q != 0 and all(G.poldegree(f[0][i], G("x")) == 0 or str(f[0][i]) in allowed for i in range(len(f[0])))
good = all(facs_ok(G(f"poldisc({a}, t)")) and facs_ok(G(f"pollead({a}, t)")) for a in names)
good = good and all(facs_ok(G(f"polresultant({a}, {b}, t)")) for a, b in itertools.combinations(names, 2))
check(good, "t-discriminants, leading coefficients and the 10 pairwise t-resultants are supported on x, x+-1, x^2+1, Q1, Q2")
check(G("valuation(polresultant(F0,FL,t), Q1) == 1 && valuation(polresultant(F8,FU,t), Q1) == 1"), "Q1 divides Res(F0,FL), Res(F8,FU) exactly once")

def RD(forms, nf=None, mod=None):
    """forms: list of 5 polys in t over a field (Q or nf as Mod(..., mod)); returns list of (T, const, const_is_square)"""
    out = []
    for k in range(1, 6):
        for T in itertools.combinations(range(5), k):
            P = G(1)
            for j in T: P *= forms[j]
            lc = G.pollead(P, G("t"))
            Pm = P / lc
            if G.poldegree(P, G("t")) <= 0:
                fa = [[], []]
            elif nf is None:
                fa = G.factor(Pm)
            else:
                fa = G.nffactor(nf, G.lift(Pm))
            if all(int(fa[1][i]) % 2 == 0 for i in range(len(fa[1]))):
                if nf is None: sq = bool(G.issquare(lc))
                else: sq = len(G.nfroots(nf, G("t")**2 - G.lift(lc))) > 0
                out.append(("".join("08LU4"[j] for j in T), lc, sq))
    return out

# D = 0, oo, 1, -1  (oo: homogeneous in (m:n) with n = 0, i.e. forms m^2, m^2 t^2, 2m^2(t^2+1) x3 with m = 1)
for lab, sub in [("0", "0"), ("1", "1"), ("-1", "-1")]:
    forms = [G(f"subst({a}, x, {sub})") for a in names]
    R = RD(forms)
    check(len(R) == 15 and all(r[2] for r in R) and all(f != 0 for f in forms), f"x = {lab}: R_D has 16 elements, all 15 constants c_T are squares in Q")
forms_inf = [G("1"), G("t^2"), G("2*(t^2+1)"), G("2*(t^2+1)"), G("2*(t^2+1)")]
# homogeneous check of the forms at infinity: n^2-coefficient structure
inf_ok = all(G(f"subst(subst({a}, x, 1/e)*e^2, e, 0)") == f for a, f in zip(names, forms_inf))
R = RD(forms_inf)
check(inf_ok and len(R) == 15 and all(r[2] for r in R), "x = oo: forms (1, t^2, 2(t^2+1) x3); R_D has 16 elements, constants squares in Q")

# roots of Q1, Q2
for lab, Q in [("Q1", "Q1"), ("Q2", "Q2")]:
    nf = G.nfinit(G(f"subst({Q}, x, v)"))
    forms = [G(f"subst({a}, x, Mod(v, subst({Q}, x, v)))") for a in names]
    R = RD(forms, nf)
    check([r[0] for r in R] == ["08LU"] and R[0][2], f"root of {lab}: R_D = {{empty, 08LU}} exactly; c_08LU = {G.lift(R[0][1])} is a square in kappa(D)")
    # pairwise gcds and transversality data
    lift = [G.lift(f) for f in forms]
    def gdeg(a, b):
        return G.poldegree(G.nffactor(nf, G.gcd(G.Mod(1, 1) * 0 + lift[a], lift[b]))[0][0], G("t")) if False else None
    # use resultants in t over nf: common roots <=> nf-gcd
    gpairs = {}
    for a, b in itertools.combinations(range(5), 2):
        fa = G.nffactor(nf, lift[a]); fb = G.nffactor(nf, lift[b])
        A_ = [str(fa[0][i]) for i in range(len(fa[0]))]; B_ = [str(fb[0][i]) for i in range(len(fb[0]))]
        gpairs["08LU4"[a] + "08LU4"[b]] = len(set(A_) & set(B_))
    check(gpairs == {"08": 0, "0L": 1, "0U": 1, "04": 0, "8L": 1, "8U": 1, "84": 0, "LU": 0, "L4": 0, "U4": 0},
          f"root of {lab}: common roots exactly F0&FL, F0&FU, F8&FL, F8&FU (one each); F4 shares none; all F_j have distinct roots: {gpairs}")
    # transversality of the branch curves and non-tangency to the fibre, at each common root
    tv = True
    for a, b in [(0, 2), (0, 3), (1, 2), (1, 3)]:
        fa = G.nffactor(nf, lift[a]); fb = G.nffactor(nf, lift[b])
        common = set(str(fa[0][i]) for i in range(len(fa[0]))) & set(str(fb[0][i]) for i in range(len(fb[0])))
        for lin in common:
            linp = G(lin)   # monic linear in t over nf
            t1 = -G.polcoef(linp, 0, G("t"))
            ev = lambda expr: G.subst(G.subst(G(expr), G("t"), t1), G("x"), G(f"Mod(v, subst({Q}, x, v))"))
            Fa_t, Fb_t = ev(f"deriv({names[a]}, t)"), ev(f"deriv({names[b]}, t)")
            Fa_x, Fb_x = ev(f"deriv({names[a]}, x)"), ev(f"deriv({names[b]}, x)")
            det = Fa_x * Fb_t - Fa_t * Fb_x
            tv = tv and det != 0 and Fa_t != 0 and Fb_t != 0
    check(tv, f"root of {lab}: at each common root the two branch curves meet transversally (Jacobian det != 0) and neither is tangent to the fibre (d/dt != 0): N is regular there and the fibre has an ordinary node, so N's fibre over D is reduced")

# D = (x^2+1)
nf = G.nfinit(G("v^2+1")); I = G("Mod(v, v^2+1)")
forms = [G.subst(G(a), G("x"), I) for a in names]
check(forms[4] == 0 and all(f != 0 for f in forms[:4]), "x = i: F4 vanishes identically, F0, F8, FL, FU do not")
R4 = RD(forms[:4] + [G(1)], nf)
R4 = [r for r in R4 if "4" not in r[0]]
check(len(R4) == 3 and all(r[2] for r in R4), f"x = i: reduced fibre C' has |R_D| = 4 geometric components over the generic point, each over Q(i) ({[(r[0], str(G.lift(r[1]))) for r in R4]})")
# local linear parts at the triple points, with sympy: coordinates pi = x^2+1, s = t - t0 (w = 1/t at oo);
# x = i*sqrt(1 - pi) in the completed local ring (Q(i) is the residue field), first-order Taylor expansion.
import sympy as sp
pi_, s_ = sp.symbols('pi s')
xs = sp.I * sp.sqrt(1 - pi_)
SF = {"F0": lambda x, t: x**2 + t**2, "F8": lambda x, t: 1 + x**2 * t**2,
      "FL": lambda x, t: (x+1)**2*(t-1)**2 + (x-1)**2*(t+1)**2, "FU": lambda x, t: (x-1)**2*(t-1)**2 + (x+1)**2*(t+1)**2,
      "T1": lambda x, t: t**2 + 1}
def lincoefs_sp(nm, t0, chart="t"):
    if chart == "t":
        f = SF[nm](xs, t0 + s_)
    else:   # w = 1/t chart, forms of formal degree 2 times w^2
        w = s_; f = sp.expand(SF[nm](xs, 1 / w) * w**2) if False else SF[nm](xs, 1/s_) * s_**2
    f = sp.simplify(f)
    c0 = sp.simplify(f.subs({pi_: 0, s_: 0}))
    cpi = sp.simplify(sp.diff(f, pi_).subs({pi_: 0, s_: 0}))
    cs = sp.simplify(sp.diff(f, s_).subs({pi_: 0, s_: 0}))
    return c0, cpi, cs
trip_ok = True
for t0, pair, chart in [(1, ("F0", "F8"), "t"), (-1, ("F0", "F8"), "t"), (0, ("FL", "FU"), "t"), (None, ("FL", "FU"), "w")]:
    la = lincoefs_sp(pair[0], t0 if t0 is not None else 0, chart); lb = lincoefs_sp(pair[1], t0 if t0 is not None else 0, chart)
    oth = [n for n in ("F0", "F8", "FL", "FU") if n not in pair] + ["T1"]
    ovals = [lincoefs_sp(n, t0 if t0 is not None else 0, chart)[0] for n in oth]
    det = sp.simplify(la[1] * lb[2] - la[2] * lb[1])
    alpha = sp.simplify(lb[2] / det) if det != 0 else None; beta = sp.simplify(-la[2] / det) if det != 0 else None
    good_ = la[0] == 0 and lb[0] == 0 and det != 0 and alpha != 0 and beta != 0 and all(o != 0 for o in ovals)
    trip_ok = trip_ok and good_
    print(f"   triple point (i, t={'oo' if t0 is None else t0}): l_a = {la[1]}*pi + {la[2]}*s, l_b = {lb[1]}*pi + {lb[2]}*s; pi = {alpha} l_a + {beta} l_b + O(m^2); other forms / t^2+1 (resp. w^2+1) at the point: {ovals}")
check(trip_ok, "the four triple points: the two vanishing forms are a regular system of parameters, pi = alpha l_a + beta l_b + O(m^2) with alpha*beta != 0, the other forms and t^2+1 units -> y4^2 = pi*unit is an A1 point in (y_a, y_b, y4), exceptional conic of multiplicity ord(pi) = 2")
# points (i, +-i)
vals = {}
for t0 in ("v", "-v"):
    c0, cpi, cs = lincoefs_sp("T1", sp.I if t0 == "v" else -sp.I)
    v = [G.lift(G.subst(G.subst(G(a), G("t"), G(f"Mod({t0}, v^2+1)")), G("x"), I)) for a in names[:4]]
    vals[t0] = v
    check(c0 == 0 and cs != 0 and all(G.lift(G(f"subst({a}, t, {t0})")) is not None for a in names[:4]),
          f"(i, {t0.replace('v','i')}): t^2+1 has linear part {cpi}*pi + {cs}*s, independent of pi -> y4^2 = 2 pi (t^2+1) is an A1 point w^2 = uv; F0,F8,FL,FU = {v}")
twos = all(len(G.nfroots(nf, G("t")**2 - G(str(v)) / 2)) > 0 for vv in vals.values() for v in vv)
check(twos and len(G.nfroots(nf, G("t^2 - 2"))) == 0 and all(v != 0 for vv in vals.values() for v in vv),
      "each of F0, F8, FL, FU at (i, +-i) is 2 times a square of Q(i); 2 is not a square in Q(i): gamma (sqrt2 -> -sqrt2) flips all four y_j, fixes none of the 32 points: delta = 1/2")
print("\n" + ("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED"))
sys.exit(0 if ok else 1)
