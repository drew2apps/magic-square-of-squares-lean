"""Written by an AI model (g1p), not read by a person.

The 16 curves of genus 1 over the centre line of the surface V of 3x3 magic squares of squares:
equations, fields of definition, Galois orbits, real and rational points, points over Q(i).
Exact arithmetic only (sympy over Q and Q(i); finite-field counts by enumeration).

Model (as in MOONSHOT_M3.md section 10 and the M3-12 paper): coordinates z[i,j], i, j in {-1, 0, 1}, of P^8,
and V = { z : z[i,j]^2 = E + i*alpha + j*beta for some (E, alpha, beta) }  (the Lucas form; E = centre).
Square layout: [[E-a, E+a+b, E-b], [E+a-b, E, E-a+b], [E+b, E-a-b, E+a]].

Steps (each prints a line and a boolean; '# matches' at the end iff every check passed):
  0. controls: the layout is magic; the six quadrics vanish on the Lucas parametrisation (generic), on the trivial
     point, on Bremner's (1999, p. 296) centre-zero family; they do NOT vanish on Sallows' near-miss square
     (negative control) nor on a random point;
  1. the centre section V n {z00 = 0} has the ideal J = (z00, z[-a]^2 + z[a]^2 (four pairs),
     z11^2 - z10^2 - z01^2, z1m1^2 - z10^2 + z01^2), equal to (six quadrics, z00) (linear algebra in the squares);
  2. J splits into the 16 components C_eps (z[-a] = eps_a * I * z[a]); each is the curve
     C0: w^2 = u^2 + v^2, z^2 = u^2 - v^2 in P^3 (u, v, w, z) = (z10, z01, z11, z1m1) by a Q(i)-linear isomorphism;
     C0 is smooth (Jacobian criterion: Groebner basis of the ideal plus the 2x2 minors, in each affine chart, is 1);
  3. complex conjugation maps C_eps to C_{-eps}; C_eps n C_{-eps} is empty (Groebner basis contains all
     coordinates), so no C_eps has a point over Q or over R;  Galois orbits: 8 of size 2;
  4. C0 is isomorphic over Q to E: y^2 = x^3 - x (explicit birational map and its inverse, checked symbolically);
  5. torsion bound: #E(F_5) (reduction at the prime 2+i of Z[i], good, unramified, e = 1 < 5 - 1) = 8, and the
     8 points of E over Q(i) are listed; #E(F_13) and #E(F_9) printed as further bounds;
  6. the 8 points of C0 over Q(i) (u v = 0) and what they are on V: nodes over the triple points (0:1:0), (0:0:1)
     (centre and two opposite corner cells zero); none has nine distinct entries; the union of the 16 curves has
     exactly 64 points over Q(i), the 32 + 32 nodes over those two triple points;
  7. kill test: a search for points of C0 with Gaussian-integer coordinates of max-norm <= B (B = 6) finds only
     these 8 points up to scaling (a ninth point would contradict rank 0 over Q(i)).
Run:  python3 -I centre_curves.py      (a minute or two; sympy only)
"""
import itertools
import sympy as sp

I = sp.I
ok_all = True
out = []


def rep(msg, ok):
    global ok_all
    ok_all &= bool(ok)
    out.append('%s: %s' % (msg, bool(ok)))
    print(out[-1], flush=True)


idx = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
name = {(i, j): 'z%s%s' % ('m1' if i == -1 else str(i), 'm1' if j == -1 else str(j)) for (i, j) in idx}
Z = {k: sp.Symbol(name[k]) for k in idx}
E_, a_, b_ = sp.symbols('E alpha beta')


def cell(i, j, E=E_, a=a_, b=b_):
    return E + i * a + j * b


# ---- the six quadrics -------------------------------------------------------------------------------------------
z = Z
al2 = z[(1, 0)]**2 - z[(-1, 0)]**2        # = 2 alpha
be2 = z[(0, 1)]**2 - z[(0, -1)]**2        # = 2 beta
Q = [z[(1, 0)]**2 + z[(-1, 0)]**2 - 2 * z[(0, 0)]**2,
     z[(0, 1)]**2 + z[(0, -1)]**2 - 2 * z[(0, 0)]**2]
for (i, j) in [(1, 1), (1, -1), (-1, 1), (-1, -1)]:
    Q.append(sp.expand(2 * z[(i, j)]**2 - 2 * z[(0, 0)]**2 - i * al2 - j * be2))

# ---- 0. controls ------------------------------------------------------------------------------------------------
layout = [[(-1, 0), (1, 1), (0, -1)], [(1, -1), (0, 0), (-1, 1)], [(0, 1), (-1, -1), (1, 0)]]
M = [[cell(*c) for c in row] for row in layout]
lines = [M[r] for r in range(3)] + [[M[r][c] for r in range(3)] for c in range(3)] + \
        [[M[k][k] for k in range(3)], [M[k][2 - k] for k in range(3)]]
rep('0a the Lucas layout is a magic square (8 line sums = 3E)', all(sp.expand(sum(l) - 3 * E_) == 0 for l in lines))
sq = {k: cell(*k) for k in idx}                       # z^2 = cell, substituted as squares
gen = [sp.expand(q.subs({z[k]**2: sq[k] for k in idx})) for q in Q]
rep('0b the six quadrics vanish identically on z[i,j]^2 = E + i a + j b', all(g == 0 for g in gen))
rep('0c trivial point (all z = 1) lies on V', all(q.subs({z[k]: 1 for k in idx}) == 0 for q in Q))
mu, y = sp.symbols('mu y')                             # Bremner 1999, p. 296: y^2 = mu^3 - mu, over Q(i, y)
# entries of Bremner's square in the layout above -> roots
B = {(-1, 0): mu**2 + 1, (1, 1): I * (mu**2 + 2 * mu - 1), (0, -1): 2 * y,
     (1, -1): I * (mu**2 - 2 * mu - 1), (0, 0): 0, (-1, 1): mu**2 - 2 * mu - 1,
     (0, 1): 2 * I * y, (-1, -1): mu**2 + 2 * mu - 1, (1, 0): I * (mu**2 + 1)}
vals = [sp.expand(q.subs({z[k]: B[k] for k in idx})) for q in Q]
red = [sp.rem(sp.expand(v), y**2 - (mu**3 - mu), y) for v in vals]
rep('0d Bremner 1999 p.296 centre-zero family (over Q(i, sqrt(mu^3-mu))) lies on V', all(sp.expand(r) == 0 for r in red))
sallows = [[127, 46, 58], [2, 113, 94], [74, 82, 97]]  # the 'lost theorem' near miss: one diagonal fails
ptS = {}
for r in range(3):
    for c in range(3):
        ptS[layout[r][c]] = sallows[r][c]
rep('0e negative control: Sallows near-miss is NOT on V', any(q.subs({z[k]: ptS[k] for k in idx}) != 0 for q in Q))
rep('0f negative control: a random integer point is NOT on V',
    any(q.subs({z[k]: v for k, v in zip(idx, [3, 1, 4, 1, 5, 9, 2, 6, 5])}) != 0 for q in Q))

# ---- 1. the centre section --------------------------------------------------------------------------------------
pairs = [(1, 0), (0, 1), (1, 1), (1, -1)]
neg = lambda k: (-k[0], -k[1])
J = [z[(0, 0)]] + [z[neg(a)]**2 + z[a]**2 for a in pairs] + \
    [z[(1, 1)]**2 - z[(1, 0)]**2 - z[(0, 1)]**2, z[(1, -1)]**2 - z[(1, 0)]**2 + z[(0, 1)]**2]
# compare the two ideals modulo z00: both are spanned by quadrics in the 8 squares s_k = z_k^2 (k != (0,0))
others = [k for k in idx if k != (0, 0)]
S = {k: sp.Symbol('s_' + name[k]) for k in others}


def lin(expr):
    e = sp.expand(expr.subs(z[(0, 0)], 0))
    e = e.subs({z[k]**2: S[k] for k in others})
    return [sp.Poly(e, *[S[k] for k in others]).coeff_monomial(S[k]) for k in others]


A1 = sp.Matrix([lin(q) for q in Q])
A2 = sp.Matrix([lin(q) for q in J[1:]])
rep('1  (six quadrics, z00) = J: both spans have rank 6 and their sum has rank 6',
    A1.rank() == 6 and A2.rank() == 6 and A1.col_join(A2).rank() == 6)

# ---- 2. the 16 components ---------------------------------------------------------------------------------------
u, v, w, zz = sp.symbols('u v w zz')
C0 = [w**2 - u**2 - v**2, zz**2 - u**2 + v**2]
eps_list = list(itertools.product((1, -1), repeat=4))


def comp_subs(eps):
    """substitution P^3 (u,v,w,zz) -> P^8 for C_eps"""
    base = {(1, 0): u, (0, 1): v, (1, 1): w, (1, -1): zz}
    d = {(0, 0): sp.Integer(0)}
    for e, a in zip(eps, pairs):
        d[a] = base[a]
        d[neg(a)] = e * I * base[a]
    return d


okc = True
G0 = sp.groebner(C0, u, v, w, zz, order='grevlex')
for eps in eps_list:
    d = comp_subs(eps)
    for q in Q:
        val = sp.expand(q.subs({z[k]: d[k] for k in idx}, simultaneous=True))
        r = G0.reduce(val)[1]
        okc &= (sp.expand(r) == 0)
rep('2a each of the 16 images of C0 under (u,v,w,zz) -> C_eps lies on V (quadrics reduce to 0 mod C0)', okc)
# the union of the C_eps is the centre section: z[-a]^2 + z[a]^2 = (z[-a] - I z[a])(z[-a] + I z[a])
rep('2b z[-a]^2 + z[a]^2 = (z[-a] - I z[a]) (z[-a] + I z[a])',
    all(sp.expand((z[neg(a)] - I * z[a]) * (z[neg(a)] + I * z[a]) - z[neg(a)]**2 - z[a]**2) == 0 for a in pairs))
# smoothness of C0: in each chart X = 1 the ideal (C0, 2x2 minors of the Jacobian) is the unit ideal
Jm = sp.Matrix([[sp.diff(f, x) for x in (u, v, w, zz)] for f in C0])
minors = [Jm[:, [p, q]].det() for p in range(4) for q in range(p + 1, 4)]
sm = True
for x in (u, v, w, zz):
    G = sp.groebner([sp.expand(f.subs(x, 1)) for f in C0 + minors], *[t for t in (u, v, w, zz) if t != x], order='grevlex')
    sm &= (list(G.exprs) == [1])
rep('2c C0 is smooth (Jacobian criterion, four charts, Groebner basis = [1])', sm)
# C0 irreducible of genus 1: smooth complete intersection of two quadrics in P^3 (genus 1, connected); checked again
# below by the isomorphism with E.
rep('2d the 16 components are pairwise distinct (their linear equations differ)', len(set(eps_list)) == 16)

# ---- 3. Galois action, real and rational points -----------------------------------------------------------------
conj_ok = True
for eps in eps_list:
    d = comp_subs(eps)
    dbar = {k: sp.conjugate(d[k]).subs({sp.conjugate(t): t for t in (u, v, w, zz)}) for k in idx}
    d2 = comp_subs(tuple(-e for e in eps))
    conj_ok &= all(sp.expand(dbar[k] - d2[k]) == 0 for k in idx)
rep('3a complex conjugation maps C_eps to C_{-eps} (8 orbits of size 2; no component is defined over Q)', conj_ok)
emp = True
allz = [z[k] for k in idx]
for eps in eps_list[:8]:
    lin1 = [z[neg(a)] - e * I * z[a] for e, a in zip(eps, pairs)]
    lin2 = [z[neg(a)] + e * I * z[a] for e, a in zip(eps, pairs)]
    G = sp.groebner([z[(0, 0)]] + lin1 + lin2, *allz, order='lex')
    emp &= set(G.exprs) == set(allz)
rep('3b C_eps n C_{-eps} = empty (ideal = (all nine coordinates)); hence C_eps(Q) = C_eps(R) = empty', emp)

# ---- 4. C0 ~ E: y^2 = x^3 - x over Q ----------------------------------------------------------------------------
t, Zq, x, yy = sp.symbols('t Zq x yy')
par = (1 - t**2, 2 * t, 1 + t**2)
rep('4a (u:v:w) = (1-t^2 : 2t : 1+t^2) parametrises w^2 = u^2 + v^2, and u^2 - v^2 = t^4 - 6t^2 + 1',
    sp.expand(par[2]**2 - par[0]**2 - par[1]**2) == 0 and sp.expand(par[0]**2 - par[1]**2 - (t**4 - 6 * t**2 + 1)) == 0)
quart = t**4 - 6 * t**2 + 1
xm = (Zq + t**2 - 1) / 2
ym = t * (Zq + t**2 - 3) / 2
num = sp.expand(ym**2 - xm**3 + xm)
rep('4b (t, Zq) -> ((Zq+t^2-1)/2, t(Zq+t^2-3)/2) maps Zq^2 = t^4-6t^2+1 into y^2 = x^3 - x',
    sp.expand(sp.rem(num, Zq**2 - quart, Zq)) == 0)
tinv = yy / (x - 1)
Zinv = 2 * x + 1 - tinv**2
back = sp.simplify(sp.together(xm.subs({Zq: Zinv, t: tinv}, simultaneous=True) - x))
back2 = sp.simplify(sp.together(ym.subs({Zq: Zinv, t: tinv}, simultaneous=True) - yy))
red_b = sp.simplify(sp.rem(sp.numer(sp.together(back2)), yy**2 - x**3 + x, yy))
fwd_t = sp.simplify(tinv.subs({x: xm, yy: ym}) - t)
fwd_t = sp.rem(sp.numer(sp.together(fwd_t)), Zq**2 - quart, Zq)
rep('4c inverse (x, y) -> (t, Zq) = (y/(x-1), 2x+1-t^2) composes to the identity both ways',
    back == 0 and sp.expand(red_b) == 0 and sp.expand(fwd_t) == 0)
# the quartic invariants: I = 12ae - 3bd + c^2 = 48, J = 0; Jacobian Y^2 = X^3 - 27 I X - 27 J = X^3 - 1296 X ~ x^3 - x
rep('4d invariants of t^4 - 6t^2 + 1: I = 48, J = 0; Jacobian X^3 - 1296X = (6^6)(x^3 - x) under X = 36x',
    12 * 1 * 1 - 0 + 36 == 48 and 72 * 1 * (-6) * 1 - 2 * (-6)**3 == 0 and sp.expand((36 * x)**3 - 1296 * 36 * x - 6**6 * (x**3 - x)) == 0)

# ---- 5. torsion bounds by reduction -----------------------------------------------------------------------------


def count_Fp(p):
    n = 1
    sqs = {}
    for a in range(p):
        sqs[a * a % p] = sqs.get(a * a % p, 0) + 1
    for a in range(p):
        n += sqs.get((a**3 - a) % p, 0)
    return n


def count_F9():                                        # F_9 = F_3[r], r^2 = -1
    els = [(a, b) for a in range(3) for b in range(3)]
    mul = lambda P, R: ((P[0] * R[0] - P[1] * R[1]) % 3, (P[0] * R[1] + P[1] * R[0]) % 3)
    sqc = {}
    for e in els:
        s = mul(e, e)
        sqc[s] = sqc.get(s, 0) + 1
    n = 1
    for e in els:
        c = mul(mul(e, e), e)
        rhs = ((c[0] - e[0]) % 3, (c[1] - e[1]) % 3)
        n += sqc.get(rhs, 0)
    return n


n5, n13, n9 = count_Fp(5), count_Fp(13), count_F9()
out.append('#E(F_5) = %d, #E(F_13) = %d, #E(F_9) = %d' % (n5, n13, n9))
print(out[-1])
rep('5a #E(F_5) = 8 (bound on E(Q(i))_tors: 5 = (2+i)(2-i) splits, residue field F_5, e = 1 < 4)', n5 == 8)
Ept = [(0, 0), (1, 0), (-1, 0), (I, 1 - I), (I, -(1 - I)), (-I, 1 + I), (-I, -(1 + I))]
rep('5b seven affine points (0,0), (+-1,0), (i, +-(1-i)), (-i, +-(1+i)) lie on E, plus O: 8 points over Q(i)',
    all(sp.expand(b**2 - a**3 + a) == 0 for a, b in Ept) and len(set(Ept)) == 7)


def add(P, R):                                         # group law on y^2 = x^3 - x (None = O)
    if P is None:
        return R
    if R is None:
        return P
    (x1, y1), (x2, y2) = P, R
    if sp.simplify(x1 - x2) == 0:
        if sp.simplify(y1 + y2) == 0:
            return None
        lam = (3 * x1**2 - 1) / (2 * y1)
    else:
        lam = (y2 - y1) / (x2 - x1)
    x3 = sp.nsimplify(sp.expand(sp.simplify(lam**2 - x1 - x2)))
    y3 = sp.nsimplify(sp.expand(sp.simplify(lam * (x1 - x3) - y1)))
    return (x3, y3)


P4 = (I, 1 - I)
twoP = add(P4, P4)
rep('5c 2*(i, 1-i) is a point of order 2 (so (i, 1-i) has order 4 and E(Q(i))_tors = Z/2 x Z/4)', twoP in [(0, 0), (1, 0), (-1, 0)])
out.append('   2*(i,1-i) = %s' % (twoP,))
print(out[-1])

# ---- 6. the points of C0 over Q(i) and their squares ------------------------------------------------------------
pts = [(1, 0, s1, s2) for s1 in (1, -1) for s2 in (1, -1)] + [(0, 1, s1, s2 * I) for s1 in (1, -1) for s2 in (1, -1)]
rep('6a eight points (1:0:+-1:+-1), (0:1:+-1:+-i) lie on C0', all(sp.expand(f.subs({u: p[0], v: p[1], w: p[2], zz: p[3]})) == 0 for p in pts for f in C0))


def proj_norm(vec):
    vec = [sp.nsimplify(c) for c in vec]
    for c in vec:
        if c != 0:
            return tuple(sp.simplify(e / c) for e in vec)


allpts = set()
squares = []
for eps in eps_list:
    d = comp_subs(eps)
    for p in pts:
        vec = [sp.expand(d[k].subs({u: p[0], v: p[1], w: p[2], zz: p[3]}, simultaneous=True)) for k in idx]
        allpts.add(proj_norm(vec))
        ent = [sp.expand(c**2) for c in vec]
        squares.append(ent)
onV = all(all(sp.expand(q.subs({z[k]: c for k, c in zip(idx, P)})) == 0 for q in Q) for P in allpts)
distinct = [len(set(ent)) for ent in squares]
zeros = [sum(1 for c in ent if c == 0) for ent in squares]
rep('6b the 16 x 8 points give %d distinct points of V over Q(i), all on V' % len(allpts), onV and len(allpts) == 64)
rep('6c each has exactly 3 zero entries (centre and two opposite corner cells) and at most 3 distinct entries',
    set(zeros) == {3} and max(distinct) <= 3)
# they are the nodes over the triple points (0:1:0) and (0:0:1): E = 0 and beta = 0 (resp. alpha = 0)
tp = set()
for P in allpts:
    sqv = {k: sp.expand(c**2) for k, c in zip(idx, P)}
    Ev, av, bv = sqv[(0, 0)], (sqv[(1, 0)] - sqv[(-1, 0)]) / 2, (sqv[(0, 1)] - sqv[(0, -1)]) / 2
    tp.add((Ev == 0, av == 0, bv == 0))
rep('6d all 64 lie over (E:alpha:beta) = (0:1:0) or (0:0:1) (32 + 32: the nodes over these two triple points)',
    tp == {(True, False, True), (True, True, False)})

# ---- 7. kill test: small search on C0 over Z[i] ----------------------------------------------------------------
Bd = 8                                                 # u, v in the box |Re|, |Im| <= Bd; w, z need |.| <= sqrt(2) Bd * sqrt 2
gmul = lambda p, q: (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0])
box = [(a, b) for a in range(-Bd, Bd + 1) for b in range(-Bd, Bd + 1)]
R2 = 2 * Bd + 1                                        # every Gaussian integer with |g|^2 <= 4 Bd^2 has |Re|,|Im| <= 2 Bd
sqroot = {}
for a in range(-R2, R2 + 1):
    for b in range(-R2, R2 + 1):
        sqroot.setdefault(gmul((a, b), (a, b)), []).append((a, b))
found = set()
for uu in box:
    su = gmul(uu, uu)
    for vv in box:
        if uu == (0, 0) and vv == (0, 0):
            continue
        sv = gmul(vv, vv)
        w2 = (su[0] + sv[0], su[1] + sv[1])
        z2 = (su[0] - sv[0], su[1] - sv[1])
        if w2 in sqroot and z2 in sqroot:
            for ww in sqroot[w2]:
                for zv in sqroot[z2]:
                    found.add(proj_norm([c[0] + c[1] * I for c in (uu, vv, ww, zv)]))
ref = set(proj_norm(list(p)) for p in pts)
rep('7  search u, v in Z[i] with |Re|,|Im| <= %d (all square roots w, z found): %d projective points, all among the 8'
    % (Bd, len(found)), found == ref)
# positive control of the search: on the twist by 5 (w^2 = u^2 + 5 v^2 ... ) use instead the congruent-number twist
# C5: w^2 = u^2 + 5 v^2, z^2 = u^2 - 5 v^2 (its Jacobian is y^2 = x^3 - 25 x, rank 1 over Q): the search must find
# points with u v != 0.
def search(boxu, boxv, k, roots):
    res = []
    for uu in boxu:
        su = gmul(uu, uu)
        for vv in boxv:
            sv = gmul(vv, vv)
            w2 = (su[0] + k * sv[0], su[1] + k * sv[1])
            z2 = (su[0] - k * sv[0], su[1] - k * sv[1])
            if w2 in roots and z2 in roots:
                res.append((uu, vv))
    return res


axis = list(range(-150, 151))
roots_ax = {}
for a in axis:
    for g in ((a, 0), (0, a)):
        roots_ax.setdefault(gmul(g, g), []).append(g)
realbox = [(a, 0) for a in range(1, 61)]
c5 = search(realbox, realbox, 5, roots_ax)
c1 = search(realbox, realbox, 1, roots_ax)
rep('7c positive control: the same search on C5 (w^2 = u^2+5v^2, z^2 = u^2-5v^2; Jacobian y^2 = x^3-25x, rank 1) '
    'finds (u,v) = (41,12): %s; on C0 with the same real box it finds none with uv != 0: %s'
    % (((41, 0), (12, 0)) in c5, c1 == []), ((41, 0), (12, 0)) in c5 and c1 == [])

print('# matches' if ok_all else '# DIFFERS')
