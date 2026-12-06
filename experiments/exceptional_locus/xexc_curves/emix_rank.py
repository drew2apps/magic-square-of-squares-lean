"""Written by an AI model, not read by a person.

Task B: the Mordell-Weil rank of the mixed pair curve
    E_mix:  y^2 = X (X - 2 H+)(X - 2 H-),   H+- = C^2 -+ A B = x^4 -+ 2x^3 + 2x^2 +- 2x + 1   (x = m/n)
over Q(x), over the function field Q(y) of the base of X_exc (x = (y^2 - 1)/(2y)), and the same for the centre
curves E_c1, E_c2.

Sections.
  1. Kodaira fibres, Euler number, trivial lattice and the bound  rank <= h^{1,1} - rank(trivial)  for each surface.
     The curve y^2 = X (X - D a)(X - D b) has, at a place where (D a, D b, D (a - b)) have orders (mu, mu, mu + n)
     in some order, the fibre I_{2n} if mu is even and I*_{2n} if mu is odd.
  2. E_mix descends to the w-line, w = x - 1/x:  H+- = x^2 (w^2 -+ 2w + 4).  So
        E_mix(Q(x)) (x) Q = R(Q(w)) (x) Q  +  R'(Q(w)) (x) Q,
     R: y^2 = X (X - 2(w^2-2w+4))(X - 2(w^2+2w+4)) a rational elliptic surface (rank exactly 2 over an algebraic
     closure), R' its twist by w^2 + 4 (a K3 surface), and
        E_mix(Q(y)) (x) Q = E_mix(Q(x)) (x) Q  +  E''(Q(x)) (x) Q,   E'' = twist of E_mix by x^2 + 1.
  3. Upper bounds by reduction: for a prime p of good reduction of the configuration, the characteristic
     polynomial of Frobenius on the part T of H^2 orthogonal to the trivial lattice, from the sums of the traces
     a_v over P^1(F_{p^k}), k <= dim(T)/2.  The rank over Q(base) is at most the multiplicity of the eigenvalue p,
     the rank over an algebraic closure at most the number of eigenvalues p * (root of unity).
  4. Lower bounds: explicit sections (from the points t = +-x^+-1 of the four quartics y^2 = F_i F_j, i in {0, 8},
     j in {L, U}, and from the degenerate solutions t = +-1 over Q(y)), and the rank of their height pairing at
     specialisations.  A height pairing of rank r at one specialisation proves rank >= r for the sections
     (specialisation is a homomorphism); the number is computed in floating point (60 digits) and the pivots are
     far from the threshold.
  5. Conclusions (printed).

Run from the repository root:  python3 -I experiments/exceptional_locus/xexc_curves/emix_rank.py
"""
import pathlib
import sys
from fractions import Fraction

import cypari2

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
pari = cypari2.Pari()
pari.allocatemem(1024 * 10**6, silent=True)
pari.set_real_precision(60)
X = pari('x')
OK = True


def check(cond, msg):
    global OK
    print(('ok   ' if cond else 'FAIL ') + msg)
    if not cond:
        OK = False


def deg(p):
    p = pari(p)
    return int(pari.poldegree(p)) if p != 0 else -10**9


# ---------------------------------------------------------------------------------------------------------
# 1. fibres

def kodaira(a, b, d=1):
    """Fibres of y^2 = X (X - d a)(X - d b) over the x-line.  Returns a list of (type, n, number of geometric
    points) with type 'I' or 'I*' and index 2n."""
    a, b, d = pari(a), pari(b), pari(d)
    tri = [d * a, d * b, d * (a - b)]
    out = []
    fa = pari.factor(tri[0] * tri[1] * tri[2])
    for k in range(len(fa[0])):
        f = fa[0][k]
        if deg(f) <= 0:
            continue
        vals = [int(pari.valuation(c, f)) for c in tri]
        mu = min(vals)
        assert sorted(vals)[1] == mu
        n = sum(vals) - 3 * mu
        if mu % 2 == 0 and n == 0:
            continue
        out.append(('I' if mu % 2 == 0 else 'I*', 2 * n, deg(f)))
    vals = [-deg(c) for c in tri]
    mu = min(vals)
    assert sorted(vals)[1] == mu
    n = sum(vals) - 3 * mu
    if not (mu % 2 == 0 and n == 0):
        out.append(('I' if mu % 2 == 0 else 'I*', 2 * n, 1))
    return out


def invariants(fibs):
    e = sum((n if ty == 'I' else n + 6) * c for ty, n, c in fibs)
    triv = 2 + sum((n - 1 if ty == 'I' else n + 4) * c for ty, n, c in fibs)
    assert e % 12 == 0
    chi = e // 12
    b2 = 12 * chi - 2
    return {'e': e, 'chi': chi, 'triv': triv, 'b2': b2, 'dimT': b2 - triv, 'bound': 10 * chi - triv}


def describe(fibs):
    cnt = {}
    for ty, n, c in fibs:
        key = '%s_%d' % (ty, n)
        cnt[key] = cnt.get(key, 0) + c
    return ' + '.join('%d %s' % (cnt[k], k) for k in sorted(cnt))


Hp = X**4 - 2 * X**3 + 2 * X**2 + 2 * X + 1
Hm = X**4 + 2 * X**3 + 2 * X**2 - 2 * X + 1
Cx = X**2 + 1
SURF = {
    'E_mix / x-line': (2 * Hp, 2 * Hm, 1),
    'R / w-line': (2 * (X**2 - 2 * X + 4), 2 * (X**2 + 2 * X + 4), 1),
    "R' = R twisted by w^2+4 / w-line": (2 * (X**2 - 2 * X + 4), 2 * (X**2 + 2 * X + 4), X**2 + 4),
    "E'' = E_mix twisted by x^2+1 / x-line": (2 * Hp, 2 * Hm, Cx),
    'E_c1 / x-line': (2 * (X - 1)**2, 2 * (X + 1)**2, Cx),
    'E_c1 twisted by x^2+1 / x-line': (2 * (X - 1)**2, 2 * (X + 1)**2, 1),
    'E_c2 / x-line': (pari(16), 16 * X**2, Cx),
    'E_c2 twisted by x^2+1 / x-line': (pari(16), 16 * X**2, 1),
}
print('## 1. Fibres and the bound rank <= 10 chi - rank(trivial lattice)')
INV = {}
for nm, (a, b, d) in SURF.items():
    fibs = kodaira(a, b, d)
    INV[nm] = invariants(fibs)
    iv = INV[nm]
    print('   %-40s %-26s e = %d, chi = %d, trivial rank %d, dim T = %d, rank <= %d'
          % (nm, describe(fibs), iv['e'], iv['chi'], iv['triv'], iv['dimT'], iv['bound']))
check(INV['E_mix / x-line']['bound'] == 6 and INV['R / w-line']['bound'] == 2 and INV['R / w-line']['chi'] == 1
      and INV["R' = R twisted by w^2+4 / w-line"]['bound'] == 4
      and INV["E'' = E_mix twisted by x^2+1 / x-line"]['bound'] == 8,
      'E_mix: K3, twelve I_2, rank <= 6 = 2 (R, rational: exact) + 4 (R\', K3);  E\'\': chi = 3, rank <= 8;  '
      'so rank E_mix over C(y) <= 14')
check(INV['E_c1 twisted by x^2+1 / x-line']['bound'] == 0 and INV['E_c2 twisted by x^2+1 / x-line']['bound'] == 0
      and INV['E_c1 twisted by x^2+1 / x-line']['chi'] == 1 and INV['E_c2 twisted by x^2+1 / x-line']['chi'] == 1
      and INV['E_c1 / x-line']['bound'] == 2 and INV['E_c2 / x-line']['bound'] == 2,
      'E_c1, E_c2: K3 over the x-line, rank <= 2; their twists by x^2+1 are rational elliptic surfaces of rank 0 '
      '(exact), so E_c(Q(y)) (x) Q = E_c(Q(x)) (x) Q')

# ---------------------------------------------------------------------------------------------------------
print()
print('## 2. Descent to w = x - 1/x, and the partner')
w = X - 1 / X
check(Hp == X**2 * (w**2 - 2 * w + 4) and Hm == X**2 * (w**2 + 2 * w + 4) and w**2 + 4 == (Cx / X)**2,
      'H+- = x^2 (w^2 -+ 2w + 4) and w^2 + 4 = ((x^2+1)/x)^2')
# x^2+1 under x -> -1/x is (x^2+1)/x^2, and y -> (y-1)/(y+1) lifts x -> -1/x with order 4
yy = pari('y')
xofy = (yy**2 - 1) / (2 * yy)
cy = (yy - 1) / (yy + 1)
check(pari.subst(xofy, yy, cy) == -1 / xofy and pari.subst(cy, yy, cy) == -1 / yy,
      'x((y-1)/(y+1)) = -1/x(y) and the square of y -> (y-1)/(y+1) is y -> -1/y: Q(y)/Q(w) is cyclic of degree 4, '
      'so the rank of E\'\'(Q(x)) is even (it is a module over Z[i])')


def emix(m, n):
    A, B, C = m * m - n * n, 2 * m * n, m * m + n * n
    return pari.ellinit([0, -4 * C * C, 0, 4 * (C * C - A * B) * (C * C + A * B), 0])


def minimal(E):
    res = pari.ellminimalmodel(E, None)
    return res


same = 0
tested = 0
for (m, n) in [(2, 1), (3, 1), (3, 2), (4, 3), (5, 2), (7, 4), (12, 5), (9, 7)]:
    E1 = pari.ellminimalmodel(emix(m, n))
    E2 = pari.ellminimalmodel(emix(m + n, m - n))
    tested += 1
    same += int([E1[k] for k in range(5)] == [E2[k] for k in range(5)])
check(same == tested, 'E_mix at (m+n, m-n) is Q-isomorphic to E_mix at (m, n): %d of %d ratios (identity: '
      'C\'^2 -+ A\'B\' = 4 (C^2 -+ AB)); so the two types of exceptional ratio give the same curves' % (same, tested))

# ---------------------------------------------------------------------------------------------------------
print()
print('## 3. Frobenius on T (upper bounds)')
pari("""trsum(p,k,A,B,D,ai,bi,addinf)={my(q=p^k,g=ffgen(q,'a),z=ffprimroot(g),v,S=0,a,b,d,j);
  for(j=0,q-1, v=if(j==0,0*g,z^j); d=subst(D,'x,v)*g^0; if(d==0, next);
    a=d*subst(A,'x,v); b=d*subst(B,'x,v);
    if(a==0, S+=if(issquare(-b),1,-1); next);
    if(b==0, S+=if(issquare(-a),1,-1); next);
    if(a==b, S+=if(issquare(a),1,-1); next);
    S+=ellap(ellinit([0,-(a+b),0,a*b,0])));
  if(!addinf, a=ai*g^0; b=bi*g^0;
    if(a==0, S+=if(issquare(-b),1,-1), if(b==0, S+=if(issquare(-a),1,-1), if(a==b, S+=if(issquare(a),1,-1),
      S+=ellap(ellinit([0,-(a+b),0,a*b,0]))))));
  S}""")


def good_prime(a, b, d, p):
    """The bad points stay distinct modulo p and no degree drops."""
    a, b, d = pari(a), pari(b), pari(d)
    rad = pari(1)
    for c in (d, a, b, a - b):
        fa = pari.factor(c)
        for k in range(len(fa[0])):
            f = fa[0][k]
            if deg(f) > 0 and pari.gcd(rad, f) == 1:
                rad = rad * f
    radp = rad * pari.Mod(1, p)
    if deg(pari.lift(radp)) != deg(rad):
        return False
    if deg(pari.gcd(radp, pari.deriv(radp))) > 0:
        return False
    for c in (d * a, d * b, d * (a - b)):
        if deg(pari.lift(c * pari.Mod(1, p))) != deg(c):
            return False
    return True


def frob_poly(a, b, d, p, dimT):
    """Q(T) = prod (1 - u_j T), u_j = eigenvalues of Frobenius on T divided by p.  Returns a PARI polynomial with
    rational coefficients and the list of normalised power sums."""
    a, b, d = pari(a), pari(b), pari(d)
    N = max(deg(d * a), deg(d * b))
    if N % 2:
        ai, bi, addinf = 0, 0, 1
    else:
        ai = int(pari.polcoef(d * a, N))
        bi = int(pari.polcoef(d * b, N))
        addinf = 0
    half = dimT // 2
    s = []
    for k in range(1, half + 1):
        S = int(pari('trsum')(p, k, a, b, d, ai, bi, addinf))
        s.append(Fraction(-S, p**k))
    e = [Fraction(1)]
    for k in range(1, half + 1):
        e.append(sum((-1)**(i - 1) * e[k - i] * s[i - 1] for i in range(1, k + 1)) / k)
    cands = []
    for sign in (1, -1):
        if sign == -1 and e[half] != 0:
            continue
        full = e[:] + [sign * e[dimT - k] for k in range(half + 1, dimT + 1)]
        pol = sum(pari('(%d)/(%d)' % (((-1)**k * full[k]).numerator, ((-1)**k * full[k]).denominator)) * X**k
                  for k in range(dimT + 1))
        # Weil: all roots of absolute value 1
        rts = pari.polroots(pol)
        if all(abs(float(pari.abs(r)) - 1) < 1e-9 for r in rts):
            cands.append(pol)
    return cands, s


def unit_data(pol):
    """(multiplicity of the root 1, number of roots that are roots of unity)."""
    m1 = int(pari.valuation(pol, X - 1))
    fa = pari.factor(pol)
    nu = 0
    for k in range(len(fa[0])):
        if int(pari.poliscyclo(fa[0][k])) > 0:
            nu += deg(fa[0][k]) * int(fa[1][k])
    return m1, nu


def artin_tate_class(pol, p, alpha):
    """Squarefree class of p^alpha * prod_{u != 1} (1 - u) for the eigenvalues u of the T-part."""
    m1 = int(pari.valuation(pol, X - 1))
    val = pari.subst(pol / (1 - X)**m1, X, 1)
    assert val > 0
    return int(pari.core(pari.numerator(val) * pari.denominator(val) * p**alpha))


BOUNDS = {}
ATCLASS = {}
PLAN = [
    ('R / w-line', [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]),
    ("R' = R twisted by w^2+4 / w-line", [5, 7, 11, 13, 17, 19, 23, 47, 71]),
    ("E'' = E_mix twisted by x^2+1 / x-line", [5, 7]),
    ('E_c1 / x-line', [5, 7, 11, 13, 17, 19, 23, 29, 31]),
    ('E_c2 / x-line', [5, 7, 11, 13, 17, 19, 23, 29, 31]),
]
for nm, primes in PLAN:
    a, b, d = SURF[nm]
    dimT = INV[nm]['dimT']
    best1, bestu = dimT, dimT
    print('   %s (dim T = %d)' % (nm, dimT))
    for p in primes:
        if not good_prime(a, b, d, p):
            print('      p = %d: skipped (the bad fibres do not stay distinct)' % p)
            continue
        cands, s = frob_poly(a, b, d, p, dimT)
        if len(cands) != 1:
            print('      p = %d: %d candidates for the sign of the functional equation; skipped' % (p, len(cands)))
            continue
        m1, nu = unit_data(cands[0])
        best1, bestu = min(best1, m1), min(bestu, nu)
        atc = artin_tate_class(cands[0], p, INV[nm]['chi'] - 1)
        ATCLASS.setdefault(nm, {})[p] = (m1, atc)
        print('      p = %d: prod(1 - u T) = %s;  multiplicity of u = 1: %d;  roots of unity: %d;  '
              'class of p^(chi-1) prod_{u != 1}(1 - u): %d'
              % (p, str(pari.factor(cands[0])).replace('Mat(', '').replace('\n', ' '), m1, nu, atc))
    BOUNDS[nm] = (best1, bestu)
    print('      => rank over Q(base) <= %d, over an algebraic closure <= %d' % (best1, bestu))

# ---------------------------------------------------------------------------------------------------------
print()
print('## 4. Sections and their height pairings at specialisations (lower bounds)')
T = pari('t')


def quartics(m, n):
    F0 = m * m + n * n * T**2
    F8 = n * n + m * m * T**2
    L = ((m + n) * (T - 1))**2 + ((m - n) * (T + 1))**2
    U = ((m - n) * (T - 1))**2 + ((m + n) * (T + 1))**2
    mq, nq = pari(m), pari(n)
    return [('0L', F0 * L, mq / nq), ('0U', F0 * U, -mq / nq), ('8L', F8 * L, nq / mq), ('8U', F8 * U, -nq / mq)]


class Quartic:
    """y^2 = q(t) with the rational point (t0, y0), y0 != 0, and the map P -> [P - P0] to the Weierstrass model
    y^2 + a1 x y + a3 y = x^3 + a2 x^2 + a4 x + a6 (the standard transformation for a quartic whose constant term
    is a square), followed by the change of variables to the minimal model."""

    def __init__(self, q, t0, Emin):
        self.q, self.t0 = q, t0
        y0sq = pari.subst(q, T, t0)
        assert pari.issquare(y0sq) and y0sq != 0
        self.y0 = pari.sqrt(y0sq * pari('1.')).round() if False else pari.sqrtint(pari.numerator(y0sq)) / pari.sqrtint(pari.denominator(y0sq))
        assert self.y0**2 == y0sq
        sh = pari.subst(q, T, T + t0)
        self.a, self.b, self.c, self.d = [pari.polcoef(sh, k) for k in (4, 3, 2, 1)]
        qq = self.y0
        self.ai = [self.d / qq, self.c - self.d**2 / (4 * qq**2), 2 * qq * self.b, -4 * qq**2 * self.a]
        self.ai.append(self.ai[1] * self.ai[3])
        E = pari.ellinit(self.ai)
        res = pari.ellminimalmodel(E, None)
        self.E = E
        Em = pari.ellminimalmodel(E)
        self.same = [Em[k] for k in range(5)] == [Emin[k] for k in range(5)]
        # change of variables to the minimal model
        self.ch = pari('(E)->my(v);ellminimalmodel(E,&v);v')(E)
        self.Emin = Emin

    def point(self, t, y):
        """Image of (t, y) != P0."""
        qq, a, b, c, d = self.y0, self.a, self.b, self.c, self.d
        u = pari(t) - self.t0
        if u == 0:
            assert pari(y) == -qq
            v1 = -d / (2 * qq)
            v2 = (d**2 / (4 * qq**2) - c) / (2 * qq)
            P = [2 * qq * v2, 2 * qq * (2 * v1 * v2 - b)]
        else:
            v = pari(y)
            P = [(2 * qq * (v + qq) + d * u) / u**2,
                 (4 * qq**2 * (v + qq) + 2 * qq * (d * u + c * u**2) - d**2 * u**2 / (2 * qq)) / u**3]
        assert pari.ellisoncurve(self.E, P)
        P2 = pari.ellchangepoint(P, self.ch)
        assert pari.ellisoncurve(self.Emin, P2)
        return P2


def numrank(G, n):
    """Rank of a positive semidefinite n x n PARI real matrix, by pivoted elimination.  A pivot is accepted if it
    is at least 1e-10 times the largest diagonal entry.  Returns (rank, smallest accepted pivot, largest rejected
    pivot), the last two relative to the largest diagonal entry."""
    M = [[G[i][j] for j in range(n)] for i in range(n)]
    scale = max([abs(float(M[i][i])) for i in range(n)] + [1e-300])
    used = [False] * n
    pivots = []
    rejected = 0.0
    for _ in range(n):
        piv, best = -1, 0.0
        for i in range(n):
            if not used[i] and abs(float(M[i][i])) > best:
                piv, best = i, abs(float(M[i][i]))
        if piv < 0:
            break
        if best < 1e-10 * scale:
            rejected = best / scale
            break
        pivots.append(best / scale)
        used[piv] = True
        for i in range(n):
            if not used[i]:
                f = M[i][piv] / M[piv][piv]
                for j in range(n):
                    M[i][j] = M[i][j] - f * M[piv][j]
    return len(pivots), (min(pivots) if pivots else 0.0), rejected


def span_ranks(m, n, exceptional):
    Emin = pari.ellminimalmodel(emix(m, n))
    S, T1, Tm = [], [], []
    allsame = True
    for nm, q, t0 in quartics(m, n):
        Q = Quartic(q, t0, Emin)
        allsame = allsame and Q.same
        S.append(Q.point(t0, -Q.y0))
        if exceptional:
            for tv, lst in ((1, T1), (-1, Tm)):
                ysq = pari.subst(q, T, tv)
                assert pari.issquare(ysq)
                lst.append(Q.point(tv, pari.sqrtint(ysq)))
    out = {'same': allsame}
    for key, pts in (('S', S), ('S+T(1)', S + T1), ('S+T', S + T1 + Tm), ('T', T1 + Tm)):
        if not pts:
            continue
        G = pari.ellheightmatrix(Emin, pts)
        out[key] = numrank(G, len(pts))
    return out


def centre_rank(m, n, which):
    """Rank of the span of the sections of E_c1 (which = 1) or E_c2 (which = 2) coming from the degenerate values
    of t at which F_j F4 is a square in Q(x): t = 1, -1 for F0 F4, F8 F4; t = 0 for L F4, U F4."""
    C = m * m + n * n
    F4 = 2 * C * (T**2 + 1)
    F0 = m * m + n * n * T**2
    F8 = n * n + m * m * T**2
    L = ((m + n) * (T - 1))**2 + ((m - n) * (T + 1))**2
    U = ((m - n) * (T - 1))**2 + ((m + n) * (T + 1))**2
    if which == 1:
        E = pari.ellinit([0, -(2 * C * (m - n)**2 + 2 * C * (m + n)**2), 0, 4 * C * C * (m * m - n * n)**2, 0])
        data = [(F0 * F4, 1, [-1]), (F8 * F4, 1, [-1])]
    else:
        E = pari.ellinit([0, -(16 * C * n * n + 16 * C * m * m), 0, 256 * C * C * m * m * n * n, 0])
        data = [(L * F4, 0, []), (U * F4, 0, [])]
    Emin = pari.ellminimalmodel(E)
    pts = []
    allsame = True
    for q, t0, others in data:
        Q = Quartic(q, pari(t0), Emin)
        allsame = allsame and Q.same
        pts.append(Q.point(t0, -Q.y0))
        for tv in others:
            ysq = pari.subst(q, T, tv)
            assert pari.issquare(ysq)
            pts.append(Q.point(tv, pari.sqrtint(ysq)))
    G = pari.ellheightmatrix(Emin, pts)
    return allsame, numrank(G, len(pts))


print('   (a) ratios with m^2+n^2 not a square and not twice a square: the four sections S_ij = [P0\' - P0]')
gen = [(2, 1), (3, 2), (5, 2), (7, 3), (5, 4), (8, 3), (9, 4), (11, 2), (10, 7), (13, 6)]
rS, gaps, jac_ok = [], [], True
for (m, n) in gen:
    res = span_ranks(m, n, False)
    rS.append(res['S'][0])
    gaps.append((res['S'][1], res['S'][2]))
    jac_ok = jac_ok and res['same']
print('      rank of the span of the four S_ij at %d ratios: %s' % (len(gen), sorted(set(rS))))
print('      smallest accepted pivot >= %.0e, largest rejected pivot <= %.0e (relative)'
      % (10 ** int(__import__('math').floor(__import__('math').log10(min(g[0] for g in gaps)))),
         10 ** int(__import__('math').ceil(__import__('math').log10(max(g[1] for g in gaps) + 1e-300)))))
check(jac_ok, 'the Jacobians of the four quartics y^2 = F_i F_j have the minimal model of E_mix at the %d ratios' % len(gen))
check(set(rS) == {1}, 'the four sections S_ij span a group of rank 1 at each of the %d ratios: rank E_mix(Q(x)) >= 1' % len(gen))
print('   (b) ratios with m^2+n^2 a square: S_ij and the points T_ij(+-1) = [P(t = +-1) - P0]')
exc = [(4, 3), (12, 5), (15, 8), (24, 7), (21, 20), (35, 12), (40, 9), (45, 28), (55, 48), (56, 33)]
rAll, rT, gaps = [], [], []
for (m, n) in exc:
    res = span_ranks(m, n, True)
    rAll.append(res['S+T'][0])
    rT.append(res['T'][0])
    gaps.append((res['S+T'][1], res['S+T'][2]))
    print('      (%d,%d): rank of the span of S: %d; of S and T(1): %d; of S, T(1), T(-1): %d; of T alone: %d'
          % (m, n, res['S'][0], res['S+T(1)'][0], res['S+T'][0], res['T'][0]))
print('      smallest accepted pivot >= %.0e, largest rejected pivot <= %.0e (relative)'
      % (10 ** int(__import__('math').floor(__import__('math').log10(min(g[0] for g in gaps)))),
         10 ** int(__import__('math').ceil(__import__('math').log10(max(g[1] for g in gaps) + 1e-300)))))
lowQx = max(rS)
lowQy = max(rAll)
check(set(rAll) == {3}, 'S and T together span a group of rank 3 at each of the %d ratios: rank E_mix(Q(y)) >= 3' % len(exc))
print('   (c) centre curves: sections from t = +-1 (F0 F4, F8 F4) and t = 0 (L F4, U F4), defined over Q(x)')
rc = {1: [], 2: []}
cj = True
for which in (1, 2):
    for (m, n) in gen:
        same_c, res = centre_rank(m, n, which)
        cj = cj and same_c
        rc[which].append(res[0])
    print('      E_c%d: rank of the span at %d ratios: %s' % (which, len(gen), sorted(set(rc[which]))))
check(cj, 'the Jacobians of y^2 = F_j F4 have the minimal models of E_c1 (j = 0, 8) and E_c2 (j = L, U)')
check(set(rc[1]) == {1} and set(rc[2]) == {1}, 'rank E_c1(Q(x)) >= 1 and rank E_c2(Q(x)) >= 1')

# ---------------------------------------------------------------------------------------------------------
print()
print('## 5. Comparison of discriminants (van Luijk\'s argument) and conclusions')
print('   If NS over Q had the same rank as NS over F_p for two primes p, p\' (same Galois orbits of fibre')
print('   components, and Mordell-Weil rank equal to the multiplicity m of u = 1), the two discriminants would')
print('   agree up to squares.  By the Artin-Tate formula the class of disc NS(X/F_p) is, up to the sign')
print('   (-1)^(rho-1) and a power of 2 from the swapped pairs of components (2^6 in each case below), the class')
print('   printed in section 3.')
nmR = "R' = R twisted by w^2+4 / w-line"
clsR = {p: c for p, (m1, c) in ATCLASS[nmR].items() if p % 24 == 23 and m1 == 2}
print('   R\' (w-line), primes p = 23 mod 24 (inert in Q(i) and Q(sqrt -3)) with m = 2: classes %s' % clsR)
vlR = len(set(clsR.values())) >= 2
print('   the classes %s: the comparison gives %s for R\'' % ('differ' if vlR else 'agree',
      'rank R\'(Q(w)) <= 1' if vlR else 'no conclusion'))
vlc = {}
for nm in ('E_c1 / x-line', 'E_c2 / x-line'):
    cl = {p: c for p, (m1, c) in ATCLASS[nm].items() if p % 4 == 3 and m1 == 2}
    vlc[nm] = len(set(cl.values())) >= 2
    print('   %s, primes p = 3 mod 4 with m = 2: classes %s' % (nm, cl))
check(all(vlc.values()), 'two classes differ for each centre curve: rank E_c1(Q(x)) <= 1 and rank E_c2(Q(x)) <= 1')
upR = BOUNDS['R / w-line'][0]
upRp = 1 if vlR else BOUNDS[nmR][0]
upE2 = BOUNDS["E'' = E_mix twisted by x^2+1 / x-line"][0]
upQx = upR + upRp
upQy = upQx + upE2
print('   E_mix over Q(x):   %d <= rank <= %d   (R: %d, R\': %d)' % (lowQx, upQx, upR, upRp))
print('   E_mix over Q(y):   %d <= rank <= %d   (E\'\': <= %d)' % (lowQy, upQy, upE2))
print('   E_mix over Qbar(x): rank <= 2 + %d;  over Qbar(y): rank <= 2 + %d + %d'
      % (BOUNDS[nmR][1], BOUNDS[nmR][1], BOUNDS["E'' = E_mix twisted by x^2+1 / x-line"][1]))
upc = 1 if all(vlc.values()) else 2
print('   E_c1, E_c2 over Q(x) and over Q(y): 1 <= rank <= %d' % upc)
check(lowQx == 1 and upQx in (1, 2), 'rank E_mix(Q(x)) is 1 or 2 (specialise.py decides: 1)')
check(lowQy == 3 and upQy in (3, 4), 'rank E_mix(Q(y)) is 3 or 4 (specialise.py decides: 3)')
check(upc == 1, 'rank E_c1(Q(y)) = rank E_c2(Q(y)) = 1 = N - 1 for N = 2')
print('# matches' if OK else '# DIFFERS')
