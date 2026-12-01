"""Written by an AI model, not read by a person.

check_misc.py (hostile review of G2B; own code).
(a) Is Jac(y^2 = F0 L) isogenous OVER Q(T) to the model x(x - 2(C^2 - AB))(x - 2(C^2 + AB)) of E_mix?  (The note
    checks "same isogeny class" at three ratios only, takes the upper bound 3 on the model and the three sections
    on the Jacobian.)  Test: one of the 2-isogenous curves of the Jacobian is isomorphic over Q(T) to the model.
(b) Root numbers at (90,17) of V, W, E+, E-, D, E_a (both types), E_mix.
(c) Silverman-type bounds as used: for multiples jG (j = 1..12) and jG + torsion on each route at 6 ratios,
    is  -U <= h(X) - hhat <= B  with B, U from the formula?  (X on the named integral model.)
(d) Torsion of V at every square-type ratio with r <= 60: is Z/2 x Z/6 ever met?  Torsion of W: always Z/4 x Z/2?
"""
import sys
from math import gcd, isqrt, log
from fractions import Fraction as Fr
import cypari2
pari = cypari2.Pari(); pari.allocatemem(800 * 10**6, silent=True)
print('Written by an AI model, not read by a person.')
ok = True
T = pari('T'); t = pari('t'); x = pari('x')
# (a)
m, n = T**2 - 1, 2*T; S = m*m + n*n
f = (m*m + n*n*t**2)*2*(S*t**2 - 4*m*n*t + S)
a, b, c, d, e = [pari.polcoef(f, i, t) for i in (4, 3, 2, 1, 0)]
I = 12*a*e - 3*b*d + c*c
J = 72*a*c*e + 9*b*c*d - 27*a*d*d - 27*e*b*b - 2*c**3
cub = x**3 - 27*I*x - 27*J
fa = pari.factor(cub)
lin = [fa[0][i] for i in range(len(fa[0])) if pari.poldegree(fa[0][i], x) == 1]
print('(a) Jacobian of y^2 = F0 L over Q(T): Y^2 = X^3 - 27 I X - 27 J; number of roots in Q(T): %d' % len(lin))
A, B, C = m*m - n*n, 2*m*n, S
Emod = pari.ellinit([0, -(2*(C*C - A*B) + 2*(C*C + A*B)), 0, 4*(C*C - A*B)*(C*C + A*B), 0])
def same_curve(E1, E2):
    # isomorphic over Q(T): c4, c6 related by u^4, u^6 with u in Q(T)
    c41, c61, c42, c62 = E1[9], E1[10], E2[9], E2[10]
    if c41**3*c62**2 != c42**3*c61**2: return False
    u2 = (c61*c42)/(c41*c62)
    return bool(pari.issquare(u2))
found = same_curve(pari.ellinit([0, 0, 0, -27*I, -27*J]), Emod)
print('    Jacobian isomorphic over Q(T) to the E_mix model: %s' % found)
iso2 = False
for l in lin:
    r0 = -pari.polcoef(l, 0, x)/pari.polcoef(l, 1, x)
    # shift: X = x - r0: X (X^2 + a2 X + b2)
    g = pari.subst(cub, x, x + r0)
    a2 = pari.polcoef(g, 2, x); b2 = pari.polcoef(g, 1, x)
    E2 = pari.ellinit([0, -2*a2, 0, a2*a2 - 4*b2, 0])
    if same_curve(E2, Emod): iso2 = True
print('    a 2-isogenous curve of the Jacobian is isomorphic over Q(T) to the E_mix model: %s' % iso2)
if not (found or iso2):
    # try the three 2-isogenous curves of the model against the Jacobian
    e = [0*T, 2*(C*C - A*B), 2*(C*C + A*B)]
    EJ = pari.ellinit([0, 0, 0, -27*I, -27*J])
    for i in range(3):
        o = [e[j] - e[i] for j in range(3) if j != i]
        a2 = o[0] + o[1]; b2 = o[0]*o[1]         # y^2 = X (X - o0)(X - o1) -> X(X^2 - (o0+o1) X + o0 o1)
        E2 = pari.ellinit([0, 2*a2, 0, a2*a2 - 4*b2, 0])
        if same_curve(E2, EJ): iso2 = True
    print('    a 2-isogenous curve of the model is isomorphic over Q(T) to the Jacobian: %s' % iso2)

# (b)
def ratio(r, s, typ):
    if typ == 'sq': mm, nn = r*r - s*s, 2*r*s
    else: mm, nn = r*r + 2*r*s - s*s, abs(r*r - 2*r*s - s*s)
    g = gcd(mm, nn); mm //= g; nn //= g
    return max(mm, nn), min(mm, nn)
def model(name, r, s):
    if name in ('V', 'D', 'EaS', 'Mix'):
        m, n = ratio(r, s, 'sq'); S = m*m + n*n; k = isqrt(S)
    else:
        m, n = ratio(r, s, 'tw'); S = m*m + n*n; k = isqrt(S//2)
    if name == 'E-': m, n = n, m
    if name == 'V': return [2*S, 4*m*m*n*n, 0], (Fr(2*n*n), Fr(4*n*n*k)), 2*log(max(m, n))
    if name == 'W': return [S, m*m*n*n, 0], (Fr(-k*k), Fr(k*(m*m - n*n), 2)), 2*log(max(m, n))
    if name in ('E+', 'E-'):
        e = k**4*m*m; a = 2*n*n*(k**4 - 2*m*m*n*n); b = k**8*n**4
        return [e + a, e*a + b, e*b], (Fr(0), Fr(k**6*m*n*n)), 2*log(n*n*k**4)
    if name in ('EaS', 'EaT'):
        # y^2 = (m^2 + n^2 X)(n^2 + m^2 X) 2S (X + 1): multiply out to a monic cubic in Z = 2 S m^2 n^2 X
        c = 2*S*m*m*n*n
        e1, e2, e3 = -m*m*c//(n*n) if (m*m*c) % (n*n) == 0 else None, None, None
        X_ = pari('X')
        g = (m*m + n*n*X_)*(n*n + m*m*X_)*2*S*(X_ + 1)
        return pari.ellfromeqn(pari('y')**2 - pari.subst(g, X_, pari('x'))), None, None
    if name == 'Mix':
        A, B, C = m*m - n*n, 2*m*n, S
        return [-(2*(C*C - A*B) + 2*(C*C + A*B)), 4*(C*C - A*B)*(C*C + A*B), 0], None, None
    h = pari('h')
    q = 2*(n*n*x + m*m)*(x + 1)*(S*S*x**2 + (2*S*S - 16*m*m*n*n)*x + S*S)
    P = pari.subst(q, x, h - 1); c = [int(pari.polcoef(P, i, h)) for i in range(5)]
    A = c[1]; y1 = 4*k*(m*m - n*n)
    return [c[2], c[1]*c[3], c[1]**2*c[4]], (Fr(A, 2), Fr(A*y1, 4)), log(2*abs(A))
ws = {}
for name in ('V', 'W', 'E+', 'E-', 'D', 'EaS', 'EaT', 'Mix'):
    M = model(name, 90, 17)[0]
    E = pari.ellinit(M) if name in ('EaS', 'EaT') else pari.ellinit([0, M[0], 0, M[1], M[2]])
    ws[name] = int(pari.ellrootno(E))
print('(b) root numbers at (90,17):', ws, ' all +1: %s' % all(v == 1 for v in ws.values()))

# (c)
def lg(v): return float(pari.log(pari(abs(v))*pari('1.')))
def hnaive(q):
    return max(lg(pari.numerator(q)) if q != 0 else 0.0, lg(pari.denominator(q)))
worstB = {}; worstU = {}; viol = 0; ntest = 0
for name in ('V', 'W', 'E+', 'E-', 'D'):
    for (r, s) in ((2, 1), (5, 2), (7, 4), (25, 24), (56, 5), (113, 48)):
        (a2, a4, a6), Gp, rel = model(name, r, s)
        E = pari.ellinit([0, a2, 0, a4, a6])
        Dd = int(E.disc()); c4 = int(E[9]); b2 = 4*a2
        j = Fr(c4**3, Dd)
        twomu = lg(Dd)/6 + max(0.0, lg(j.numerator) - lg(j.denominator))/6 + (max(0.0, lg(b2) - log(12)) + log(2) if b2 else 0.0)
        Bb = max(lg(j.numerator), lg(j.denominator))/12 + twomu + 1.946; Uu = twomu + 2.14
        G = [pari(Gp[0].numerator)/Gp[0].denominator, pari(Gp[1].numerator)/Gp[1].denominator]
        tors = pari.elltors(E); tp = [pari('[0]')] + [g for g in tors[2]]
        hG = float(pari.ellheight(E, G))
        for jj in range(1, 13):
            P0 = pari.ellmul(E, G, jj)
            for Tt in tp:
                P = pari.elladd(E, P0, Tt)
                dlt = hnaive(P[0]) - jj*jj*hG       # h(X) - hhat
                ntest += 1
                if dlt > Bb + 1e-9 or -dlt > Uu + 1e-9: viol += 1
                worstB[name] = max(worstB.get(name, -1e9), dlt/Bb); worstU[name] = max(worstU.get(name, -1e9), -dlt/Uu)
print('(c) %d points tested; violations of -U <= h(X) - hhat <= B: %d; largest (h - hhat)/B per route: %s; largest (hhat - h)/U: %s' % (
    ntest, viol, {k_: round(v, 3) for k_, v in worstB.items()}, {k_: round(v, 3) for k_, v in worstU.items()}))
ok = ok and viol == 0

# (d)
tv = {}; tw = {}
for r in range(2, 61):
    for s in range(1, r):
        if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        for name, dct in (('V', tv), ('W', tw)):
            (a2, a4, a6), Gp, rel = model(name, r, s)
            ts = tuple(int(v) for v in pari.elltors(pari.ellinit([0, a2, 0, a4, a6]))[1])
            dct[ts] = dct.get(ts, 0) + 1
print('(d) torsion of V over the pairs with r <= 60: %s; of W: %s' % (tv, tw))
print('# matches' if ok else '# DIFFERS')
