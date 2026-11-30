"""Written by an AI model (z41), not read by a person.

Independent re-implementation (review z41) of the objects of round 12 `seven_cyclotomic/`:
the first-step binomials and their irreducible factors over Q(i) (PARI nffactor, not sympy), the real forms F(a, b),
the relation polynomial built directly from the file's three lines and signs (no normal form), and the pinch
elimination of 7C-P, eliminating TAU first (the author's code eliminates rho first).

Conventions (round 10/12): line (m, n), |m| <= k, |n| <= l; deviation
    x(m, n) = N(pi)^(2(k-|m|)) N(sigma)^(2(l-|n|)) Im(pi^(4m) sigma^(4n)),  pi^(4m) := conj(pi)^(4|m|) for m < 0.
Relation: sum eps_x x(line_x) = 0.
"""
import cypari2
from fractions import Fraction as Fr
from math import gcd, isqrt
pari = cypari2.Pari()
pari.allocatemem(3 * 10**9, silent=True)
P = pari
X, Y_, T, R, A, B, W = (P(v) for v in ('x', 'yy', 't', 'r', 'a', 'b', 'w'))
NF = P('nfinit(w^2+1)')        # w = i; created after x, t, r, a, b so it has lower priority

# ---------------------------------------------------------------- Gaussian arithmetic on pairs (re, im)
def gmul(u, v): return (u[0]*v[0] - u[1]*v[1], u[0]*v[1] + u[1]*v[0])
def gpow(u, n):
    r = (P(1), P(0))
    for _ in range(n): r = gmul(r, u)
    return r
def gconj(u): return (u[0], -u[1])

# ---------------------------------------------------------------- the first step at a prime
def step_data(k, l, lines, eps, at):
    """For the prime `at` ('q' or 'p'): the two lines full there, the binomial X^N - s Y^N whose value at (pi, pibar)
    (at = 'q') or (sigma, sigmabar) (at = 'p') is divisible by q^(2h) resp. p^(2j), and h resp. j.
    Derived directly from the definition (z41): for at = 'q', a line (m, l) has G^2 part pi^(2(k+m)) pibar^(2(k-m))
    sigma^(4l); a line (m, -l) is conjugated to (-m, l) with its sign changed."""
    if at == 'q':
        full = [(x, e) for x, e in zip(lines, eps) if abs(x[1]) == l]
        other = [x for x in lines if abs(x[1]) != l]
        if len(full) != 2 or len(other) != 1: return None
        norm = [((x[0], e) if x[1] == l else (-x[0], -e)) for x, e in full]
        third = other[0]; h = l - abs(third[1])
    else:
        full = [(x, e) for x, e in zip(lines, eps) if abs(x[0]) == k]
        other = [x for x in lines if abs(x[0]) != k]
        if len(full) != 2 or len(other) != 1: return None
        norm = [((x[1], e) if x[0] == k else (-x[1], -e)) for x, e in full]
        third = other[0]; h = k - abs(third[0])
    (m1, e1), (m2, e2) = sorted(norm, reverse=True)
    assert m1 > m2
    N = 2*(m1 - m2); s = -e1*e2            # e1 X^N + e2 Y^N = e1 (X^N - s Y^N)
    return N, s, h

_FAC = {}
def factors(N, s):
    """irreducible factors over Q(i) of X^N - s Y^N: list of (degree, Lsum, F) where F is the primitive integral
    real form in (a, b) with  Psi(a+bi, a-bi) = unit * (1+i)^e * cont * F(a, b),  cont a power of 2 (asserted),
    and Lsum = sum of |coefficients of Psi| (an integer, asserted), so |F(a,b)| <= Lsum * N(pi)^(deg/2) / cont."""
    if (N, s) in _FAC: return _FAC[(N, s)]
    fl = P.nffactor(NF, X**N - s)
    out = []
    for i in range(len(fl[0])):
        g = fl[0][i]; assert int(fl[1][i]) == 1
        g = P.lift(g)                      # polynomial in x with coefficients polynomials in w (w = i)
        d = int(P.poldegree(g, X))
        Lsum = 0
        val_re, val_im = P(0), P(0)
        PI = (A, B); PB = (A, -B)
        for jj in range(d + 1):
            c = P.polcoef(g, jj, X)       # c0 + c1 w
            c0 = P.polcoef(c, 0, W); c1 = P.polcoef(c, 1, W)
            n2 = int(c0)**2 + int(c1)**2; rt = isqrt(n2); assert rt*rt == n2; Lsum += rt
            term = gmul(gpow(PI, jj), gpow(PB, d - jj))
            val_re += c0*term[0] - c1*term[1]; val_im += c0*term[1] + c1*term[0]
        # value = val_re + i val_im; find its type
        if val_im == 0: Fp = val_re
        elif val_re == 0: Fp = val_im
        elif val_re == val_im or val_re == -val_im: Fp = val_re
        else: raise AssertionError("value is not of the type of 7C-A (a)")
        cont = P.content(Fp)
        while cont.type() == 't_POL': cont = P.content(cont)
        cont = abs(int(cont)); Fp = Fp / cont
        cc = cont
        while cc % 2 == 0: cc //= 2
        assert cc == 1, cont
        out.append((d, Lsum, Fp, cont))
    _FAC[(N, s)] = out
    return out

# ---------------------------------------------------------------- relation in (tau, rho)
def relation(k, l, lines, eps, w3=(1, 1)):
    """R(tau, rho) = sum eps_x x(line_x) at pi = 1 + tau i, sigma = 1 + rho i (lam = mu = 1), third line weighted
    by w3[0]/w3[1] (controls only; the problem has w3 = (1, 1)); the whole multiplied by w3[1]."""
    PI = (P(1), T); SG = (P(1), R)
    tot = P(0)
    for idx, ((m, n), e) in enumerate(zip(lines, eps)):
        pm = gpow(PI, 4*abs(m)); pm = pm if m >= 0 else gconj(pm)
        sn = gpow(SG, 4*abs(n)); sn = sn if n >= 0 else gconj(sn)
        im = gmul(pm, sn)[1]
        wt = w3[0] if idx == 2 else w3[1]
        tot += e * wt * (1 + T**2)**(2*(k - abs(m))) * (1 + R**2)**(2*(l - abs(n))) * im
    return tot

def int_relation(p, q, pi, sg, k, l, lines, eps, w3=(1, 1)):
    """the same with integers: pi, sg Gaussian integers as pairs of ints."""
    def ip(u, n):
        r = (1, 0)
        for _ in range(n): r = (r[0]*u[0] - r[1]*u[1], r[0]*u[1] + r[1]*u[0])
        return r
    tot = 0
    for idx, ((m, n), e) in enumerate(zip(lines, eps)):
        pm = ip(pi, 4*abs(m)); pm = pm if m >= 0 else (pm[0], -pm[1])
        sn = ip(sg, 4*abs(n)); sn = sn if n >= 0 else (sn[0], -sn[1])
        im = pm[0]*sn[1] + pm[1]*sn[0]
        wt = w3[0] if idx == 2 else w3[1]
        tot += e * wt * p**(2*(k - abs(m))) * q**(2*(l - abs(n))) * im
    return tot

# ---------------------------------------------------------------- the pinch system
BAD = {Fr(0), Fr(1), Fr(-1)}
def ratroots(pol):
    if pol == 0: return None
    if int(P.poldegree(pol)) < 1: return []
    out = []
    for z in P.nfroots(None, pol):
        out.append(Fr(int(P.numerator(z)), int(P.denominator(z))))
    return out

def pinch_system(F1, F2, d1, j, h, const):
    """S(tau, rho) = f1(tau)^(4j) f2(rho)^d1 - const (1+rho^2)^(8jh) (1+tau^2)^(2 j d1)."""
    f1 = P.subst(P.subst(F1, A, 1), B, T)
    f2 = P.subst(P.subst(F2, A, 1), B, R)
    c = P(f"{const.numerator}/{const.denominator}")
    return f1**(4*j) * f2**d1 - c * (1 + R**2)**(8*j*h) * (1 + T**2)**(2*j*d1)

ELIM = {'mode': 'tau'}      # 'tau' (default: eliminate tau, the authors eliminate rho) or 'adaptive'
def rational_points(Rel, S):
    """all rational (tau, rho) with Rel = S = 0, tau, rho not in {0, 1, -1}; None if undecided.  Eliminates tau
    (mode 'tau'), or the variable with the smaller Sylvester matrix (mode 'adaptive')."""
    e, o = T, R
    if ELIM['mode'] == 'adaptive':
        st = int(P.poldegree(Rel, T)) + int(P.poldegree(S, T)); sr = int(P.poldegree(Rel, R)) + int(P.poldegree(S, R))
        if sr < st: e, o = R, T
    res = P.polresultant(Rel, S, e)
    if res == 0: return None
    rts = ratroots(res)
    pts = []
    for r0 in rts:
        if r0 in BAD: continue
        rv = P(f"{r0.numerator}/{r0.denominator}")
        Rr = P.subst(Rel, o, rv); Sr = P.subst(S, o, rv)
        if Rr == 0 or Sr == 0: return None
        g = P.gcd(Rr, Sr)
        if int(P.poldegree(g, e)) >= 1:
            for x0 in ratroots(g):
                if x0 not in BAD: pts.append((x0, r0) if e == T else (r0, x0))
    return pts
