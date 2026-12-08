# Written with Claude (an AI model). Checks for the S-unit finiteness note (moon_sunit.md).
# Run: python3 -I sunit_checks.py [path/to/hits_40_40.json]
# Exact arithmetic throughout (Fractions, Gaussian integers as pairs), sympy for one symbolic identity, PARI for factorisation.
import sys, json, random, itertools
from fractions import Fraction as F
from math import isqrt, gcd
import sympy as sp
import cypari2
pari = cypari2.Pari()
random.seed(20261208)

def issq(n): return n >= 0 and isqrt(n)**2 == n

# ---------- Gaussian rationals as pairs of Fractions ----------
def gmul(x, y): return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])
def gconj(x): return (x[0], -x[1])
def gnorm(x): return x[0]*x[0]+x[1]*x[1]
def ginv(x):
    n = gnorm(x); return (F(x[0])/n, F(-x[1])/n)
def gneg(x): return (-x[0], -x[1])

# Lucas form used in the note: rows
#   E-b   E+a+b  E-a
#   E-a+b E      E+a-b
#   E+a   E-a-b  E+b
# pairs (z1,z9) offset b, (z3,z7) offset a, (z2,z8) offset -(a+b) [z8^2 = E-(a+b)], (z4,z6) offset a-b [z6^2=E+(a-b)]
def lucas(E, a, b):
    return [[E-b, E+a+b, E-a], [E-a+b, E, E+a-b], [E+a, E-a-b, E+b]]

def is_magic(g):
    S = sum(g[0])
    lines = [g[0], g[1], g[2], [r[0] for r in g], [r[1] for r in g], [r[2] for r in g],
             [g[0][0], g[1][1], g[2][2]], [g[0][2], g[1][1], g[2][0]]]
    return all(sum(l) == S for l in lines)

PAIRS = {1: ((0, 0), (2, 2)), 3: ((0, 2), (2, 0)), 2: ((0, 1), (2, 1)), 4: ((1, 0), (1, 2))}

def U_of_pair(z, zp, E):
    """U = alpha^2/(2iE), alpha = z + i zp; = (z zp + i (zp^2 - z^2)/2)/E."""
    return (F(z*zp, E), F(zp*zp - z*z, 2*E))

def Us_of_grid(g):
    """g: grid of perfect squares; returns dict j -> U_j with positive roots."""
    E = g[1][1]
    out = {}
    for j, (p, q) in PAIRS.items():
        z, zp = isqrt(g[p[0]][p[1]]), isqrt(g[q[0]][q[1]])
        assert z*z + zp*zp == 2*E, (j, g)
        out[j] = U_of_pair(z, zp, E)
    return out

# ---------- the subsum lemma, tested on any triple (U1,U3,U2) with Im U1 + Im U3 + Im U2 = 0 ----------
def six_terms(U1, U3, U2):
    # T: U1 - U1^{-1} + U3 - U3^{-1} + U2 - U2^{-1} = 0  (each U - U^{-1} = 2i Im U)
    return [U1, gneg(ginv(U1)), U3, gneg(ginv(U3)), U2, gneg(ginv(U2))]

def vanishing_proper_subsums(terms):
    res = []
    n = len(terms)
    for k in range(1, n):
        for I in itertools.combinations(range(n), k):
            s0 = sum(terms[i][0] for i in I); s1 = sum(terms[i][1] for i in I)
            if s0 == 0 and s1 == 0: res.append(I)
    return res

out = []
def log(*a):
    s = " ".join(str(x) for x in a); print(s); out.append(s)

# ---------- 1. symbolic identities ----------
z, zp, E, a, b = sp.symbols('z zp E a b', positive=True)
Ure = z*zp/E; Uim = (zp**2 - z**2)/(2*E)
norm_minus_1 = sp.simplify((Ure**2 + Uim**2 - 1).subs(zp**2, 2*E - z**2))
# check |U|^2 = 1 when z^2+zp^2 = 2E: substitute zp = sqrt(2E - z^2)
nm = sp.simplify((Ure**2 + Uim**2 - 1).subs(zp, sp.sqrt(2*E - z**2)))
log("1. symbolic: |U|^2 - 1 on z^2+z'^2=2E ->", nm)
# alpha^2/(2iE) == Ure + i Uim
al = z + sp.I*zp
log("   alpha^2/(2iE) - (Re U + i Im U) ->", sp.simplify(sp.expand(al**2/(2*sp.I*E)) - (Ure + sp.I*Uim)))
# Lucas: Im U_j = (z'^2 - z^2)/(2E) with (z^2, z'^2) for each pair
L = lucas(E, a, b)
ImU = {j: sp.simplify((L[q[0]][q[1]] - L[p[0]][p[1]])/(2*E)) for j, (p, q) in PAIRS.items()}
log("   Im U1, Im U3, Im U2, Im U4 =", ImU[1], ImU[3], ImU[2], ImU[4])
log("   relation (R1) Im U1 + Im U3 + Im U2 =", sp.simplify(ImU[1] + ImU[3] + ImU[2]))
log("   relation (R2) Im U3 - Im U1 - Im U4 =", sp.simplify(ImU[3] - ImU[1] - ImU[4]))
log("   Lucas grid magic:", sp.simplify(sum(L[0]) - 3*E) == 0 and all(sp.simplify(s - 3*E) == 0 for s in
    [sum(r) for r in L] + [sum(r[c] for r in L) for c in range(3)] + [L[0][0]+L[1][1]+L[2][2], L[0][2]+L[1][1]+L[2][0]]))

# ---------- 2. random Lucas-form checks with exact Gaussian arithmetic ----------
# Build random pairs on 2E = z^2 + z'^2 from products of Gaussian integers, any e (with 2 and primes 3 mod 4 allowed),
# check U = u^2, u = omega/e, N(u)=1, U in the S-unit circle group for S = split primes of e, and Im U = (z'^2-z^2)/(2E).
nf = pari('nfinit(x^2+1)')
def support_ok(u, e):
    """u = (re, im) Fractions; check the fractional ideal (u) has support only at split primes dividing e,
    with opposite exponents at conjugate primes (norm 1)."""
    pu = pari(f"({u[0]}) + ({u[1]})*x")
    fa = pari.idealfactor(nf, pu)
    rows = int(pari.matsize(fa)[0])
    for k in range(rows):
        P = fa[k, 0]; ex = int(fa[k, 1])
        p = int(P[0]); f = int(P[3])  # residue degree
        if f != 1 or p == 2 or e % p != 0: return False
    return True

bad = 0; trials = 0
splitp = [5, 13, 17, 29, 37, 41]; otherp = [2, 3, 7, 11]
def gpow(x, k):
    r = (1, 0)
    for _ in range(k): r = gmul(r, x)
    return r
gauss = {5: (2, 1), 13: (3, 2), 17: (4, 1), 29: (5, 2), 37: (6, 1), 41: (5, 4)}
for t in range(400):
    # random e and random omega of norm e^2: omega = unit * prod pi^i pibar^(2k-i) * (rational part)
    ks = {p: random.randint(0, 3) for p in random.sample(splitp, random.randint(1, 3))}
    rat = 1
    for q in random.sample(otherp, random.randint(0, 2)): rat *= q**random.randint(1, 2)
    e = rat
    for p, k in ks.items(): e *= p**k
    def rand_omega():
        w = (rat, 0)
        for p, k in ks.items():
            i = random.randint(0, 2*k)
            w = gmul(w, gmul(gpow(gauss[p], i), gpow(gconj(gauss[p]), 2*k - i)))
        return gmul(w, random.choice([(1, 0), (0, 1), (-1, 0), (0, -1)]))
    w = rand_omega()
    assert gnorm(w) == e*e
    alpha = gmul((1, 1), w)           # alpha = z + i z'
    zz, zzp = alpha
    Eint = e*e
    assert zz*zz + zzp*zzp == 2*Eint
    U = U_of_pair(zz, zzp, Eint)
    u = (F(w[0], e), F(w[1], e))
    trials += 1
    ok = (gmul(u, u) == U) and gnorm(U) == 1 and U[1] == F(zzp*zzp - zz*zz, 2*Eint) and support_ok(u, e)
    if not ok: bad += 1
log(f"2. random pairs (e with 2 and primes 3 mod 4 allowed): {trials} trials, {bad} failures of "
    "[U = u^2, N(U)=1, Im U=(z'^2-z^2)/2E, u an S-unit supported on split primes of e]")

# random Lucas forms, rational (E,a,b), real roots in a quadratic-free way: check (R1),(R2) via Im U = offset/E
bad = 0
for t in range(2000):
    Ev = F(random.randint(10, 10**6)); av = F(random.randint(-10**5, 10**5)); bv = F(random.randint(-10**5, 10**5))
    g = lucas(Ev, av, bv)
    if not is_magic(g): bad += 1; continue
    im = {j: (g[q[0]][q[1]] - g[p[0]][p[1]])/(2*Ev) for j, (p, q) in PAIRS.items()}
    if im[1] + im[3] + im[2] != 0 or im[3] - im[1] - im[4] != 0: bad += 1
    if (im[1], im[3], im[2], im[4]) != (bv/Ev, av/Ev, -(av+bv)/Ev, (av-bv)/Ev): bad += 1
log(f"   random rational Lucas forms: 2000, failures of magic / (R1) / (R2) / signs: {bad}")

# ---------- 3. the subsum lemma on all small-height solutions of Im U1 + Im U3 + Im U2 = 0 over the rational circle ----------
# circle points: U = ((1-t^2) + 2t i)/(1+t^2) times units, t = p/q
H = 16
pts = set()
for q in range(1, H+1):
    for p in range(-H, H+1):
        if gcd(p, q) != 1: continue
        t = F(p, q)
        P = (F(1) - t*t, 2*t); n = 1 + t*t
        P = (P[0]/n, P[1]/n)
        for un in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
            pts.add(gmul(P, un))
pts = sorted(pts)
by_im = {}
for P in pts: by_im.setdefault(P[1], []).append(P)
nsol = 0; ndeg = 0; nondeg = 0; lemma_fail = 0; three_term = 0
for U1 in pts:
    for U3 in pts:
        target = -(U1[1] + U3[1])
        for U2 in by_im.get(target, []):
            nsol += 1
            vs = vanishing_proper_subsums(six_terms(U1, U3, U2))
            zero_offset = (U1[1] == 0 or U3[1] == 0 or U2[1] == 0)
            if vs: ndeg += 1
            else: nondeg += 1
            if bool(vs) != zero_offset: lemma_fail += 1
            if any(len(I) == 3 for I in vs): three_term += 1
log(f"3. rational circle points of height <= {H} ({len(pts)} points): {nsol} solutions of Im U1+Im U3+Im U2=0; "
    f"{ndeg} with a vanishing proper subsum, {nondeg} without; lemma 'vanishing proper subsum <=> some Im U_j = 0' "
    f"fails {lemma_fail} times; solutions with a vanishing 3-term subsum: {three_term}")

# ---------- 4. Parker square, Bremner's seven-square square, degenerate squares ----------
parker = [[29**2, 1, 47**2], [41**2, 37**2, 1], [23**2, 41**2, 29**2]]
S = sum(parker[0]); E0 = parker[1][1]
pr = {j: parker[p[0]][p[1]] + parker[q[0]][q[1]] for j, (p, q) in PAIRS.items()}
log(f"4. Parker square: magic? {is_magic(parker)}; line sums {[sum(r) for r in parker]}, diag {parker[0][0]+E0+parker[2][2]},"
    f" antidiag {parker[0][2]+E0+parker[2][0]}; S/3 = {F(S,3)}, centre = {E0}; pair sums {pr}, 2*centre = {2*E0};"
    f" distinct entries {len(set(v for r in parker for v in r))}")
log("   -> only the pair (z3,z7) lies on z^2+z'^2 = 2e^2; the map to the circle group is defined for one pair only; "
    "no relation (R1)/(R2) is available (it is not magic, S != 3*centre)")
brem = [[373**2, 289**2, 565**2], [360721, 425**2, 23**2], [205**2, 527**2, 222121]]
Eb = brem[1][1]
log(f"   Bremner's square: magic? {is_magic(brem)}; S = 3*centre? {sum(brem[0]) == 3*Eb}; square entries "
    f"{sum(issq(v) for r in brem for v in r)}/9")
pairsq = {j: (issq(brem[p[0]][p[1]]) and issq(brem[q[0]][q[1]])) for j, (p, q) in PAIRS.items()}
log(f"   pairs with both entries square: {pairsq}  (the seven-square configuration needs three pairs; Bremner has two)")
# Im relations still hold for the offsets
imb = {j: F(brem[q[0]][q[1]] - brem[p[0]][p[1]], 2*Eb) for j, (p, q) in PAIRS.items()}
log(f"   (R1) Im1+Im3+Im2 = {imb[1]+imb[3]+imb[2]}, (R2) Im3-Im1-Im4 = {imb[3]-imb[1]-imb[4]}; U2, U3 on the rational circle:",
    all(gnorm(U_of_pair(isqrt(brem[p[0]][p[1]]), isqrt(brem[q[0]][q[1]]), Eb)) == 1 for j, (p, q) in PAIRS.items() if pairsq[j]))

# a degenerate square: E=25, a=24, b=0 (entries 1, 25, 49)
dg = lucas(25, 24, 0)
Ud = Us_of_grid(dg)
vs = vanishing_proper_subsums(six_terms(Ud[1], Ud[3], Ud[2]))
log(f"   degenerate square {dg}: distinct entries {len(set(v for r in dg for v in r))}; U1 = {Ud[1]};"
    f" vanishing proper subsums of T: {vs}")

# ---------- 5. the W hits (degenerate points of the surface W, from the NOTE) ----------
def W_grid(r, s, p, q):
    G = gmul((r, s), (p, q)); G2 = gmul((r, s), (p, -q))
    z2, z8 = gmul((1, 1), gmul(G, G)); z4, z6 = gmul((1, 1), gmul(G2, G2))
    E = ((r*r+s*s)*(p*p+q*q))**2
    A2, A8, A4, A6 = z2*z2, z8*z8, z4*z4, z6*z6
    s_ab = (A2 - A8)//2           # a+b  (z2^2 = E+(a+b))
    d_ab = (A6 - A4)//2           # a-b  (z6^2 = E+(a-b))
    if (s_ab + d_ab) % 2: return None
    a_ = (s_ab + d_ab)//2; b_ = (s_ab - d_ab)//2
    return lucas(E, a_, b_)
if len(sys.argv) > 1:
    hits = json.load(open(sys.argv[1]))
    sample = hits if len(hits) <= 3000 else random.sample(hits, 3000)
    cnt = {"built": 0, "magic_squares": 0, "degenerate_by_lemma": 0, "nondeg": 0, "mismatch": 0, "odd": 0}
    for h in sample:
        g = W_grid(*h)
        if g is None: cnt["odd"] += 1; continue
        cnt["built"] += 1
        if not (is_magic(g) and all(issq(v) for r in g for v in r)): continue
        cnt["magic_squares"] += 1
        Uh = Us_of_grid(g)
        vs = vanishing_proper_subsums(six_terms(Uh[1], Uh[3], Uh[2]))
        distinct = len(set(v for r in g for v in r))
        if vs: cnt["degenerate_by_lemma"] += 1
        else: cnt["nondeg"] += 1
        if bool(vs) != (distinct < 9): cnt["mismatch"] += 1
    log(f"5. W hits ({len(sample)} of {len(hits)} sampled): {cnt}  (mismatch = lemma verdict differs from 'fewer than 9 distinct')")

# ---------- 6. the 6-term equation in Gamma_S for small S, in an exponent box ----------
def gamma_S(primes, K):
    gens = [gmul(gauss[p], ginv(gconj(gauss[p]))) for p in primes]   # pi/pibar
    def gp(x, k):
        if k >= 0: return gpow(x, k)
        return gpow(ginv(x), -k)
    els = []
    for ex in itertools.product(range(-K, K+1), repeat=len(primes)):
        v = (F(1), F(0))
        for g_, k in zip(gens, ex): v = gmul(v, gp(g_, k))
        for un in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
            # a square of Gamma_S: all exponents even and unit +-1 (i^2 = -1, so -1 counts)
            els.append((gmul(v, un), ex, all(k % 2 == 0 for k in ex) and un[1] == 0))
    return els
for primes, K in [((5, 13), 6), ((5, 13), 10), ((5, 13, 17), 2), ((5, 13, 17), 3)]:
    els = gamma_S(primes, K)
    by = {}
    for v, ex, sq_ in els: by.setdefault(v[1], []).append((v, ex, sq_))
    sols = 0; nd = 0; sq = 0; nd_with_vanishing = 0
    for v1, e1, s1 in els:
        for v3, e3, s3 in els:
            for v2, e2, s2 in by.get(-(v1[1] + v3[1]), []):
                sols += 1
                if v1[1] == 0 or v3[1] == 0 or v2[1] == 0: continue
                nd += 1
                if vanishing_proper_subsums(six_terms(v1, v3, v2)): nd_with_vanishing += 1
                if s1 and s3 and s2: sq += 1
    log(f"6. S = {primes}, exponents |k| <= {K} ({len(els)} elements): {sols} solutions of (R1) in the box, "
        f"{nd} with all Im != 0 (of these, {nd_with_vanishing} have a vanishing proper subsum), of which with U1, U3, U2 all squares (seven-square configurations): {sq}")
log("# done")
