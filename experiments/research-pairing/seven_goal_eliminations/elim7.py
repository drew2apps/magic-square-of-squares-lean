"""Written by an AI model, not read by a person.

Library for seven_goal_eliminations (round 13b): the zero-dimensional systems of statement 7C-P (round 12, strip
type I) and of statement 7G-S (round 13, strip types II and III), solved in two stages.

Setting.  Seven squares with centre root p^k q^l, p = N(pi), q = N(sigma); three lines (m, n) with signs
(e1, e2, e3); pi = lam (1 + tau i), sigma = mu (1 + rho i).  For a pair of first-step factors (F1, F2) of degrees
(d1, d2) (statement 7C-A), with j, h the depths of the support:
    type I   (d1 d2 = 16 j h):      F1(pi)^A F2(sigma)^B = s r1^A r2^B  q^(2hA) p^(2jB),      (A, B) = (4j, d1)/gcd
    type II  (d1 l = 4 h (k - j)):  F1(pi)^A S_p^B       = s r1^A |c_p|^B q^(2hA) p^(B(4k-2j)), (A, B) = (l, h)/gcd
    type III (d2 k = 4 j (l - h)):  F2(sigma)^A S_q^B    = s r2^A |c_q|^B p^(2jA) q^(B(4l-2h)), (A, B) = (k, j)/gcd
s = +-1, both sides bihomogeneous of the same bidegree in (pi, sigma), so each is one equation U = kappa V in
(tau, rho) with an integer constant kappa = s x^A y^B, and  x^A y^B <= L1^A L2^B  (type I),  < L1^A 3^B  (type II),
< L2^A 3^B (type III).  (Round 12 used the exponents (4j, d1); the coprime exponents used here give the same set of
solutions with smaller degrees, at the price of the sign s.)  Together with the relation R(tau, rho) = 0 this is a
zero-dimensional system.

Stage 1 (modular certificate, exact).  Let r = 3 mod 4 be a prime.  R^h, U^h, V^h are the bihomogeneous integer
forms in (a, b; c, d), tau = b/a, rho = d/c.  A rational solution, written with coprime integer coordinates,
reduces to a point of P^1(F_r) x P^1(F_r) with R^h = 0 and U^h = kappa V^h; V^h is a product of powers of a^2 + b^2
and c^2 + d^2, which do not vanish on P^1(F_r) because -1 is not a square.  So if kappa mod r is not in
    Phi_r = { U^h/V^h (P) : P in P^1(F_r)^2, R^h(P) = 0 },
the system has no rational solution at all (admissible or not).  Phi_r is computed once per system and prime, for
all constants.  Stage 2 (resultant, as in round 12) is run only for the constants that survive all primes.

Run nothing here; see run_elim.py, elim_control.py, repro_round12.py.
"""
import sys, pathlib
from fractions import Fraction as Fr
from math import gcd
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'seven_cyclotomic'))
import cyc7
from cyc7 import (infeasible, floor_ineqs, c2_ineqs, no_prime_pair, ineq_q_le, ineq_p_le, old_step,
                  has_exceptional, exceptional_ok)
import numpy as np
import sympy as sp

a, b, X, Y = sp.symbols('a b X Y')
I = sp.I
_fp = {}
META = {}      # (n, s) -> list of (unit multiplier u, content) per factor: u * factor(a + bi, a - bi) = content * F(a, b)
def factor_polys(n, s):
    """Same as seven_cyclotomic/pinch.py (copied so that PARI is not started with a 4 GB stack on import):
    irreducible factors over Q(i) of X^n - s Y^n, each as (degree, L1, integer polynomial F(a, b)) where the factor
    evaluated at X = a + b i, Y = a - b i equals unit * (1+i)^e * F(a, b)."""
    if (n, s) in _fp: return _fp[(n, s)]
    out = []; META[(n, s)] = []
    _, fl = sp.factor_list(X**n - s*Y**n, X, Y, extension=[I])
    for f, mult in fl:
        assert mult == 1
        pf = sp.Poly(f, X, Y); deg = pf.total_degree()
        L1 = sum(abs(complex(c)) for c in pf.coeffs())
        L1 = Fr(int(round(L1*1000)) + 1, 1000)
        g = sp.expand(f.subs({X: a + I*b, Y: a - I*b}))
        F = None
        for u in (1, I, 1 - I, 1 + I):
            gu = sp.expand(g*u)
            if sp.im(sp.Poly(gu, a, b).LC()) == 0 and all(sp.im(c) == 0 for c in sp.Poly(gu, a, b).coeffs()):
                F = sp.Poly(gu, a, b); break
        assert F is not None
        cont = sp.gcd_list([int(c) for c in F.coeffs()])
        F = sp.Poly(F.as_expr()/cont, a, b)
        META[(n, s)].append((str(u), int(cont)))
        out.append((deg, L1, F))
    _fp[(n, s)] = out
    return out

def case_data(shape, k, l, data, eps):
    """Same as seven_cyclotomic/pinch.py: ((n_q, s_q, h), (n_p, s_p, j), base inequalities, lines)."""
    e2, e3 = eps[1], eps[2]; base = []
    if shape == '2a':
        m, n = data; j = k - abs(m); h = l - abs(n)
        if h < 1 or j < 1: return None
        Q = (4*k, e2, h); P = (4*l, -e2, j)
        lines = [(k, l), (k, -l), (m, n)]
    else:
        n2, m3 = data; h = l - abs(n2); j = k - abs(m3)
        t = j if m3 >= 0 else 2*k - j; s = h if n2 >= 0 else 2*l - h
        Q = (2*t, -e3, h); P = (2*s, -e2, j)
        lines = [(k, l), (k, n2), (m3, l)]
    K, bb = old_step(Q[0], Q[1]); base.append(ineq_q_le(2*h, K, bb))
    K, bb = old_step(P[0], P[1]); base.append(ineq_p_le(2*j, K, bb))
    if l - h >= 1: base.append(ineq_q_le(2*(l-h), 3, 2*k))
    if k - j >= 1: base.append(ineq_p_le(2*(k-j), 3, 2*l))
    return Q, P, base, lines

def normal_form(k, l, vecs, eps, fam):
    """Residual-list entry -> (shape, data, signs) with the TRUE third sign.
    2a: the list has (k, -l) (k, l) (m, -n'); conjugating sigma gives lines (k, l), (k, -l), (m, n') with signs
    (ea, eb, ec), i.e. (1, ea eb, ea ec) after an overall sign.  (seven_cyclotomic/update_residual.py puts the third
    sign to +1 for 2a supports; see ELIM.md section 2 for why that was harmless there.)
    2b: as in update_residual.py."""
    va, vb, vc = vecs; ea, eb, ec = eps
    if fam.startswith('2a'):
        assert va == (k, -l) and vb == (k, l) and vc[1] < 0 and 0 < vc[0] < k, (k, l, vecs)
        return '2a', (vc[0], -vc[1]), (1, ea*eb, ea*ec)
    if va[1] == -l: va, vb, vc = (va[0], -va[1]), (vb[0], -vb[1]), (vc[0], -vc[1])
    assert va == (k, l) and vb[0] == k and abs(vc[1]) == l, (k, l, vecs)
    m3, e3 = (vc[0], ec) if vc[1] == l else (-vc[0], -ec)
    return '2b', (vb[1], m3), (1, ea*eb, ea*e3)

# ------------------------------------------------------------------ the three strip types
def strip_exponents(typ, k, l, j, h, d1, d2):
    """(A, B) coprime, or None if the degree identity of the type does not hold."""
    if typ == 'I':
        if d1*d2 != 16*j*h: return None
        g = gcd(4*j, d1); return 4*j//g, d1//g
    if typ == 'II':
        if d1*l != 4*h*(k - j) or k <= j: return None
        g = gcd(l, h); return l//g, h//g
    if typ == 'III':
        if d2*k != 4*j*(l - h) or l <= h: return None
        g = gcd(k, j); return k//g, j//g
    raise ValueError(typ)

def constants(typ, A, B, L1, L2):
    """sorted list of the positive integers x^A y^B (x, y >= 1) allowed by the joint bound."""
    if typ == 'I': lim = Fr(L1)**A*Fr(L2)**B; strict = False
    elif typ == 'II': lim = Fr(L1)**A*3**B; strict = True
    else: lim = Fr(L2)**A*3**B; strict = True
    ok = (lambda v: v < lim) if strict else (lambda v: v <= lim)
    out = set(); x = 1
    while ok(x**A):
        y = 1
        while ok(x**A*y**B): out.add(x**A*y**B); y += 1
        x += 1
    return sorted(out)

# ------------------------------------------------------------------ stage 1: values of U/V on the curve mod r
PRIMES_3MOD4 = [r for r in range(43, 2000, 4) if all(r % d for d in range(3, int(r**0.5) + 1, 2))]

def _mpow(x, e, r):
    res = np.ones_like(x); base = x % r
    while e:
        if e & 1: res = res*base % r
        base = base*base % r; e >>= 1
    return res
def _cmul(x, y, r): return ((x[0]*y[0] - x[1]*y[1]) % r, (x[0]*y[1] + x[1]*y[0]) % r)
def _cpow(x, e, r):
    res = (np.ones_like(x[0]), np.zeros_like(x[0]))
    for _ in range(e): res = _cmul(res, x, r)
    return res
def _eval_form(F, av, bv, r):
    tot = np.zeros_like(av)
    for (i, jj), c in F.terms():
        tot = (tot + (int(c) % r)*_mpow(av, i, r) % r*_mpow(bv, jj, r)) % r
    return tot

class System:
    """One zero-dimensional system: relation (lines, signs, integer weights) and an equation of type I, II or III."""
    def __init__(self, k, l, lines, signs, F1, F2, typ, weights=(1, 1, 1)):
        self.k, self.l, self.lines, self.signs, self.F1, self.F2, self.typ, self.w = k, l, lines, signs, F1, F2, typ, weights
        self.j = max(k - abs(m) for m, n in lines); self.h = max(l - abs(n) for m, n in lines)
        self.d1 = F1.total_degree() if F1 is not None else None; self.d2 = F2.total_degree() if F2 is not None else None
        ex = strip_exponents(typ, k, l, self.j, self.h, self.d1, self.d2)
        assert ex is not None
        self.A, self.B = ex
        # orientation signs of statement 7G-W: -1 for the lines whose exponent at that prime is negative
        self.op = [-1 if m < 0 else 1 for m, n in lines]; self.oq = [-1 if n < 0 else 1 for m, n in lines]

    def phi_set(self, r):
        """Phi_r (a python set of residues) and the number of points of the curve R^h = 0 on P^1(F_r)^2."""
        assert r % 4 == 3
        k, l, j, h, A, B = self.k, self.l, self.j, self.h, self.A, self.B
        t = np.arange(r + 1, dtype=np.int64)
        av = np.where(t < r, 1, 0).astype(np.int64); bv = np.where(t < r, t, 1).astype(np.int64)   # (1 : t), (0 : 1)
        N = (av*av + bv*bv) % r
        p4 = [_cpow((av, bv), 4*m, r) for m in range(max(k, l) + 1)]
        def P(m):
            x = p4[abs(m)]; return x if m >= 0 else (x[0], (-x[1]) % r)
        Rr = np.zeros((r + 1, r + 1), dtype=np.int64); Sp = np.zeros_like(Rr); Sq = np.zeros_like(Rr)
        for idx, (m, n) in enumerate(self.lines):
            e = self.signs[idx]*self.w[idx]
            pm = P(m); sn = P(n)
            cp = _mpow(N, 2*(k - abs(m)), r); cq = _mpow(N, 2*(l - abs(n)), r)
            re = (np.outer(pm[0]*cp % r, sn[0]*cq % r) - np.outer(pm[1]*cp % r, sn[1]*cq % r)) % r
            im = (np.outer(pm[0]*cp % r, sn[1]*cq % r) + np.outer(pm[1]*cp % r, sn[0]*cq % r)) % r
            Rr = (Rr + (e % r)*im) % r
            Sp = (Sp + ((e*self.op[idx]) % r)*re) % r; Sq = (Sq + ((e*self.oq[idx]) % r)*re) % r
        f1 = _eval_form(self.F1, av, bv, r) if self.F1 is not None else None
        f2 = _eval_form(self.F2, av, bv, r) if self.F2 is not None else None
        if self.typ == 'I':
            U = np.outer(_mpow(f1, A, r), _mpow(f2, B, r)) % r
            V = np.outer(_mpow(N, 2*j*B, r), _mpow(N, 2*h*A, r)) % r
        elif self.typ == 'II':
            U = _mpow(f1, A, r)[:, None]*_mpow(Sp, B, r) % r
            V = np.outer(_mpow(N, B*(4*k - 2*j), r), _mpow(N, 2*h*A, r)) % r
        else:
            U = _mpow(f2, A, r)[None, :]*_mpow(Sq, B, r) % r
            V = np.outer(_mpow(N, 2*j*A, r), _mpow(N, B*(4*l - 2*h), r)) % r
        mask = Rr == 0
        u = U[mask]; v = V[mask]
        assert np.all(v != 0)
        vinv = _mpow(v, r - 2, r)
        return set(int(x) for x in np.unique(u*vinv % r)), int(mask.sum())

    def sieve(self, kappas, primes=None, max_primes=60):
        """kappas: iterable of Fractions/ints.  Returns (survivors, certificate {kappa: r}, primes used)."""
        alive = list(kappas); cert = {}; used = 0
        for r in (primes or PRIMES_3MOD4):
            if not alive or used >= max_primes: break
            phi, _ = self.phi_set(r); used += 1; nxt = []
            for c in alive:
                c = Fr(c)
                if c.denominator % r == 0: nxt.append(c); continue        # not used as a certificate
                if (c.numerator*pow(c.denominator, -1, r)) % r in phi: nxt.append(c)
                else: cert[c] = r
            alive = nxt
        return alive, cert, used

    # ---------------------------------------------------------------- stage 2: exact (PARI)
    def pari_polys(self, pari):
        """(R, U, V) as PARI polynomials in t (= tau) and r (= rho)."""
        k, l, j, h, A, B = self.k, self.l, self.j, self.h, self.A, self.B
        def P(m, v): return f"(1+I*{v})^{4*m}" if m >= 0 else f"(1-I*{v})^{-4*m}"
        R = pari(0); Sp = pari(0); Sq = pari(0)
        for idx, (m, n) in enumerate(self.lines):
            e = self.signs[idx]*self.w[idx]
            term = pari(f"(1+t^2)^{2*(k-abs(m))}*(1+r^2)^{2*(l-abs(n))}*{P(m, 't')}*{P(n, 'r')}")
            R = R + e*pari.imag(term); Sp = Sp + e*self.op[idx]*pari.real(term); Sq = Sq + e*self.oq[idx]*pari.real(term)
        def form(F, v): return pari(str(F.as_expr().subs({a: 1, b: sp.Symbol(v)})).replace('**', '^'))
        f1 = form(self.F1, 't') if self.F1 is not None else None; f2 = form(self.F2, 'r') if self.F2 is not None else None
        if self.typ == 'I':
            U = f1**A*f2**B; V = pari(f"(1+r^2)^{2*h*A}*(1+t^2)^{2*j*B}")
        elif self.typ == 'II':
            U = f1**A*Sp**B; V = pari(f"(1+r^2)^{2*h*A}*(1+t^2)^{B*(4*k-2*j)}")
        else:
            U = f2**A*Sq**B; V = pari(f"(1+t^2)^{2*j*A}*(1+r^2)^{B*(4*l-2*h)}")
        return R, U, V

BAD = {Fr(0), Fr(1), Fr(-1)}
def rational_roots(pari, pol):
    if pari.poldegree(pol) < 1: return []
    return [Fr(int(pari.numerator(x)), int(pari.denominator(x))) for x in pari.nfroots(None, pol)]

def exact_points(pari, Rp, U, V, const, all_points=False, elim='r'):
    """rational (tau, rho), tau and rho finite, with R = 0 and U = const V; admissible ones only (tau, rho not in
    {0, 1, -1}) unless all_points.  None if a resultant or a specialisation vanishes identically (undecided).
    elim = 'r': resultant in rho, rational roots tau0, then common rational roots in rho;  elim = 't': the mirror
    (faster for type III, where U has the larger degree in rho).  The set returned does not depend on elim."""
    const = Fr(const)
    S = U*const.denominator - V*const.numerator
    other = 't' if elim == 'r' else 'r'
    res = pari.polresultant(Rp, S, elim)
    if res == 0: return None
    pts = []
    for x0 in rational_roots(pari, res):
        if x0 in BAD and not all_points: continue
        xv = pari(f"{x0.numerator}/{x0.denominator}")
        Rt = pari.subst(Rp, other, xv); St = pari.subst(S, other, xv)
        if Rt == 0 or St == 0: return None
        g = pari.gcd(Rt, St)
        if pari.poldegree(g) >= 1:
            for y0 in rational_roots(pari, g):
                if all_points or y0 not in BAD: pts.append((x0, y0) if elim == 'r' else (y0, x0))
    return sorted(pts)
