"""Written by an AI model (z47), not read by a person.

Independent re-implementation (review z47) of the zero-dimensional systems of round 13b (`seven_goal_eliminations/`,
statements 7G-E-1, 7G-E-2) for a hostile check.  Nothing is imported from the authors' code (elim7, cyc7, pinch) or
from z41's code.  Own pieces:
  * lines of the normal form from the support data (families (alpha), (beta) of CONES.md section 0);
  * first-step binomial X^N - s Y^N at each prime, derived from the two lines full there;
  * irreducible factors over Q(i) by PARI nffactor, the real integral form F(a, b) and the coefficient sum L;
  * relation, oriented sums S_p, S_q, and the equation U = kappa V of the three strip types, all derived here;
  * the set Phi_r of values of U/V on the curve R = 0 over P^1(F_r)^2 (pure integer arithmetic mod r, numpy);
  * the list of constants x^A y^B under the joint bound;
  * stage 2: exact resultant eliminating the OTHER variable from the authors' choice, all finite rational points.
Convention (CONES.md section 0): line (m, n); G^2 = p^(2(k-|m|)) q^(2(l-|n|)) Pi_m Sigma_n with Pi_m = pi^(4m)
(m >= 0) or conj(pi)^(4|m|) (m < 0); relation sum e_a Im G_a^2 = 0.
"""
import math
from fractions import Fraction as Fr
import numpy as np
import cypari2

pari = cypari2.Pari()
pari.allocatemem(8 * 10**8, silent=True)
PX, PT, PR_, PW = pari('x'), pari('t'), pari('r'), pari('w')
NFI = pari('nfinit(w^2+1)')


def lines_of(shape, k, l, data):
    if shape == '2a':
        m, n = data
        return [(k, l), (k, -l), (m, n)]
    n2, m3 = data
    return [(k, l), (k, n2), (m3, l)]


def binomial_at(k, l, lines, signs, at):
    """(N, s, depth) with sum over the two full lines = unit * (X^N - s Y^N) evaluated at (pi, pibar) [at='q'] or
    (sigma, sigmabar) [at='p'] times a monomial.  Derivation: a line (m, l) full at q contributes
    e * pi^(2(k+m)) pibar^(2(k-m)) * sigma^(4l) to G^2 (|G|-normalised); a line (m, -l) is the conjugate of (-m, l),
    and Im changes sign under conjugation, so it enters as (-m, l) with sign -e."""
    if at == 'q':
        full = [((m if n == l else -m), (e if n == l else -e)) for (m, n), e in zip(lines, signs) if abs(n) == l]
        third = [x for x in lines if abs(x[1]) != l]
        depth = l - abs(third[0][1])
    else:
        full = [((n if m == k else -n), (e if m == k else -e)) for (m, n), e in zip(lines, signs) if abs(m) == k]
        third = [x for x in lines if abs(x[0]) != k]
        depth = k - abs(third[0][0])
    assert len(full) == 2 and len(third) == 1
    (u1, f1), (u2, f2) = sorted(full, reverse=True)
    # e1 Z^(2(k+u1)) Zb^(2(k-u1)) + e2 Z^(2(k+u2)) Zb^(2(k-u2)) = e1 Z^(2(k+u2)) Zb^(2(k-u1)) [Z^N + e1 e2 Zb^N]
    N = 2 * (u1 - u2)
    return N, -f1 * f2, depth


_FAC = {}
def factors(N, s):
    """[(deg, L, F)] with F a primitive integral real form in (a, b) = (Re z, Im z) and |F(z)| <= L |z|^deg."""
    if (N, s) in _FAC:
        return _FAC[(N, s)]
    fl = pari.nffactor(NFI, PX**N - s)
    A_, B_ = pari('aa'), pari('bb')
    out = []
    for i in range(len(fl[0])):
        g = pari.lift(fl[0][i])
        d = int(pari.poldegree(g, PX))
        L = 0.0
        val = pari(0)
        for jj in range(d + 1):
            c = pari.polcoef(g, jj, PX)
            c0, c1 = int(pari.polcoef(c, 0, PW)), int(pari.polcoef(c, 1, PW))
            L += math.hypot(c0, c1)
            val += (c0 + c1 * pari('I')) * (A_ + pari('I') * B_)**jj * (A_ - pari('I') * B_)**(d - jj)
        re_, im_ = pari.real(val), pari.imag(val)
        if im_ == 0:
            F = re_
        elif re_ == 0:
            F = im_
        elif re_ == im_ or re_ == -im_:
            F = re_
        else:
            raise AssertionError('not unit * real form')
        cont = pari.content(F)
        while cont.type() == 't_POL':
            cont = pari.content(cont)
        F = F / cont
        Lr = Fr(math.ceil(L * 10**6 + 1), 10**6)      # rational upper bound for the coefficient sum
        out.append((d, Lr, F))
    _FAC[(N, s)] = out
    return out


def form_coeffs(F, d):
    """F(aa, bb) homogeneous of degree d -> list of (i, j, c): c aa^i bb^j."""
    out = []
    G = pari.subst(F, pari('aa'), 1)                   # polynomial in bb of degree <= d
    for jj in range(d + 1):
        c = int(pari.polcoef(G, jj, pari('bb')))
        if c:
            out.append((d - jj, jj, c))
    return out


def exponents(typ, k, l, j, h, d1, d2):
    if typ == 'I' and d1 * d2 == 16 * j * h:
        g = math.gcd(4 * j, d1); return 4 * j // g, d1 // g
    if typ == 'II' and k > j and d1 * l == 4 * h * (k - j):
        g = math.gcd(l, h); return l // g, h // g
    if typ == 'III' and l > h and d2 * k == 4 * j * (l - h):
        g = math.gcd(k, j); return k // g, j // g
    return None


def constant_list(typ, A, B, L1, L2):
    lim = (Fr(L1)**A * Fr(L2)**B) if typ == 'I' else (Fr(L1)**A * 3**B if typ == 'II' else Fr(L2)**A * 3**B)
    ok = (lambda v: v <= lim) if typ == 'I' else (lambda v: v < lim)
    vals = set()
    x = 1
    while ok(x**A):
        y = 1
        while ok(x**A * y**B):
            vals.add(x**A * y**B); y += 1
        x += 1
    return sorted(vals)


# ------------------------------------------------------------------ stage 1 (own implementation)
def _gpow(re, im, e, r):
    """(re + i im)^e mod r, arrays, by square and multiply."""
    rr, ri = np.ones_like(re), np.zeros_like(re)
    br, bi = re % r, im % r
    while e:
        if e & 1:
            rr, ri = (rr * br - ri * bi) % r, (rr * bi + ri * br) % r
        br, bi = (br * br - bi * bi) % r, (2 * br * bi) % r
        e >>= 1
    return rr, ri


def _ipow(x, e, r):
    res = np.ones_like(x); b = x % r
    while e:
        if e & 1:
            res = res * b % r
        b = b * b % r; e >>= 1
    return res


def phi(r, k, l, lines, signs, typ, A, B, F1c, F2c, j, h):
    """Phi_r: set of U/V mod r over points of P^1(F_r)^2 on R^h = 0.  Points: (1 : t), t = 0..r-1, and (0 : 1)."""
    assert r % 4 == 3
    t = np.arange(r + 1, dtype=np.int64)
    A0 = np.where(t < r, 1, 0).astype(np.int64)
    B0 = np.where(t < r, t, 1).astype(np.int64)
    Nm = (A0 * A0 + B0 * B0) % r
    assert np.all(Nm != 0)
    R = np.zeros((r + 1, r + 1), dtype=np.int64); Sp = R.copy(); Sq = R.copy()
    for (m, n), e in zip(lines, signs):
        pr, pi_ = _gpow(A0, B0 if m >= 0 else (-B0) % r, 4 * abs(m), r)
        sr, si = _gpow(A0, B0 if n >= 0 else (-B0) % r, 4 * abs(n), r)
        wp = _ipow(Nm, 2 * (k - abs(m)), r); wq = _ipow(Nm, 2 * (l - abs(n)), r)
        pr, pi_ = pr * wp % r, pi_ * wp % r
        sr, si = sr * wq % r, si * wq % r
        Im = (np.outer(pr, si) + np.outer(pi_, sr)) % r
        Re = (np.outer(pr, sr) - np.outer(pi_, si)) % r
        R = (R + e * Im) % r
        Sp = (Sp + e * (-1 if m < 0 else 1) * Re) % r
        Sq = (Sq + e * (-1 if n < 0 else 1) * Re) % r

    def ev(Fc):
        v = np.zeros_like(A0)
        for i, jj, c in Fc:
            v = (v + (c % r) * _ipow(A0, i, r) % r * _ipow(B0, jj, r)) % r
        return v
    if typ == 'I':
        U = np.outer(_ipow(ev(F1c), A, r), _ipow(ev(F2c), B, r)) % r
        V = np.outer(_ipow(Nm, 2 * j * B, r), _ipow(Nm, 2 * h * A, r)) % r
    elif typ == 'II':
        U = _ipow(ev(F1c), A, r)[:, None] * _ipow(Sp, B, r) % r
        V = np.outer(_ipow(Nm, B * (4 * k - 2 * j), r), _ipow(Nm, 2 * h * A, r)) % r
    else:
        U = _ipow(ev(F2c), A, r)[None, :] * _ipow(Sq, B, r) % r
        V = np.outer(_ipow(Nm, 2 * j * A, r), _ipow(Nm, B * (4 * l - 2 * h), r)) % r
    mask = R == 0
    u, v = U[mask], V[mask]
    assert np.all(v % r != 0)
    return set(int(x) for x in (u * _ipow(v, r - 2, r) % r))


def primes_3mod4(lo, hi):
    return [p for p in range(lo, hi) if p % 4 == 3 and all(p % d for d in range(2, int(p**0.5) + 1))]


# ------------------------------------------------------------------ stage 2 (own implementation, PARI)
def polys(k, l, lines, signs, typ, A, B, F1, F2, j, h):
    """R, U, V in t = tau, r = rho (pi = 1 + t i, sigma = 1 + r i)."""
    I = pari('I')
    R = pari(0); Sp = pari(0); Sq = pari(0)
    for (m, n), e in zip(lines, signs):
        zp = (1 + I * PT) if m >= 0 else (1 - I * PT)
        zs = (1 + I * PR_) if n >= 0 else (1 - I * PR_)
        term = (1 + PT**2)**(2 * (k - abs(m))) * (1 + PR_**2)**(2 * (l - abs(n))) * zp**(4 * abs(m)) * zs**(4 * abs(n))
        R += e * pari.imag(term)
        Sp += e * (-1 if m < 0 else 1) * pari.real(term)
        Sq += e * (-1 if n < 0 else 1) * pari.real(term)
    f1 = pari.subst(pari.subst(F1, pari('aa'), 1), pari('bb'), PT) if F1 is not None else None
    f2 = pari.subst(pari.subst(F2, pari('aa'), 1), pari('bb'), PR_) if F2 is not None else None
    if typ == 'I':
        U = f1**A * f2**B; V = (1 + PT**2)**(2 * j * B) * (1 + PR_**2)**(2 * h * A)
    elif typ == 'II':
        U = f1**A * Sp**B; V = (1 + PT**2)**(B * (4 * k - 2 * j)) * (1 + PR_**2)**(2 * h * A)
    else:
        U = f2**A * Sq**B; V = (1 + PT**2)**(2 * j * A) * (1 + PR_**2)**(B * (4 * l - 2 * h))
    return R, U, V


def ratroots(pol, var):
    if int(pari.poldegree(pol, var)) < 1:
        return []
    return [Fr(int(pari.numerator(z)), int(pari.denominator(z))) for z in pari.nfroots(None, pol)]


def all_finite_points(R, U, V, kappa, elim):
    """all finite rational (tau, rho) with R = 0, U = kappa V; None if undecided.  elim: variable eliminated."""
    S = U - kappa * V
    if elim == 'auto':      # the variable with the smaller Sylvester matrix (as review z41's 'adaptive' mode)
        st = int(pari.poldegree(R, PT)) + int(pari.poldegree(S, PT)); sr = int(pari.poldegree(R, PR_)) + int(pari.poldegree(S, PR_))
        elim = 'r' if sr < st else 't'
    e, o = (PT, PR_) if elim == 't' else (PR_, PT)
    res = pari.polresultant(R, S, e)
    if res == 0:
        return None
    pts = []
    for z in ratroots(res, o):
        zv = pari(f"{z.numerator}/{z.denominator}")
        Ro, So = pari.subst(R, o, zv), pari.subst(S, o, zv)
        if Ro == 0 or So == 0:
            return None
        g = pari.gcd(Ro, So)
        if int(pari.poldegree(g, e)) >= 1:
            for x in ratroots(g, e):
                pts.append((x, z) if elim == 't' else (z, x))
    return sorted(pts)
