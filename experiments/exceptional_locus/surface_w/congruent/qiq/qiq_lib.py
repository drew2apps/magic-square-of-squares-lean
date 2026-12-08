# Written with Claude (an AI model). Tier D. push3_qiq: sigma-model over Q(i) and its six elliptic quotients.
# Gaussian rationals as Python pairs/complex via fractions; PARI via cypari2 for curves.
from fractions import Fraction as Fr
from math import gcd
import cypari2
pari = cypari2.Pari()
pari.allocatemem(2 * 10**9)
pari.default("parisizemax", 4 * 10**9)

def core(n):
    n = abs(int(n))
    return int(pari.core(n)) if n else 0

def gauss_mul(z, w):
    return (z[0]*w[0] - z[1]*w[1], z[0]*w[1] + z[1]*w[0])

def gauss_conj(z):
    return (z[0], -z[1])

def kappa_of(z):
    """kappa of z = X + iY in Z[i] with square norm (definition: core(2(w+X)), or core(2(w-X)) if w+X=0)."""
    X, Y = z
    w2 = X*X + Y*Y
    w = int(pari.sqrtint(w2))
    assert w*w == w2
    v = 2*(w + X) if w + X != 0 else 2*(w - X)
    return core(v)

def fibre_data(r, s):
    s1 = r*r - s*s; s2 = 2*r*s
    return dict(s1=s1, s2=s2, a=s1+s2, b=s1-s2, m=s1*s2, N=r*r+s*s)

def kappas_gcd(tau, sig):
    """Individual classes (kappa1..kappa4) by the gcd form (push2_aprime R3b), tau=(r,s), sig=(p,q) normalised.
    Z1 = a t1 + i b t2, Z2 = b t1 + i a t2, Z3 = a' s1 + i b' s2, Z4 = b' s1 + i a' s2 (primes: sigma-fibre)."""
    T = fibre_data(*tau); S = fibre_data(*sig)
    s1, s2, a, b = T['s1'], T['s2'], T['a'], T['b']
    t1, t2, a2, b2 = S['s1'], S['s2'], S['a'], S['b']
    def kap(x, y):
        g = gcd(x, y)
        return core(g) * (2 if (x // g) % 2 == 0 else 1)
    k1 = kap(a*t1, b*t2); k2 = kap(b*t1, a*t2); k3 = kap(a2*s1, b2*s2); k4 = kap(b2*s1, a2*s2)
    # reduce mod squares (core of product with 2 handled)
    return tuple(core(k) for k in (k1, k2, k3, k4))

# ---- sigma-model on F_tau: Zj as binary forms in (U, V), V = conj(U) at the W-point ----
# Z1 = s1 U^2 + s2 V^2, Z2 = s1 U^2 - s2 V^2, Z3 = (b U^2 + i a V^2)/(1+i), Z4 = (a U^2 - i b V^2)/(1-i)
# As pairs (coef of U^2, coef of V^2) in Q(i), represented as PARI Mod(.,y^2+1) strings.
def forms_tau(tau):
    T = fibre_data(*tau)
    s1, s2, a, b = T['s1'], T['s2'], T['a'], T['b']
    y = pari('Mod(y, y^2+1)')
    Z = {1: (s1 + 0*y, s2 + 0*y), 2: (s1 + 0*y, -s2 + 0*y),
         3: (b/(1+y), a*y/(1+y)), 4: (a/(1-y), -b*y/(1-y))}
    return Z

def quartic(tau, j, k, c):
    """C_jk: Y^2 = c Zj Zk = alpha x^4 + beta x^2 + gamma (x = U/V). Returns (alpha, beta, gamma) as PARI Mods."""
    Z = forms_tau(tau)
    (p1, q1), (p2, q2) = Z[j], Z[k]
    return (c*p1*p2, c*(p1*q2 + p2*q1), c*q1*q2)

def jac_from_even_quartic(al, be, ga):
    """Jacobian of Y^2 = al x^4 + be x^2 + ga: y^2 = x^3 - 2 be x^2 + (be^2 - 4 al ga) x, scaled to integral coeffs."""
    A = -2*be; B = be*be - 4*al*ga
    # scale x -> x/u^2: A -> u^2 A, B -> u^4 B ; choose u = common denominator (rational integer)
    d = int(pari.denominator(pari.lift(A))) if True else 1
    d = int(pari.lcm(pari.denominator(pari.content(pari.lift(A))), pari.denominator(pari.content(pari.lift(B)))))
    u = d
    return (A*u**2, B*u**4)

# ---------------- rank machinery ----------------
SIMON = "/usr/local/lib/python3.13/dist-packages/sage/ext_data/pari/simon/"
_simon_loaded = [False]
def load_simon(maxprob=60):
    if _simon_loaded[0]: return
    for f in ["ellcommon.gp", "ellQ.gp", "ell.gp", "qfsolve.gp", "resultant3.gp"]:
        pari(f'read("{SIMON}{f}")')
    pari(f'DEBUGLEVEL_ell=0; LIM1=2; LIM3=4; LIMTRIV=2; MAXPROB={maxprob}; LIMBIGPRIME=30;')
    pari('bnfK = bnfinit(y^2+1,1);')
    _simon_loaded[0] = True

def curve_jk(tau, j, k, c):
    al, be, ga = quartic(tau, j, k, c)
    A, B = jac_from_even_quartic(al, be, ga)
    return (al, be, ga), (A, B)

def tors2_dim(A, B):
    """dim_F2 E(Q(i))[2] for y^2 = x(x^2 + A x + B)."""
    load_simon()
    D = pari.lift(A*A - 4*B)
    return 2 if int(pari(f'#nfroots(bnfK, x^2 - ({D}))')) > 0 else 1

def simon_rank(A, B, timeout=300):
    load_simon()
    pari.set_debug_level if False else None
    cmd = f'alarm({timeout}, bnfellrank(bnfK, [0, {A}, 0, {B}, 0]))'
    try:
        R = pari(cmd)
    except BaseException as ex:
        if 'Alarm' in type(ex).__name__: return None, None, 'timeout'
        return None, None, 'error: ' + str(ex)[:80]
    if pari.type(R) == 't_ERROR':
        return None, None, 'timeout'
    t = tors2_dim(A, B)
    return int(R[0]), int(R[1]) - t, [str(P) for P in R[2]]

def ellrank_Q(ainvs, effort=1):
    E = pari.ellinit(ainvs)
    R = pari.ellrank(E, effort)
    return int(R[0]), int(R[1])

def rank_E12(tau, c):
    """E_12 on F_tau with class c = k1 k2: rank over Q(i) = 2 rank E_n(Q), n = core(c m)."""
    n = core(c * fibre_data(*tau)['m'])
    lo, hi = ellrank_Q([0, 0, 0, -n*n, 0])
    return 2*lo, 2*hi

def rank_E34(tau, c):
    """E_34 on F_tau with class c = k3 k4: rank over Q(i) = rank E_ab^(c)(Q) + rank E_ab^(-c)(Q),
    E_ab: y^2 = x(x - a^2)(x + b^2)."""
    T = fibre_data(*tau); a, b = T['a'], T['b']
    out = []
    for cc in (c, -c):
        out.append(ellrank_Q([0, cc*(b*b - a*a), 0, -cc*cc*a*a*b*b, 0]))
    return out[0][0] + out[1][0], out[0][1] + out[1][1], out

# ---------------- points of C_jk when rank E_jk(Q(i)) = 0 ----------------
_nfK = [None]
def nfK():
    if _nfK[0] is None: _nfK[0] = pari.nfinit(pari('y^2+1'))
    return _nfK[0]

def sqrt_in_K(z):
    """list of square roots of z (PARI Mod) in Q(i)."""
    if z == 0: return [z]
    L = pari.lift(z)
    rts = pari(f'nfroots(nfinit(y^2+1), x^2 - ({L}))')
    return [pari.Mod(pari.lift(pari.nfbasistoalg(nfK(), r)) if False else r, pari('y^2+1')) for r in rts]

def C_points_from_torsion(al, be, ga):
    """C: Y^2 = al x^4 + be x^2 + ga over Q(i). Maps to E': Y^2 = X^3 + be X^2 + al ga X via X = ga/x^2.
    If E'(Q(i)) is finite (rank 0), returns the full list of x-coordinates of C(Q(i)) (x = 'inf' allowed) and
    the torsion structure of E'."""
    nf = nfK()
    Ep = pari.ellinit([0, be, 0, al*ga, 0], nf)
    T = pari.elltors(Ep)
    n = int(T[0]); gens = T[2]
    # enumerate group
    pts = [[0]]
    for g in gens:
        new = []
        cur = [0]
        # order of g
        k = 1; P = g
        mult = [[0]]
        while True:
            mult.append(P)
            P = pari.elladd(Ep, P, g); k += 1
            if P == pari('[0]') or (len(P) == 1): break
            if k > 100: break
        pts = [pari.elladd(Ep, a, b) for a in pts for b in mult]
    # dedupe
    seen = []
    for P in pts:
        if all(P != Q for Q in seen): seen.append(P)
    xs = []
    for P in seen:
        if len(P) == 1:   # O  <->  x = 0, needs ga square
            if sqrt_in_K(ga): xs.append('0')
            continue
        X = P[0]
        if X == 0:        # (0,0) <-> x = inf, needs al square
            if sqrt_in_K(al): xs.append('inf')
            continue
        for r in sqrt_in_K(ga / X):
            xs.append(str(pari.lift(r)))
    return n, [str(x) for x in T[1]], xs

# ---------------- E'_1234: base change of the Q-quartic D: y^2 = (c/2)(s1^2 X^2 + s2^2)(b X + a)(a X - b) ----------------
def quartic_Q_1234(tau, c):
    T = fibre_data(*tau); s1, s2, a, b = T['s1'], T['s2'], T['a'], T['b']
    P = pari(f'(({c})/2)*(({s1})^2*x^2 + ({s2})^2)*(({b})*x + ({a}))*(({a})*x - ({b}))')
    return P

def jac_quartic_Q(P):
    """Jacobian over Q of y^2 = P(x), P quartic: y^2 = x^3 - 27 I x - 27 J (Cremona's invariants)."""
    a_, b_, c_, d_, e_ = [pari.polcoef(P, k) for k in (4, 3, 2, 1, 0)]
    I = 12*a_*e_ - 3*b_*d_ + c_*c_
    J = 72*a_*c_*e_ + 9*b_*c_*d_ - 27*a_*d_*d_ - 27*e_*b_*b_ - 2*c_**3
    E = pari.ellinit([0, 0, 0, -27*I, -27*J])
    return pari.ellinit(pari.ellminimalmodel(E))

def rank_E1234(tau, c):
    P = quartic_Q_1234(tau, c)
    E = jac_quartic_Q(P)
    out = []
    for t in (1, -1):
        Et = pari.ellinit(pari.elltwist(E, -4)) if t != 1 else E
        R = pari.ellrank(Et, 1)
        out.append((int(R[0]), int(R[1])))
    return out[0][0] + out[1][0], out[0][1] + out[1][1], out

# ---------------- the extra elliptic quotients E'_S, E''_S (|S| = 3) ----------------
def lin_forms(tau):
    """Zj(X) = u_j X + v_j (X = (U/V)^2), as PARI Mods."""
    return forms_tau(tau)

def cubic_curve(roots_k):
    """Y^2 = prod (x - R_j), R_j in Q(i): integral Weierstrass ainvs [0,a2,0,a4,a6] (as PARI)."""
    den = 1
    for R in roots_k:
        L = pari.lift(R)
        den = int(pari.lcm(den, pari.denominator(pari.content(L)) if L != 0 else 1))
    Rs = [R * den * den for R in roots_k]   # x -> den^2 x
    e1, e2, e3 = Rs
    a2 = -(e1 + e2 + e3); a4 = e1*e2 + e1*e3 + e2*e3; a6 = -e1*e2*e3
    return [0, a2, 0, a4, a6]

def curve_S(tau, S, c, dual=False):
    """E'_S[c]: y^2 = c prod_{j in S}(u_j X + v_j)  (dual=False), E''_S[c]: y^2 = c prod (v_j X + u_j) (dual=True).
    Returns integral ainvs of an isomorphic Weierstrass model over Q(i)."""
    Z = lin_forms(tau)
    uv = [(Z[j][1], Z[j][0]) if dual else (Z[j][0], Z[j][1]) for j in S]
    k = c
    for (u, v) in uv: k = k * u
    roots = [-k * v / u for (u, v) in uv]
    return cubic_curve(roots)

def simon_rank_ainvs(ainvs, timeout=900):
    load_simon()
    a = ','.join(str(x) for x in ainvs)
    try:
        R = pari(f'alarm({timeout}, bnfellrank(bnfK, [{a}]))')
    except BaseException as ex:
        if 'Alarm' in type(ex).__name__: return None, None, 'timeout'
        return None, None, 'error: ' + str(ex)[:80]
    # full 2-torsion over Q(i) for these models
    return int(R[0]), int(R[1]) - 2, [str(P) for P in R[2]]

def simon_viaisog_full2(ainvs, timeout=900):
    """For y^2 = (x-R1)(x-R2)(x-R3) (ainvs [0,a2,0,a4,a6], full 2-torsion over Q(i)): shift R1 to 0 and run Simon's
    2-isogeny descent (avoids the exponential pair enumeration of the complete descent). Upper bound = s - 2."""
    load_simon()
    a2, a4, a6 = ainvs[1], ainvs[3], ainvs[4]
    pol = pari(f'x^3 + ({pari.lift(pari.Mod(a2, pari("y^2+1")))})*x^2 + ({pari.lift(pari.Mod(a4, pari("y^2+1")))})*x + ({pari.lift(pari.Mod(a6, pari("y^2+1")))})')
    rts = pari(f'nfroots(bnfK, {pol})')
    R1 = pari.Mod(pari.nfbasistoalg(pari('bnfK'), rts[0]) if False else rts[0], pari('y^2+1'))
    A = pari.lift(pari(f'Mod(polcoef(subst({pol}, x, x + ({pari.lift(R1)})), 2), y^2+1)'))
    B = pari.lift(pari(f'Mod(polcoef(subst({pol}, x, x + ({pari.lift(R1)})), 1), y^2+1)'))
    try:
        R = pari(f'alarm({timeout}, bnfell2descent_viaisog(bnfK, [0, {A}, 0, {B}, 0]))')
    except BaseException as ex:
        if 'Alarm' in type(ex).__name__: return None, None, 'timeout'
        return None, None, 'error: ' + str(ex)[:80]
    return int(R[0]), int(R[1]) - 2, [str(P) for P in R[2]]
