"""Written by an AI model, not read by a person.

G2_heights.py: the checks behind statements G2-4 ... G2-9 of M2U_FAMILIES.md.  Run from the repository root:

    python3 -I experiments/research-pairing/round17_m2u_families/G2_heights.py

A  (sympy, exact) the multiples 2G, 4G (square type) and 2Gd, 4Gd (twice-square type) on the twisted Frey model
   y^2 = x (x + D m^2)(x - D n^2)  (D = 2 d, resp. d;  m^2 - n^2 = d w^2):  x(2G) = k^4/(4 w^2),
   x(4G) = (k^8 + 64 D0^2 m^2 n^2)^2 / (4 w k^2 (3m^2 - n^2)(m^2 - 3n^2))^2,  x(2Gd) = (m^4 - m^2n^2 + n^4)^2/(2mnw)^2,
   x(4Gd) = N4^2/(...)^2; and resultants showing numerators and denominators coprime (up to the stated primes).
B  (floating point: ellheight called from Python runs at 64 bits, about 19 digits; the sigma-function formula and
   alpha, alpha' are GP closures at 50 digits; all converted to doubles) the structure of the height, per curve, r <= RB:
     square type        hhat(G)  = 2 lam_inf(G)  + log|m^2-n^2| - (1/3) log(|m| n k) + (2/3) log 2
     twice-square type  hhat(Gd) = 2 lam_inf(Gd) + log|m^2-n^2| - (1/3) log|m n| + (2/3) log k + log 2
   (lam_inf = Neron's archimedean local height normalised independently of the model, by the sigma function), and
   the two one-variable functions alpha(mu), alpha'(mu) on a grid, with  hhat(G) = log k + alpha(max(mu, 1-mu)),
   mu = m^2/k^2;  hhat(Gd) = 2 log k + alpha'(mu), mu = m^2/(2k^2).
C  the proved inequalities, tested on every curve with r <= RC:  B + U + 2 log c <= 37 log k + 7.896 (sq),
   <= 37 log k + 20.72 (tw);  hhat(G) >= log k - (2.640 + log(j)/4)/16 >= (31/32) log k - 0.295;  hhat(Gd) >= 2 log k - (2.640 + log(j)/4)/16 >= (31/16) log k - 0.295;  and K itself
   (K < 48, resp. < 24) at every pair with r <= RC: the direct computation below the explicit H0.  Also the upper
   bounds of G2-9':  16 hhat(G) <= 18 log k + log|d| + 9.89,  16 hhat(Gd) <= 34 log k + log|d| + 17.31  (d the
   squarefree part of m^2 - n^2), and the two elementary facts used for them (sympy).  64-bit PARI values, doubles.
D  2-saturation of R on the twice-square type: the four descent classes and the ranks of the auxiliary curves.
E  the division curves D_3, D_5: irreducibility by specialisation (the degree-p^2 polynomial x(pP) = x(G) at one
   ratio is irreducible over Q), both types.
E2 the mod-p Galois image at (r, s) = (3, 2) contains SL_2(F_p) for p = 3, 5, 7, 11, 13 (two Frobenius elements).
F  torsion: no rational point of order 3 (the curve Y^2 = X(X-1)(X-4) of rank 0), and PARI's elltors for r <= RC.
G  the bad fibres of the two elliptic surfaces over Q(T) and the genus of the division curves D_p.
Needs cypari2 and sympy.  Deterministic.  About 4 minutes.
"""
import sys
from math import log, gcd
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import G2_lib as L  # noqa: E402
import sympy as sp  # noqa: E402
pari = L.pari
pari.default('realprecision', 50)
ok = True
RB, RC = 60, 150


def say(s):
    print(s, flush=True)


say('Written by an AI model, not read by a person.')
# ------------------------------------------------------------------------------------------------ A
m, n, w = sp.symbols('m n w', positive=True)
D0 = m ** 2 - n ** 2
k2 = m ** 2 + n ** 2                       # square type: k^2;  twice-square type: 2 k^2


def dbl(x, e):
    """x(2P) on y^2 = (x-e1)(x-e2)(x-e3) from x(P)."""
    f = (x - e[0]) * (x - e[1]) * (x - e[2])
    return sp.cancel(((x - e[0]) ** 2 - (e[0] - e[1]) * (e[0] - e[2])) ** 2 / (4 * f) + e[0])


# square type: D = 2 d = 2 D0 / w^2, roots 0, -D m^2, D n^2, x_G = 4 m^2 n^2 / w^2
Dq = 2 * D0 / w ** 2
e = (0, -Dq * m ** 2, Dq * n ** 2)
xG = 4 * m ** 2 * n ** 2 / w ** 2
chk = [sp.simplify(xG - e[1] - 2 * k2 * m ** 2 / w ** 2) == 0, sp.simplify(xG - e[2] - 2 * k2 * n ** 2 / w ** 2) == 0]
x2 = dbl(xG, e)
chk.append(sp.simplify(x2 - k2 ** 2 / (4 * w ** 2)) == 0)
x4 = dbl(x2, e)
N4 = k2 ** 4 + 64 * D0 ** 2 * m ** 2 * n ** 2
chk.append(sp.simplify(x4 - N4 ** 2 / (4 * w * k2 * (3 * m ** 2 - n ** 2) * (m ** 2 - 3 * n ** 2)) ** 2) == 0)
chk.append(sp.expand(k2 ** 2 + 8 * D0 * m ** 2 - (3 * m ** 2 - n ** 2) ** 2) == 0)
chk.append(sp.expand(k2 ** 2 - 8 * D0 * n ** 2 - (m ** 2 - 3 * n ** 2) ** 2) == 0)
res = [sp.factor(sp.resultant(sp.expand(N4), g, m)) for g in (sp.expand(k2), 3 * m ** 2 - n ** 2, m ** 2 - 3 * n ** 2, D0)]
say('A sq: identities %s; x(2G) = k^4/(4w^2); x(4G) = (k^8 + 64 D0^2 m^2 n^2)^2/(4 w k^2 (3m^2-n^2)(m^2-3n^2))^2' % all(chk))
say('A sq: resultants in m of N4 = k^8 + 64 D0^2 m^2 n^2 with k^2, 3m^2-n^2, m^2-3n^2, m^2-n^2: %s' % res)
ok = ok and all(chk)
# twice-square type: D = d = D0 / w^2, x_Gd = m^2 n^2 / w^2
Dt = D0 / w ** 2
e = (0, -Dt * m ** 2, Dt * n ** 2)
xGd = m ** 2 * n ** 2 / w ** 2
chk = [sp.simplify(xGd - e[1] - m ** 4 / w ** 2) == 0, sp.simplify(xGd - e[2] - n ** 4 / w ** 2) == 0]
x2 = dbl(xGd, e)
q = m ** 4 - m ** 2 * n ** 2 + n ** 4
chk.append(sp.simplify(x2 - q ** 2 / (2 * m * n * w) ** 2) == 0)
x4 = sp.factor(dbl(x2, e))
num4, den4 = sp.fraction(sp.together(x4))
num4, den4 = sp.factor(num4), sp.factor(den4)
say('A tw: identities %s; x(2Gd) = (m^4 - m^2 n^2 + n^4)^2/(2 m n w)^2' % all(chk))
say('A tw: x(4Gd) = %s / %s' % (num4, den4))
ok = ok and all(chk)
# coprimality of numerator and denominator of x(4Gd) as forms in (m, n): resultants of the irreducible factors
nf = [f for f, _ in sp.factor_list(num4)[1] if f.has(m)]
df = [f for f, _ in sp.factor_list(den4)[1] if f.has(m) and f != w]
rr = []
for a in nf:
    for b in df:
        if sp.degree(b, m) > 0 and sp.degree(a, m) > 0:
            rr.append(sp.factor(sp.resultant(a, b, m)))
say('A tw: degrees in (m,n) of the numerator factors %s, denominator factors %s; resultants: %s' % (
    [sp.Poly(f, m, n).total_degree() for f in nf], [str(f) for f in df], rr))
# N16 = (2k^2)^8 P(mu) with m^2 = 2 k^2 mu, n^2 = 2 k^2 (1 - mu):  P(mu) - 1/256 = (2 mu - 1)^2 * (sextic without real root)/256
mu_ = sp.symbols('mu')
P16 = sp.expand(mu_ ** 8 - 4 * mu_ ** 7 * (1 - mu_) + 10 * mu_ ** 6 * (1 - mu_) ** 2 - 13 * mu_ ** 4 * (1 - mu_) ** 4 + 10 * mu_ ** 2 * (1 - mu_) ** 6 - 4 * mu_ * (1 - mu_) ** 7 + (1 - mu_) ** 8)
fac = sp.factor(P16 - sp.Rational(1, 256))
rts = sp.Poly(P16 - sp.Rational(1, 256), mu_).real_roots()
say('A tw: P(mu) - 1/256 = %s; its real roots: %s (so N16 >= k^16)' % (fac, rts))
ok = ok and set(rts) == {sp.Rational(1, 2)}

# ------------------------------------------------------------------------------------------------ B
lam_inf = pari('(E,P)->my(z=ellpointtoz(E,P),o=E.omega,et=E.eta);-log(abs(ellsigma(E,z)))+real(z^2*et[1]/o[1])/2-log(abs(E.disc))/12')
worst = {'sq': 0.0, 'tw': 0.0}
cnt = {'sq': 0, 'tw': 0}
rngB = {'sq': [9, -9], 'tw': [9, -9]}
for (r, s) in L.pairs(RB):
    for typ in ('sq', 'tw'):
        E, P, info = L.curve(r, s, typ)
        mm, nn, kk = abs(info['m']), abs(info['n']), info['k']
        if typ == 'tw':
            P = pari.ellmul(E, P, 2)
        h = float(pari.ellheight(E, P))
        li = 2 * float(lam_inf(E, P))
        if typ == 'sq':
            pred = li + log(abs(mm * mm - nn * nn)) - (log(mm) + log(nn) + log(kk)) / 3 + 2 * log(2) / 3
            al = h - log(kk)
        else:
            pred = li + log(abs(mm * mm - nn * nn)) - (log(mm) + log(nn)) / 3 + 2 * log(kk) / 3 + log(2)
            al = h - 2 * log(kk)
        worst[typ] = max(worst[typ], abs(h - pred))
        rngB[typ] = [min(rngB[typ][0], al), max(rngB[typ][1], al)]
        cnt[typ] += 1
for typ in ('sq', 'tw'):
    say('B %s: structure formula on %d curves (r <= %d): largest |hhat - formula| = %.2e; hhat - %s log k in [%.5f, %.5f]' % (
        typ, cnt[typ], RB, worst[typ], '' if typ == 'sq' else '2', rngB[typ][0], rngB[typ][1]))
    ok = ok and worst[typ] < 1e-9
falpha = pari('''(mu,c)->my(nu=1-mu,E=ellinit([0,mu-nu,0,-mu*nu,0]),x=c*mu*nu/(mu-nu),y=sqrt(x*(x+mu)*(x-nu)),z=ellpointtoz(E,[x,y]),o=E.omega,et=E.eta,l);
 l=-log(abs(ellsigma(E,z)))+real(z^2*et[1]/o[1])/2-log(abs(E.disc))/12;2*l+log(2*mu-1)-log(mu*nu)/6''')
for c, add, name, lim in ((2, 2 * log(2) / 3, 'alpha', 0.2312), (1, 5 * log(2) / 3, "alpha'", log(2) + 1e-9)):
    vals = []
    NG = 2000
    for i in range(1, NG):
        mu = pari(NG + i) / (2 * NG)
        vals.append((float(mu), float(falpha(mu, c)) + add))
    ends = []
    for ex in (4, 8, 12, 20, 30):
        for mu in (pari('1/2') + pari(10) ** (-ex), 1 - pari(10) ** (-ex)):
            ends.append((ex, float(falpha(mu, c)) + add))
    lo = min(v for _, v in vals + ends)
    hi = max(v for _, v in vals + ends)
    amax = max(vals, key=lambda t: t[1])
    say('B %s(mu) on %d grid points of (1/2, 1) and at 1/2 + 10^-j, 1 - 10^-j (j = 4, 8, 12, 20, 30): min %.3e, max %.6f (at mu = %.4f); end values %s' % (
        name, NG - 1, lo, hi, amax[0], ['%.2e' % v for _, v in ends]))
    ok = ok and lo > -1e-12 and hi < lim
# pointwise: hhat(G) - log k = alpha(max(mu, 1 - mu)), hhat(Gd) - 2 log k = alpha'(mu), at the pairs r <= 25
wp = 0.0; npw = 0
for (r, s) in L.pairs(25):
    for typ in ('sq', 'tw'):
        E, P, info = L.curve(r, s, typ)
        mm, nn, kk = abs(info['m']), abs(info['n']), info['k']
        if typ == 'tw':
            P = pari.ellmul(E, P, 2)
            mu = pari(mm * mm) / (2 * kk * kk)
            val = float(falpha(mu, 1)) + 5 * log(2) / 3
            lhs = float(pari.ellheight(E, P)) - 2 * log(kk)
        else:
            mu = pari(max(mm, nn) ** 2) / (kk * kk)
            val = float(falpha(mu, 2)) + 2 * log(2) / 3
            lhs = float(pari.ellheight(E, P)) - log(kk)
        wp = max(wp, abs(lhs - val)); npw += 1
say('B pointwise: hhat - log k = alpha(mu*) (sq), hhat - 2 log k = alpha\'(mu) (tw) on %d curves (r <= 25): largest difference %.2e' % (npw, wp))
ok = ok and wp < 1e-9
sys.stdout.flush()

# ------------------------------------------------------------------------------------------------ C


def Bd_float(r, s, typ):
    """B + U + 2 log c with the formula of exact_last_pair.height_bounds (as in M2c_uniform.py), floating point."""
    E, P, info = L.curve(r, s, typ)
    c = info['c']
    D = int(E.disc()); c4 = int(E[9]); b2 = int(E[5])
    g = gcd(c4 ** 3, D)
    jn, jd = abs(c4 ** 3) // g, abs(D) // g
    lg = lambda x: float(pari.log(pari(x) * pari('1.')))
    common = lg(abs(D)) / 6 + max(0.0, lg(jn) - lg(jd)) / 6 + max(0.0, lg(abs(b2)) - log(12)) + log(2)
    return E, P, info, 2 * common + lg(max(jn, jd)) / 12 + 1.946 + 2.14 + 2 * lg(c)


b1, b2_ = Bd_float(56, 5, 'sq')[3], Bd_float(56, 5, 'tw')[3]
say('C check of B + U + 2 log c against ea_dm.py as quoted in M2c_uniform_data.txt: %.3f at (3111,560) (301.160), %.3f at (3671,2551) (315.601)' % (b1, b2_))
ok = ok and abs(b1 - 301.160) < 0.01 and abs(b2_ - 315.601) < 0.01
# G2-9': (sq) N^2 + |rho| Den <= k^16 f(t), f(t) = (1 + 64 (1-4t) t)^2 + 16 (1-4t)(3-16t)^2 <= 145 on [0, 1/4] (t = mu nu);
# (tw) |P(mu)| <= 1 because its coefficients are bounded termwise by those of (mu + nu)^8
tt = sp.symbols('tt')
f9 = sp.expand((1 + 64 * (1 - 4 * tt) * tt) ** 2 + 16 * (1 - 4 * tt) * (3 - 16 * tt) ** 2)
g9 = sp.expand(145 - f9)
rts9 = [rr for rr in sp.Poly(sp.cancel(g9 / tt), tt).real_roots() if 0 <= rr <= sp.Rational(1, 4)]
ok9 = g9.subs(tt, 0) == 0 and not rts9 and g9.subs(tt, sp.Rational(1, 8)) > 0
coef = [1, 4, 10, 0, 13, 0, 10, 4, 1]
ok9b = all(c <= sp.binomial(8, i) for i, c in enumerate(coef))
say('C G2-9 prime: 145 - f(t) = t * (a cubic without root in [0, 1/4], positive at 1/8): %s; |coefficients of P| <= binomial(8, i): %s' % (ok9, ok9b))
ok = ok and ok9 and ok9b
st = {t: dict(n=0, vB=0, vh=0, vK=0, Kmax=0.0, Kmin=1e9, Kbig=[], slackB=1e9, slackh=1e9, vU=0, slackU=1e9) for t in ('sq', 'tw')}
CB = {'sq': 7.896, 'tw': 20.72}
THR = {'sq': 48.0, 'tw': 24.0}
for (r, s) in L.pairs(RC):
    for typ in ('sq', 'tw'):
        E, P, info, Bd = Bd_float(r, s, typ)
        kk = info['k']
        if typ == 'tw':
            P = pari.ellmul(E, P, 2)
        h = float(pari.ellheight(E, P))
        a = st[typ]
        a['n'] += 1
        sB = 37 * log(kk) + CB[typ] - Bd
        a['slackB'] = min(a['slackB'], sB); a['vB'] += sB < 0
        lj4 = float(pari.log(pari.abs(E[12]) * pari('1.'))) / 4
        low1 = (1 if typ == 'sq' else 2) * log(kk) - (log(2) + 1.946 + lj4) / 16
        low = 31 * log(kk) / 32 - 0.295 if typ == 'sq' else 31 * log(kk) / 16 - 0.295
        a['slackh'] = min(a['slackh'], h - low1, h - low); a['vh'] += h < low or h < low1 or low1 < low
        thr_ok = 37 * log(kk) + CB[typ] < THR[typ] * low
        a.setdefault('unproved', [])
        if not thr_ok:
            a['unproved'].append((r, s, kk, round(Bd / h, 2)))
        dd = abs(int(pari.core(abs(info['m'] ** 2 - info['n'] ** 2))))
        up = (18 * log(kk) + log(dd) + 9.89) if typ == 'sq' else (34 * log(kk) + log(dd) + 17.31)
        a['slackU'] = min(a['slackU'], up - 16 * h); a['vU'] += 16 * h > up
        K = Bd / h
        a['Kmax'] = max(a['Kmax'], K); a['Kmin'] = min(a['Kmin'], K)
        if K >= THR[typ]:
            a['vK'] += 1; a['Kbig'].append((r, s, round(K, 2)))
for typ in ('sq', 'tw'):
    a = st[typ]
    say('C %s: %d curves (all pairs r <= %d): B+U+2log c <= 37 log k + %.3f violated at %d (least slack %.3f); the proved lower bound for hhat violated at %d (least slack %.3f); K in [%.2f, %.2f]; K >= %g at %d %s' % (
        typ, a['n'], RC, CB[typ], a['vB'], a['slackB'], a['vh'], a['slackh'], a['Kmin'], a['Kmax'], THR[typ], a['vK'], a['Kbig'][:6]))
    say('    pairs where the PROVED bounds do not give K < %g (so K is computed directly): %s' % (THR[typ], a['unproved']))
    say('    the upper bound of G2-9 prime for 16 hhat violated at %d (least slack %.3f)' % (a['vU'], a['slackU']))
    ok = ok and a['vB'] == 0 and a['vh'] == 0 and a['vK'] == 0 and a['vU'] == 0
sys.stdout.flush()

# ------------------------------------------------------------------------------------------------ D
# class of R: (mn, mA, nA), A = r^2 - s^2; classes of E[2]: (1,1,1), (-1, D, -D), (-D, 2, -2D), (D, 2D, 2), D ~ 2 r s A.
# necessary conditions (one coordinate each):  T = O or T1: m n = +-square  (y^2 = +-(x^4 - 6x^2 + 1));
# T2: 2 m A = square (y^2 = 2 (x^2+2x-1)(x^2-1)) and -r s n = square (y^2 = -x (x^2-2x-1));
# T3: 2 n A = square (y^2 = 2 (x^2-2x-1)(x^2-1)) and r s m = square (y^2 = x (x^2+2x-1)).
cub = {'T=O,T1: Jacobian of y^2 = x^4-6x^2+1, Y^2 = X(X+4)(X+8)': [0, 12, 0, 32, 0],
       'T1: Jacobian of y^2 = -(x^4-6x^2+1), Y^2 = X(X-4)(X-8)': [0, -12, 0, 32, 0],
       'T2: y^2 = -x(x^2-2x-1)': [0, 2, 0, 1, 0],          # (-x) -> X: Y^2 = X^3 + 2X^2 + X ... see below
       'T3: y^2 = x(x^2+2x-1)': [0, 2, 0, -1, 0]}
# T2 exactly: y^2 = -x^3 + 2x^2 + x; with X = -x: y^2 = X^3 + 2X^2 - X.  (same curve as T3)
cub['T2: y^2 = -x(x^2-2x-1)'] = [0, 2, 0, -1, 0]
for name, ai in cub.items():
    E = pari.ellinit(ai)
    rk = pari.ellrank(E)
    tors = pari.elltors(E)
    say('D %s: conductor %s, rank bounds [%s, %s], torsion order %s' % (name, pari.ellglobalred(E)[0], rk[0], rk[1], tors[0]))
# the quartics y^2 = +-(x^4 - 6x^2 + 1) map to Y^2 = X(+-(X^2 - 6X + 1)) by (x, y) -> (x^2, x y); the second is
# W(W^2 + 6W + 1) with W = -X.  Rank 0, so every rational point is torsion: list X and keep the squares x^2 = X.
for name, ai, sgn in (('y^2 = x^4 - 6x^2 + 1 -> Y^2 = X(X^2 - 6X + 1)', [0, -6, 0, 1, 0], 1), ('y^2 = -(x^4 - 6x^2 + 1) -> Y^2 = W(W^2 + 6W + 1), W = -x^2', [0, 6, 0, 1, 0], -1)):
    E = pari.ellinit(ai)
    rk = pari.ellrank(E); T = pari.elltors(E)
    xs = set()
    gens = list(T[2])
    import itertools as _it
    for mult in _it.product(*[range(int(o)) for o in T[1]]):
        Q = pari('[0]')
        for a_, g_ in zip(mult, gens):
            Q = pari.elladd(E, Q, pari.ellmul(E, g_, a_))
        if len(Q) == 2:
            xs.add(str(Q[0] * sgn))
    sq_x = sorted(x0 for x0 in xs if pari.issquare(pari(x0)))
    say('D %s: rank bounds [%s, %s], torsion %s, X = x^2 at the torsion points: %s; those that are rational squares: %s' % (name, rk[0], rk[1], T[1], sorted(xs), sq_x))
    ok = ok and int(rk[1]) == 0 and set(sq_x) <= {'0', '1'}
# all rational points of y^2 = x(x^2+2x-1) when the rank is 0: the torsion points
E = pari.ellinit([0, 2, 0, -1, 0])
T = pari.elltors(E)
pts = set()
gen = list(T[2])
if len(gen) == 1:
    for i in range(int(T[0])):
        Q = pari.ellmul(E, gen[0], i)
        pts.add(str(Q))
say('D torsion points of y^2 = x^3 + 2x^2 - x: %s' % sorted(pts))
cR = 0; bad = 0
for (r, s) in L.pairs(RC):
    E, P, info = L.curve(r, s, 'tw')
    cR += 1
    bad += not L.two_saturated(E, P, info)
say('D R not in 2E(Q) + E[2] (exact 2-descent classes): %d of %d twice-square ratios with r <= %d' % (cR - bad, cR, RC))
ok = ok and bad == 0
sys.stdout.flush()

# ------------------------------------------------------------------------------------------------ E
x = pari('x')
for typ, (r, s) in (('sq', (3, 2)), ('sq', (7, 4)), ('tw', (3, 2)), ('tw', (7, 4))):
    E, P, info = L.curve(r, s, typ)
    out = []
    for p in (3, 5):
        f = pari.elldivpol(E, p)          # psi_p
        # x(pP) = x - psi_{p-1} psi_{p+1} / psi_p^2 ; the equation x(pP) = x0
        mulx = pari('(E,p)->my(v=ellxn(E,p));v[1]/v[2]')(E, p)
        eq = pari.numerator(mulx - P[0])
        fa = pari.factor(eq)
        degs = sorted(int(pari.poldegree(fa[0][i])) for i in range(len(fa[0])))
        out.append('p = %d: degree %d, factor degrees over Q %s' % (p, int(pari.poldegree(eq)), degs))
        ok = ok and degs == [p * p]
    say('E %s (r, s) = (%d, %d): x(pP) = x(section): %s' % (typ, r, s, '; '.join(out)))
# E2: the mod-p image at the specialisation (r, s) = (3, 2) contains SL_2(F_p): a subgroup of GL_2(F_p) of order
# divisible by p that is not contained in a Borel subgroup contains SL_2(F_p) (Serre 1972, Prop. 15).
#   order divisible by p:  a good prime q = 1 mod p with p || #E(F_q): Frobenius has the double eigenvalue 1 and
#                          E(F_q)[p] is cyclic, so Frobenius is a non-trivial unipotent element;
#   not in a Borel:        a good prime q with a_q^2 - 4q a non-residue mod p (irreducible characteristic polynomial).
for typ in ('sq', 'tw'):
    E, P, info = L.curve(3, 2, typ)
    Em, Pm, v_ = L.minimal(E, P)
    D = int(Em.disc())
    out = []
    for p in (3, 5, 7, 11, 13):
        q1 = q2 = None
        q = 3
        while (q1 is None or q2 is None) and q < 200000:
            q = int(pari.nextprime(q + 1))
            if D % q == 0 or q == p:
                continue
            aq = int(pari.ellap(Em, q))
            Nq = q + 1 - aq
            if q1 is None and q % p == 1 and Nq % p == 0 and Nq % (p * p) != 0:
                q1 = q
            if q2 is None and int(pari.kronecker((aq * aq - 4 * q) % p, p)) == -1:
                q2 = q
        out.append('p = %d: q = %s (unipotent Frobenius), q = %s (irreducible)' % (p, q1, q2))
        ok = ok and q1 is not None and q2 is not None
    say('E2 %s (r, s) = (3, 2): mod-p image contains SL_2(F_p): %s' % (typ, '; '.join(out)))

# ------------------------------------------------------------------------------------------------ F
# torsion: y^2 = x(x+M)(x+N) has a rational point of order 3 iff {M, N} = {c^2 t(t+2), c^2 (2t+1)/t^2} (derived in
# M2U_FAMILIES.md, G2-3).  sympy check of the "if" direction and of the flex identity:
t_, c_, X_ = sp.symbols('t c X')
M_, N_ = c_ ** 2 * t_ * (t_ + 2), c_ ** 2 * (2 * t_ + 1) / t_ ** 2
lam_ = c_ * (t_ + 1 + 1 / t_)
flex = sp.simplify(X_ * (X_ + M_) * (X_ + N_) - (lam_ * X_ + c_ ** 3) ** 2 - (X_ - c_ ** 2) ** 3)
say('F flex identity x(x+M)(x+N) - (lambda x + c^3)^2 = (x - c^2)^3 for M = c^2 t(t+2), N = c^2(2t+1)/t^2: %s' % (flex == 0))
ok = ok and flex == 0
# here M/N = -m^2/n^2 (the root e1 at 0), so -t(t+2)(2t+1) must be a rational square: Y^2 = X(X-1)(X-4), X = -2t
E = pari.ellinit([0, -5, 0, 4, 0])
rk = pari.ellrank(E); T = pari.elltors(E)
pts = []
for i in range(int(T[1][0])):
    for j2 in range(int(T[1][1]) if len(T[1]) > 1 else 1):
        Q = pari.elladd(E, pari.ellmul(E, T[2][0], i), pari.ellmul(E, T[2][1], j2) if len(T[2]) > 1 else pari('[0]'))
        pts.append(Q)
xs = sorted({str(Q[0]) for Q in pts if len(Q) == 2})
say('F Y^2 = X(X-1)(X-4): conductor %s, rank bounds [%s, %s], torsion %s; X of the torsion points: %s; t = -X/2: %s' % (
    pari.ellglobalred(E)[0], rk[0], rk[1], T[1], xs, [str(-pari(x) / 2) for x in xs]))
# for each t: -m^2/n^2 = t^3 (t+2)/(2t+1) or its inverse
for x0 in xs:
    tv = -pari(x0) / 2
    if tv == 0 or 2 * tv + 1 == 0 or tv + 2 == 0:
        say('F   t = %s: degenerate (M N (M - N) = 0)' % tv)
    else:
        q = tv ** 3 * (tv + 2) / (2 * tv + 1)
        say('F   t = %s: M/N = %s, so m^2/n^2 = %s or its inverse: |m| = |n| iff the value is 1' % (tv, q, -q))
cT = 0; badT = 0
for (r, s) in L.pairs(RC):
    for typ in ('sq', 'tw'):
        E, P, info = L.curve(r, s, typ)
        cT += 1
        badT += int(pari.elltors(E)[0]) != 4
say('F PARI elltors = Z/2 x Z/2 at %d of %d curves (r <= %d)' % (cT - badT, cT, RC))
ok = ok and badT == 0 and int(rk[1]) == 0
# ------------------------------------------------------------------------------------------------ G
# the fibres of the two surfaces over Q(T): Kodaira types from (v(c4), v(c6), v(Delta)) on a minimal model at each
# place of P^1; Euler number; genus of the division curve D_p (p odd) by Riemann-Hurwitz: 3 (p-1)^2.
Tv = pari('T')
for typ in ('sq', 'tw'):
    if typ == 'sq':
        mT, nT = Tv ** 2 - 1, 2 * Tv
    else:
        mT, nT = Tv ** 2 + 2 * Tv - 1, Tv ** 2 - 2 * Tv - 1
    S_ = mT * mT + nT * nT; cc = 2 * S_ * mT * mT * nT * nT
    e_ = [-cc, -2 * S_ * mT ** 4, -2 * S_ * nT ** 4]
    E = pari.ellinit([0, -(e_[0] + e_[1] + e_[2]), 0, e_[0] * e_[1] + e_[0] * e_[2] + e_[1] * e_[2], -e_[0] * e_[1] * e_[2]])
    c4, c6, D = E[9], E[10], E[11]
    fibres = []
    eul = 0
    places = [(g, int(pari.poldegree(g))) for g in pari.factor(D)[0] if pari.poldegree(g) > 0]
    for g, dg in places:
        v4, v6, vD = int(pari.valuation(c4, g)), int(pari.valuation(c6, g)), int(pari.valuation(D, g))
        j_ = min(v4 // 4, v6 // 6, vD // 12)
        v4, v6, vD = v4 - 4 * j_, v6 - 6 * j_, vD - 12 * j_
        if v4 == 0:
            kt, eu = 'I_%d' % vD, vD
        elif v4 >= 2 and v6 >= 3 and vD == 6:
            kt, eu = 'I_0^*', 6
        elif v4 == 2 and v6 == 3 and vD > 6:
            kt, eu = 'I_%d^*' % (vD - 6), vD
        else:
            kt, eu = '(v4,v6,vD)=(%d,%d,%d)' % (v4, v6, vD), vD
        fibres.append('%s over a place of degree %d' % (kt, dg)); eul += eu * dg
    # the place at infinity: degrees
    d4, d6, dD = int(pari.poldegree(c4)), int(pari.poldegree(c6)), int(pari.poldegree(D))
    Nn = max(-(-d4 // 4), -(-d6 // 6))
    j_ = 0
    for g, dg in places:
        j_ += dg * min(int(pari.valuation(c4, g)) // 4, int(pari.valuation(c6, g)) // 6, int(pari.valuation(D, g)) // 12)
    chi = max(-(-(d4 - 4 * j_) // 4), -(-(d6 - 6 * j_) // 6))
    vinf = 12 * chi - (dD - 12 * j_)
    v4inf = 4 * chi - (d4 - 4 * j_)
    fibres.append('at infinity: v(c4) = %d, v(Delta) = %d' % (v4inf, vinf)); eul += vinf
    say('G %s: chi = %d; fibres: %s; Euler number %d (must be 12 chi = %d)' % (typ, chi, '; '.join(fibres), eul, 12 * chi))
    ok = ok and eul == 12 * chi
say('G genus of D_p for p odd, with 6 fibres I_4 and 4 fibres I_0^*: 2g - 2 = -2p^2 + 6(p-1)^2 + 4(p^2-1)/2, g = 3(p-1)^2: p = 3: %d, p = 5: %d, p = 7: %d' % (12, 48, 108))
say('# matches' if ok else '# DIFFERS')
