"""r1_lemmaf.py -- reviewer's independent recomputation for Lemma F (separate AI review, Claude).
PARI (cypari2) for everything; does not import the writer's code except, in part Z, to compare models.
Usage: python3 -I r1_lemmaf.py [path_to_writer_lemma_f_folder]
"""
import sys, itertools
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2 * 10**9)
G = lambda s: pari(s)
ok = True
def check(c, msg):
    global ok
    print(("PASS " if c else "FAIL ") + msg, flush=True)
    ok = ok and bool(c)

# variables: x, y exist with top priority; create t, s, r below them
G("t; s; r;")
G("F0 = r^2 + t^2; F8 = 1 + r^2*t^2; FL = (r+1)^2*(t-1)^2 + (r-1)^2*(t+1)^2;"
  "FU = (r-1)^2*(t-1)^2 + (r+1)^2*(t+1)^2; F4 = 2*(r^2+1)*(t^2+1);")
FORMS = {'0': G("F0"), '8': G("F8"), 'L': G("FL"), 'U': G("FU"), '4': G("F4")}
ORDER = "08LU4"
X, T, Sv, Rv = G("x"), G("t"), G("s"), G("r")

def evensub(f, v):
    """f even in v -> g with f = g(v^2), as polynomial in x"""
    g = pari.substpol(f, v**2, X)
    assert pari.subst(g, X, v**2) == f
    return g

def tauform(f, D):
    """(1-s)^D f((1+s)/(1-s)) (f in t, formal degree D); must be even in s"""
    q = pari.simplify(pari.subst(f, T, (1 + Sv) / (1 - Sv)) * (1 - Sv)**D)
    assert pari.subst(q, Sv, -Sv) == q
    return q

def piece(Tset):
    f = G(1)
    for j in Tset: f *= FORMS[j]
    return f

atoms = []      # (name, piece, poly in x over Q[r], D)
pieces = []
for k in range(2, 6):
    for c in itertools.combinations(ORDER, k):
        nm = "".join(c); P = piece(c); D = 2 * k
        pieces.append((nm, P, D))
        sig = (('L' in c) == ('U' in c)); tau = (('0' in c) == ('8' in c))
        if k == 2:
            atoms.append((nm, nm, pari.subst(P, T, X), 4)); continue
        if nm == "08LU":
            g = evensub(P, T); atoms.append((nm + "/s", nm, g, 4))
            q = tauform(pari.subst(X * g, X, T), 6); h = evensub(q, Sv)
            atoms.append((nm + "/si/t", nm, h, 4)); atoms.append((nm + "/si/ti", nm, X * h, 4)); continue
        if sig:
            g = evensub(P, T)
            Dg = 2 * ((pari.poldegree(g, X) + 1) // 2); Dx = 2 * ((pari.poldegree(X * g, X) + 1) // 2)
            atoms.append((nm + "/s", nm, g, Dg)); atoms.append((nm + "/si", nm, X * g, Dx)); continue
        if tau:
            q = tauform(P, D); h = evensub(q, Sv)
            Dg = 2 * ((pari.poldegree(h, X) + 1) // 2); Dx = 2 * ((pari.poldegree(X * h, X) + 1) // 2)
            atoms.append((nm + "/t", nm, h, Dg)); atoms.append((nm + "/ti", nm, X * h, Dx)); continue
        atoms.append((nm, nm, pari.subst(P, T, X), 6))
gen = {a[0]: a[3] // 2 - 1 for a in atoms}
check(len(atoms) == 39 and sum(1 for a in atoms if gen[a[0]] == 1) == 29 and sum(1 for a in atoms if gen[a[0]] == 2) == 10,
      f"39 atoms: {sum(1 for a in atoms if gen[a[0]]==1)} of genus 1, {sum(1 for a in atoms if gen[a[0]]==2)} of genus 2")
for nm, P, D in pieces:
    gs = sum(gen[a[0]] for a in atoms if a[1] == nm)
    if gs != len(nm) - 1: check(False, f"genera of {nm}")
check(sum(len(nm) - 1 for nm, _, _ in pieces) == 49, "sum of piece genera 49")

CLASSES = [("E_0L", ["0L", "0U", "8L", "8U"]), ("E_04", ["04", "84"]), ("E_L4", ["L4", "U4"]), ("E_08", ["08"]),
    ("E_LU", ["LU"]), ("E'", ["084/s", "084/si"]), ("E''", ["LU4/s", "LU4/si"]), ("E_1", ["0LU/s", "8LU/si"]),
    ("E_2", ["0LU/si", "8LU/s"]), ("E_t1", ["08L/t", "08U/ti"]), ("E_t2", ["08L/ti", "08U/t"]),
    ("A_2", ["0L4", "0U4", "8L4", "8U4"]), ("E(08LU)", ["08LU/s"]), ("E_a", ["08LU/si/t"]), ("E_b", ["08LU/si/ti"]),
    ("E(LU04)", ["0LU4/s", "8LU4/s"]), ("B(LU04)", ["0LU4/si", "8LU4/si"]), ("E(08L4)", ["08L4/t", "08U4/t"]),
    ("B(08L4)", ["08L4/ti", "08U4/ti"]), ("B(all)", ["08LU4/s", "08LU4/si"])]
A = {a[0]: a for a in atoms}
check(sorted(m for _, ms in CLASSES for m in ms) == sorted(A), "the 20 classes partition the 39 atoms")
check([len(ms) for _, ms in CLASSES] == [4,2,2,1,1,2,2,2,2,2,2,4,1,1,1,2,2,2,2,2], "multiplicity list 4,2,2,1,1,2,...,2")

# ---- Z: compare with the writer's models (only if folder given)
if len(sys.argv) > 1:
    sys.path.insert(0, sys.argv[1])
    import lf_model
    _, watoms = lf_model.build_atoms()
    same = True
    for an, pn, f, D, g in watoms:
        coeffs = [ "(" + "+".join(f"({c})*r^{i}" for i, c in enumerate(cr)) + ")" if cr else "0" for cr in f]
        wp = G("+".join(f"{c}*x^{k}" for k, c in enumerate(coeffs)))
        if wp != A[an][2] or D != A[an][3]:
            same = False; print("   differs:", an)
    check(same, "writer's 39 atom models are identical to the reviewer's (as polynomials over Q[r])")

# ---- S: binary-form discriminants of the atoms, factored over Q[r]
G("Q1 = r^4+2*r^3+2*r^2-2*r+1; Q2 = r^4-2*r^3+2*r^2+2*r+1;")
allowed = [G("r"), G("r-1"), G("r+1"), G("r^2+1"), G("Q1"), G("Q2")]
def bdisc(f, D):
    d = pari.poldegree(f, X)
    if d == D: return pari.poldisc(f, X)
    if d == D - 1: return pari.pollead(f, X)**2 * pari.poldisc(f, X)
    return G(0)
alld = True
for an, pn, f, D in atoms:
    dd = bdisc(f, D)
    fa = pari.factor(dd)
    facs = [fa[0][i] for i in range(len(fa[0]))]
    if dd == 0 or any(pari.poldegree(p, Rv) > 0 and p not in allowed for p in facs):
        alld = False; print("   bad discriminant", an, fa)
check(alld, "every atom's binary-form discriminant is c * r^a (r-1)^b (r+1)^c (r^2+1)^d Q1^e Q2^f, c != 0 (so smooth at every good r0)")

# ---- J: j-invariants over Q(r) of the 29 genus-1 atoms (PARI ellfromeqn: Jacobian of y^2 = quartic/cubic)
def ell(f): return pari.ellinit(pari.ellfromeqn(G("y")**2 - f))
Ej = {}
for an, pn, f, D in atoms:
    if gen[an] == 1:
        Ej[an] = ell(f)
def jinv(an): return Ej[an][12]
def twistclass(e1, e2):
    """d with e2 ~ e1^(d) (j != 0, 1728): d = c6(e2) c4(e1) / (c6(e1) c4(e2)) modulo squares"""
    return pari.simplify(e2[10] * e1[9] / (e1[10] * e2[9]))
def is_square_Qr(q):
    q = pari.simplify(q); n, d = pari.numerator(q), pari.denominator(q)
    return bool(pari.issquare(n * d))
for cn, ms in CLASSES:
    if gen[ms[0]] != 1 or len(ms) < 2: continue
    good = all(jinv(m) == jinv(ms[0]) and is_square_Qr(twistclass(Ej[ms[0]], Ej[m])) for m in ms[1:])
    check(good, f"class {cn}: Jacobians of all atoms K-isomorphic (equal j, square twist class)")
for cn, ms in CLASSES:
    if gen[ms[0]] == 2 and len(ms) > 1:
        f0 = A[ms[0]][2]; okc = True
        for m in ms[1:]:
            f1 = A[m][2]; found = False
            for sub, w in (("-x", 1), ("1/x", 6), ("-1/x", 6)):
                g = pari.simplify(pari.subst(f0, X, G(sub)) * X**(6 if w == 6 else 0))
                qq = pari.simplify(g / f1)
                if pari.poldegree(pari.numerator(qq), X) <= 0 and pari.poldegree(pari.denominator(qq), X) <= 0 and is_square_Qr(qq):
                    found = True; break
            okc = okc and found
        check(okc, f"class {cn}: genus-2 atoms K-isomorphic as curves (x -> -x, 1/x or -1/x, square constant)")
reps = [ms[0] for cn, ms in CLASSES if gen[ms[0]] == 1]
names1 = [cn for cn, ms in CLASSES if gen[ms[0]] == 1]
js = [jinv(a) for a in reps]
eq = [(names1[i], names1[k]) for i in range(16) for k in range(i + 1, 16) if js[i] == js[k]]
print("   pairs of elliptic classes with equal j over Q(r):", eq)
check(eq == [("E_08", "E_LU")], "only E_08, E_LU share their j-invariant over Q(r)")
tw = twistclass(Ej["08"], Ej["LU"])
check(is_square_Qr(-tw) and not is_square_Qr(tw), f"E_LU is the twist of E_08 by -1 modulo squares (twist class {tw})")
jE1 = jinv("084/s")
check(pari.simplify(jE1 - G("256*(r^2-r+1)^3*(r^2+r+1)^3/(r^4*(r^2+1)^2)")) == 0, "j(E') = 256(r^2-r+1)^3(r^2+r+1)^3/(r^4(r^2+1)^2)")
# 2-isogeny E_04 -> E_04/<T>, twisted by -2, versus E_L4
e04 = Ej["04"]
a1, a2, a3, a4, a6 = [e04[i] for i in range(5)]
# complete the square to y^2 = x^3 + b2/4 x^2 + b4/2 x + b6/4, then find 2-torsion roots over Q(r)
b2, b4, b6 = e04[5], e04[6], e04[7]
cub = X**3 + b2 / 4 * X**2 + b4 / 2 * X + b6 / 4
fac = pari.factor(pari.numerator(pari.simplify(cub)) if False else cub)
roots = []
for i in range(len(fac[0])):
    p = fac[0][i]
    if pari.poldegree(p, X) == 1:
        roots.append(pari.simplify(-pari.polcoef(p, 0, X) / pari.polcoef(p, 1, X)))
print("   K-rational 2-torsion abscissae of E_04 (model y^2 = x^3 + b2/4 x^2 + b4/2 x + b6/4):", len(roots))
match = []
for e in roots:
    sh = pari.simplify(pari.subst(cub, X, X + e))       # x^3 + a x^2 + b x
    aa, bb = pari.polcoef(sh, 2, X), pari.polcoef(sh, 1, X)
    iso = pari.ellinit([0, -2 * aa, 0, aa**2 - 4 * bb, 0])
    if pari.simplify(iso[12] - jinv("L4")) == 0:
        d = twistclass(iso, Ej["L4"])
        match.append((str(e), is_square_Qr(d / -2)))
print("   2-isogenous curves with j = j(E_L4): (root, twist class = -2 mod squares?)", match)
check(any(m[1] for m in match), "E_L4 is the -2 twist of a 2-isogenous image of E_04 over Q(r) (Velu, explicit formula)")

# ---- R: Frobenius data at r0 = 12201/7360 with PARI hyperellcharpoly (independent implementation)
r0 = G("12201/7360")
spec = {an: pari.subst(f, Rv, r0) for an, pn, f, D in atoms}
pspec = {nm: pari.subst(pari.subst(P, T, X), Rv, r0) for nm, P, D in pieces}
def good(f, D, p):
    if p == 2 or pari.denominator(pari.content(f)) % p == 0: return False
    fp = f * pari.Mod(1, p)
    d = pari.poldegree(fp, X)
    if d < D - 1: return False
    return pari.poldegree(pari.gcd(fp, pari.deriv(fp, X)), X) == 0
def charpoly(f, p):
    return pari.hyperellcharpoly(f * pari.Mod(1, p))
primes = [int(p) for p in pari.primes(60)[1:] if 7360 % int(p) != 0]
fro = {}
piece_ok = True; ncmp = 0
for p in primes:
    for an, pn, f, D in atoms:
        if good(spec[an], D, p): fro[(an, p)] = charpoly(spec[an], p)
    for nm, P, D in pieces:
        mine = [a[0] for a in atoms if a[1] == nm]
        if good(pspec[nm], D, p) and all((m, p) in fro for m in mine):
            prod = G(1)
            for m in mine: prod *= fro[(m, p)]
            ncmp += 1
            if charpoly(pspec[nm], p) != prod:
                piece_ok = False; print("   piece mismatch", nm, p)
check(piece_ok, f"for every piece and odd prime p < 60 (p not dividing 7360, good): full charpoly(piece) = product of its atoms' charpolys ({ncmp} comparisons, PARI hyperellcharpoly)")
cls_ok = True
for cn, ms in CLASSES:
    for a1_, a2_ in itertools.combinations(ms, 2):
        for p in primes:
            if (a1_, p) in fro and (a2_, p) in fro and fro[(a1_, p)] != fro[(a2_, p)]:
                cls_ok = False
check(cls_ok, "atoms of one class have equal charpolys at every common good prime < 60")
# elliptic classes at r0: conductors (isogeny invariant) and a_p separation
Er0 = {cn: pari.ellinit(pari.ellfromeqn(G("y")**2 - spec[ms[0]])) for cn, ms in CLASSES if gen[ms[0]] == 1}
cond = {cn: pari.ellglobalred(e)[0] for cn, e in Er0.items()}
same_cond = [(a, b) for a, b in itertools.combinations(cond, 2) if cond[a] == cond[b]]
print("   pairs of elliptic classes at r0 with equal conductor:", same_cond)
sep_ok = True
for a, b in itertools.combinations(Er0, 2):
    if cond[a] != cond[b]: continue
    if not any(pari.ellap(Er0[a], p) != pari.ellap(Er0[b], p) for p in pari.primes(200)[1:] if (cond[a] % int(p)) != 0):
        sep_ok = False
check(sep_ok, "the 16 elliptic classes are pairwise non-isogenous over Q at r0 (different conductors, or different a_p)")
g2 = [cn for cn, ms in CLASSES if gen[ms[0]] == 2]
irr = {}
for cn in g2:
    ms = dict(CLASSES)[cn]
    for p in primes:
        if (ms[0], p) in fro and pari.polisirreducible(fro[(ms[0], p)]):
            irr[cn] = (p, fro[(ms[0], p)]); break
for cn in g2: print(f"   {cn}: irreducible charpoly at p = {irr.get(cn, (None,))[0]}: {irr.get(cn, (None, None))[1]}")
check(len(irr) == 4, "each genus-2 class has an irreducible Frobenius charpoly at some p < 60 (so simple over F_p, hence over Q at r0)")
pair_ok = True
for a, b in itertools.combinations(g2, 2):
    ma, mb = dict(CLASSES)[a][0], dict(CLASSES)[b][0]
    if not any((ma, p) in fro and (mb, p) in fro and fro[(ma, p)] != fro[(mb, p)] for p in primes): pair_ok = False
check(pair_ok, "the 4 genus-2 classes have pairwise different charpolys at some p")
print("\n" + ("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED"))
sys.exit(0 if ok else 1)
